#!/usr/bin/env python3
"""Fetch the official Android revocation list and relay one signed envelope.

No pip dependencies. Ed25519 signing uses the runner's OpenSSL executable.
Private key material is read only from ATTESTATION_RELAY_SIGNING_KEY_B64.
"""
import argparse
import base64
import binascii
import hashlib
import hmac
import json
import os
from pathlib import Path
import shutil
import ssl
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

import refresh_rules

SOURCE_URL = 'https://android.googleapis.com/attestation/status'
RELAY_URL = 'https://api.wellshr.top/android/attestation-relay/push'
SIGNING_PREFIX = b'WTOYS-ATTESTATION-RELAY-V1\n'
KEY_ENV = 'ATTESTATION_RELAY_SIGNING_KEY_B64'
PKCS8_PREFIX = bytes.fromhex('302e020100300506032b657004220420')
MAX_RAW_BYTES = 4 * 1024 * 1024
MAX_ENVELOPE_BYTES = 8 * 1024 * 1024
MAX_ACK_BYTES = 32768
HTTP_TIMEOUT = 20
RETRY_INTERVAL = 3
RETRY_BUDGET = 45


class SenderError(Exception):
    """Only fixed, non-sensitive error codes leave the CLI."""


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise SenderError('redirect_refused')


def https_opener():
    return urllib.request.build_opener(
        NoRedirect(), urllib.request.HTTPSHandler(context=ssl.create_default_context()))


def load_signing_seed(environment=None):
    environment = os.environ if environment is None else environment
    encoded = environment.get(KEY_ENV)
    if not isinstance(encoded, str) or not encoded:
        raise SenderError('signing_key_missing')
    try:
        seed = base64.b64decode(encoded.strip(), validate=True)
    except (ValueError, binascii.Error):
        raise SenderError('signing_key_invalid') from None
    if len(seed) != 32:
        raise SenderError('signing_key_invalid')
    return seed


def header_value(headers, name, default=''):
    if hasattr(headers, 'get_all'):
        values = headers.get_all(name)
        return ', '.join(values) if values else default
    return headers.get(name, default)


def fetch_google(opener=None, clock=time.time):
    opener = https_opener() if opener is None else opener
    request = urllib.request.Request(SOURCE_URL, headers={
        'Accept': 'application/json', 'User-Agent': 'WTOYS-Attestation-Relay/1'})
    fetched_at = int(clock())
    try:
        with opener.open(request, timeout=HTTP_TIMEOUT) as response:
            if response.status != 200 or response.geturl() != SOURCE_URL:
                raise SenderError('source_http_rejected')
            raw = response.read(MAX_RAW_BYTES + 1)
            if len(raw) > MAX_RAW_BYTES:
                raise SenderError('source_body_too_large')
            cache_control = header_value(response.headers, 'Cache-Control')
            age = header_value(response.headers, 'Age', '0')
    except SenderError:
        raise
    except Exception:
        raise SenderError('source_fetch_failed') from None
    try:
        normalized = refresh_rules.normalize(raw, cache_control, age, fetched_at)
    except Exception:
        raise SenderError('source_metadata_invalid') from None
    if normalized['expires_at'] <= int(clock()):
        raise SenderError('source_expired_before_signing')
    return {'schema': 1, 'source': SOURCE_URL,
            'fetched_at': fetched_at, 'expires_at': normalized['expires_at'],
            'cache_control': cache_control, 'age': age,
            'body_base64': base64.b64encode(raw).decode('ascii')}


def openssl_path():
    executable = shutil.which('openssl')
    if executable:
        return executable
    if os.name == 'nt':
        git_binary = Path(r'C:\Program Files\Git\usr\bin\openssl.exe')
        if git_binary.is_file():
            return str(git_binary)
    raise SenderError('openssl_unavailable')


def write_private(path, value):
    descriptor = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(descriptor, 'wb') as stream:
        stream.write(value)
    os.chmod(str(path), 0o600)


def sign_message(message, seed, executable=None, temp_parent=None):
    if not isinstance(seed, bytes) or len(seed) != 32:
        raise SenderError('signing_key_invalid')
    executable = openssl_path() if executable is None else executable
    # Windows development artifacts stay on F: when this checkout is on F:.
    # Linux/GitHub runners use the normal private temporary directory.
    if temp_parent is None and os.name == 'nt':
        temp_parent = Path(__file__).resolve().parent / '.private-tmp'
        temp_parent.mkdir(mode=0o700, exist_ok=True)
    temporary = tempfile.TemporaryDirectory(prefix='wtoys-attestation-', dir=temp_parent)
    private_dir = Path(temporary.name)
    expected_parent = Path(temp_parent or tempfile.gettempdir()).resolve()
    try:
        os.chmod(str(private_dir), 0o700)
        key_path = private_dir / 'key.der'
        message_path = private_dir / 'message.bin'
        write_private(key_path, PKCS8_PREFIX + seed)
        write_private(message_path, message)
        try:
            result = subprocess.run([
                executable, 'pkeyutl', '-sign', '-rawin', '-in', str(message_path),
                '-inkey', str(key_path), '-keyform', 'DER'],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=HTTP_TIMEOUT,
                check=False, shell=False)
        except Exception:
            raise SenderError('signing_failed') from None
        if result.returncode != 0 or len(result.stdout) != 64:
            raise SenderError('signing_failed')
        return result.stdout
    finally:
        # Only remove the private directory this invocation created.
        if private_dir.resolve().parent != expected_parent:
            raise SenderError('temporary_path_invalid')
        temporary.cleanup()


