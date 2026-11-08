#!/usr/bin/env python3
"""Refresh public Google revocations only. Never changes trust roots. Python 3.6+.

Run under the Android service maintenance identity after deployment approval.
The output must be outside the webroot and readable by the Android PHP worker.
"""
import argparse
import json
import os
import re
import ssl
import tempfile
import time
import urllib.request

URL = 'https://android.googleapis.com/attestation/status'
MAX_BYTES = 8 * 1024 * 1024


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError('Attestation endpoint redirect refused')


def cache_fields(header):
    fields = []
    current = []
    quoted = escaped = False
    for char in header:
        if escaped:
            escaped = False
        elif char == '\\' and quoted:
            escaped = True
        elif char == '"':
            quoted = not quoted
        elif char == ',' and not quoted:
            fields.append(''.join(current))
            current = []
            continue
        current.append(char)
    if quoted or escaped:
        raise ValueError('Malformed Cache-Control quoted value')
    fields.append(''.join(current))
    return fields


def normalize(raw, cache_control, age, now):
    data = json.loads(raw.decode('utf-8'))
    if not isinstance(data, dict) or not isinstance(data.get('entries'), dict):
        raise ValueError('Invalid revocation object')
    entries = {}
    for serial, row in data['entries'].items():
        if not re.fullmatch(r'[a-f0-9]{1,128}', serial) or not isinstance(row, dict) or row.get('status') not in ('REVOKED', 'SUSPENDED'):
            raise ValueError('Invalid revocation entry')
        entries[serial.lstrip('0') or '0'] = {'status': row['status']}
    if not isinstance(cache_control, str) or len(cache_control) > 8192:
        raise ValueError('Invalid Cache-Control header')
    # Age is delta-seconds, not a signed integer or floating-point value.
    age_text = str(age).strip()
    if not re.fullmatch(r'[0-9]+', age_text):
        raise ValueError('Invalid Age header')
    age_seconds = int(age_text) if len(age_text.lstrip('0')) <= 10 else 2147483648
    lifetimes = []
    revalidate = False
    for field in cache_fields(cache_control):
        name, separator, value = field.strip().partition('=')
        name = name.strip().lower()
        if name in ('no-cache', 'no-store'):
            raise ValueError('Upstream revocation response is not reusable')
        if name in ('must-revalidate', 'proxy-revalidate'):
            revalidate = True
        if name == 'max-age':
            value = value.strip()
            if not separator or not re.fullmatch(r'[0-9]+', value):
                raise ValueError('Invalid max-age directive')
            lifetimes.append(int(value) if len(value.lstrip('0')) <= 10 else 2147483648)
    if revalidate and not lifetimes:
        raise ValueError('Explicit lifetime required for revalidation')
    # Duplicate freshness directives are resolved conservatively. Keep the
    # original 24-hour cap-before-Age policy, never stretching cached validity.
    ttl = min(min(lifetimes) if lifetimes else 3600, 86400) - age_seconds
    if ttl <= 0:
        raise ValueError('Upstream returned expired revocation data')
    return {'fetched_at': now, 'expires_at': now + ttl, 'entries': entries}


def replace_file(destination, document):
    destination = os.path.abspath(destination)
    if os.path.islink(destination):
        raise ValueError('Symlink output refused')
    previous = os.stat(destination) if os.path.exists(destination) else None
    directory = os.path.dirname(destination)
    directory_stat = os.stat(directory)
    fd, temporary = tempfile.mkstemp(prefix='.attestation-', dir=directory)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(json.dumps(document, separators=(',', ':')).encode('utf-8'))
            stream.flush()
            os.fsync(stream.fileno())
        if hasattr(os, 'chown'):
            if previous is not None:
                os.chown(temporary, previous.st_uid, previous.st_gid)
            else:
                # The service runs as root, while PHP reads as the directory's
                # trusted group (www). Do not create an unreadable root:root file.
                os.chown(temporary, -1, directory_stat.st_gid)
        os.chmod(temporary, previous.st_mode & 0o777 if previous else 0o640)
        os.replace(temporary, destination)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    opener = urllib.request.build_opener(NoRedirect(), urllib.request.HTTPSHandler(context=ssl.create_default_context()))
    with opener.open(urllib.request.Request(URL, headers={'Accept': 'application/json'}), timeout=20) as response:
        if response.status != 200:
            raise ValueError('Unexpected attestation HTTP status')
        raw = response.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError('Revocation response too large')
        document = normalize(raw, response.headers.get('Cache-Control', ''), response.headers.get('Age', '0'), int(time.time()))
    replace_file(args.output, document)
    print('Revocation list refreshed: entries={}, expires_at={}'.format(len(document['entries']), document['expires_at']))


if __name__ == '__main__':
    main()