def prepare_envelope(payload, seed, signer=None):
    payload_bytes = json.dumps(payload, separators=(',', ':'), ensure_ascii=True,
                               sort_keys=True).encode('ascii')
    signer = sign_message if signer is None else signer
    signature = signer(SIGNING_PREFIX + payload_bytes, seed)
    if not isinstance(signature, bytes) or len(signature) != 64:
        raise SenderError('signature_invalid')
    envelope = {'payload_base64': base64.b64encode(payload_bytes).decode('ascii'),
                'signature_base64': base64.b64encode(signature).decode('ascii')}
    encoded = json.dumps(envelope, separators=(',', ':')).encode('ascii')
    if len(encoded) > MAX_ENVELOPE_BYTES:
        raise SenderError('envelope_too_large')
    return encoded, hashlib.sha256(payload_bytes).hexdigest()


def post_once(opener, envelope, expected_hash, timeout):
    request = urllib.request.Request(RELAY_URL, data=envelope, method='POST', headers={
        'Accept': 'application/json', 'Content-Type': 'application/json',
        'User-Agent': 'WTOYS-Attestation-Relay/1'})
    try:
        with opener.open(request, timeout=timeout) as response:
            if response.geturl() != RELAY_URL:
                raise SenderError('relay_http_rejected')
            code = response.status
            if code not in (200, 202):
                raise SenderError('relay_http_rejected')
            raw = response.read(MAX_ACK_BYTES + 1)
    except urllib.error.HTTPError as error:
        error.close()
        raise SenderError('relay_http_rejected') from None
    if len(raw) > MAX_ACK_BYTES:
        raise SenderError('relay_ack_too_large')
    try:
        reply = json.loads(raw.decode('utf-8'))
    except (UnicodeError, ValueError):
        raise SenderError('relay_ack_invalid') from None
    if (not isinstance(reply, dict) or reply.get('ok') is not True or
            not isinstance(reply.get('payload_sha256'), str) or
            not hmac.compare_digest(reply['payload_sha256'], expected_hash)):
        raise SenderError('relay_ack_invalid')
    expected_status = 'applied' if code == 200 else 'queued'
    if reply.get('status') != expected_status:
        raise SenderError('relay_ack_invalid')
    return expected_status


def push_envelope(envelope, expected_hash, opener=None,
                  monotonic=time.monotonic, sleeper=time.sleep,
                  expires_at=None, wall_clock=time.time):
    if not isinstance(envelope, bytes) or not 0 < len(envelope) <= MAX_ENVELOPE_BYTES:
        raise SenderError('envelope_too_large')
    opener = https_opener() if opener is None else opener
    deadline = monotonic() + RETRY_BUDGET
    while True:
        if expires_at is not None and expires_at <= int(wall_clock()):
            raise SenderError('source_expired_before_delivery')
        remaining = deadline - monotonic()
        if remaining <= 0:
            raise SenderError('relay_not_applied')
        try:
            status = post_once(opener, envelope, expected_hash, min(HTTP_TIMEOUT, remaining))
        except (urllib.error.URLError, TimeoutError, OSError):
            status = 'transport_retry'
        if monotonic() > deadline:
            raise SenderError('relay_not_applied')
        if expires_at is not None and expires_at <= int(wall_clock()):
            raise SenderError('source_expired_before_delivery')
        if status == 'applied':
            return
        if deadline - monotonic() <= RETRY_INTERVAL:
            raise SenderError('relay_not_applied')
        sleeper(RETRY_INTERVAL)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prepare-only', action='store_true', help='Create a public signed test envelope without POST.')
    parser.add_argument('--output', help='Public test envelope output path, used only with --prepare-only.')
    args = parser.parse_args(argv)
    try:
        if args.prepare_only and not args.output:
            raise SenderError('prepare_output_required')
        if args.output and not args.prepare_only:
            raise SenderError('output_requires_prepare_only')
        seed = load_signing_seed()
        payload = fetch_google()
        if payload['expires_at'] <= int(time.time()):
            raise SenderError('source_expired_before_signing')
        envelope, digest = prepare_envelope(payload, seed)
        if payload['expires_at'] <= int(time.time()):
            raise SenderError('source_expired_before_delivery')
        if args.prepare_only:
            Path(args.output).write_bytes(envelope)
            print('attestation relay envelope prepared')
            return 0
        push_envelope(envelope, digest, expires_at=payload['expires_at'])
        print('attestation relay applied')
        return 0
    except SenderError as error:
        # Error values are fixed internal codes, never network responses or keys.
        print('attestation relay failed: ' + str(error), file=sys.stderr)
        return 1
    except Exception:
        print('attestation relay failed: unexpected_failure', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
