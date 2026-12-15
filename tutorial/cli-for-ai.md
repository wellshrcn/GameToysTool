# W-Toys Engine 本机 CLI 使用指南 · 给 AI 智能体

适用 Windows 版 6.0.31。本文可单独交给能在玩家电脑上运行 PowerShell 的 AI。若你只能读网页，可以准备脚本和验证步骤，请把尚未在本机执行的部分标成“未验证”。

**先按玩家的任务选入口。** 制作脚本时，先读取 SDK 和节点目录，编译并用样本回放。若玩家还要求实测，再安排游戏试读和运行验证。检查设备时先查状态。仅在玩家要求实际输出，并且指定了目标、强度和时间时才驱动硬件。不要为了排错自动打开输出权限、提高上限或把单个目标扩大到全选。

## 1. 建立本机会话

使用 **W-Toys Engine.exe 同目录的 `wtoys-script.ps1`**。自定义安装时，在客户端「AI 控制 → 本机 CLI 控制」查看实际路径。CLI 通过 Windows 本机命名管道与桌面端通信，无需启动局域网 WebSocket，也无需在聊天中传递账号密码、令牌或管道名。

在同一个 PowerShell 会话中执行。下面先检查入口，再查询状态，只显示三个必要字段。

```powershell
$cli = Join-Path $env:ProgramFiles 'W-Toys Engine\wtoys-script.ps1'
if (-not (Test-Path -LiteralPath $cli -PathType Leaf)) {
    throw '请将 $cli 指向实际安装目录中的 wtoys-script.ps1'
}
& $cli help
```

`help` 在本地返回文本。其余客户端请求需要桌面端正在运行、已登录且 VIP 验证通过。普通命令在客户端锁定期间受限。

```powershell
$reply = & $cli ai-status | ConvertFrom-Json
if (-not $reply -or -not $reply.ok) { throw '未取得 CLI 状态，请检查桌面端会话和错误信息' }
$reply.data.cli | Select-Object ready, vipVerified, allowOutput
```

- `ready` 和 `vipVerified` 表示 CLI 是否就绪、会员状态是否通过验证。`allowOutput` 是本机 CLI 的设备输出开关。保持关闭也可以编辑、调试和查询。
- 命令成功时返回 `{"ok":true,"data":...}`，客户端拒绝请求时返回 `{"ok":false,"error":"..."}`。同时检查进程退出码和 JSON 的 `ok`。PowerShell 参数绑定、路径和管道连接错误可能只写到标准错误。没有成功响应时，不要推断操作成功。
- 多个配置目录并存时，用 `-DataDir` 指向当前客户端正在使用的 **data 目录**。不要把安装目录、脚本目录和数据目录混用。
- 单次请求上限为 512 KiB。复杂对象使用 UTF-8 JSON 和 `-Stdin`，一次传一个完整请求。以下两种写法只查询同一份遥控器状态，实际使用时任选一种。

```powershell
$state = & $cli remote-status | ConvertFrom-Json
$state = '{"action":"remoteStatus"}' | & $cli -Stdin | ConvertFrom-Json
```

`-Stdin` 直接使用 JSON 中的字段。把 `repo`、`file`、`revision` 都写进对象，不能靠额外的命令行参数补充。JSON 的动作名不一定能从命令名推算，例如 `remote-refresh` 对应 `remoteRefreshPeers`。没有确认动作名时，用普通命令行形式。

## 2. 先跑通一个不驱动设备的例子

目标是在测试脚本仓库里验证《天国：拯救 2》的缺血反馈。回放输入由示例提供，无需打开游戏、连接设备或启动脚本。跳过导入步骤即可检查已经安装的同名脚本。

### 2.1 读取目录，检查是否重名

```powershell
$repo = 'testing'
$file = 'kcd2-health.lua'
$project = & $cli project -Repo $repo | ConvertFrom-Json
if (-not $project.ok) { throw '无法读取测试脚本仓库' }
$project.data.files.PSObject.Properties.Name
```

只在本机检查项目清单。若已存在同名脚本，跳到第 2.3 节，用 `get` 对照节点和绑定。玩家修改过的文件应原样保留，不要把一次创建请求改成覆盖保存。

### 2.2 仅在需要新建时执行

获取仓库的[案例 JSON 原文件](https://raw.githubusercontent.com/wellshrcn/GameToysTool/main/examples/kcd2-health/kcd2-health.create.json)，在文件所在目录执行。它是完整的创建请求，含蓝图、脚本与两路数据源。先核对作用域和内容，再提交。

```powershell
$request = Get-Content -LiteralPath '.\kcd2-health.create.json' -Raw -Encoding UTF8 | ConvertFrom-Json
if ($request.action -ne 'create' -or $request.file -ne $file -or
    $request.revision -ne 0 -or $request.repo -ne $repo) {
    throw '示例的动作、文件名、修订号或目标仓库与预期不符'
}
$created = $request | ConvertTo-Json -Depth 64 -Compress | & $cli -Stdin | ConvertFrom-Json
if (-not $created.ok) { throw '创建失败，请检查同名文件及原始错误' }
```

### 2.3 读取、检查、回放

示例中节点 1 为当前生命，节点 2 为生命上限。换一张蓝图时先读取真实的节点 ID，不要沿用示例里的编号。

```powershell
$read = & $cli get -File $file -Repo $repo | ConvertFrom-Json
if (-not $read.ok) { throw '读取失败' }
$doc = $read.data.document
$doc.revision
$doc.blueprint.graph.nodes | Select-Object id, kind
$checked = & $cli check -File $file -Repo $repo | ConvertFrom-Json
if (-not $checked.ok -or -not $checked.data.ok) { throw '静态检查失败，请查看诊断' }
$frames = '[{"1":100,"2":100},{"1":75.67,"2":100},{"1":11.43,"2":100}]'
$debugged = & $cli debug -File $file -Repo $repo -SourceSamples $frames | ConvertFrom-Json
if (-not $debugged.ok) { throw '回放失败，请检查样本和绑定' }
$debugged.data.frames | ForEach-Object {
    $_.output.events | Where-Object { $_.name -eq '缺血反馈' } | Select-Object name, strength
}
```

在每帧的 `output.events` 中找“缺血反馈”。本例只有一个事件，读取 `data.frames[i].output.events[0].strength`。顶层 `output.strength` 在这三拍均为 0。上限大于零时，公式为 `(上限 − 当前血量) ÷ 上限 × 100`。

| 当前血量 | 上限 | 期望事件强度 |
| ---: | ---: | ---: |
| 100 | 100 | 0% |
| 75.67 | 100 | 24.33% |
| 11.43 | 100 | 88.57% |

实际硬件输出还取决于运行配置、目标通道和上限。回放通过只证明这几组输入下的逻辑正确。

## 3. 根据玩家需求创建或修改脚本

### 选择数据源

1. 先查 `& $cli sdk`、`& $cli catalog`、`& $cli starter-template`，读取本机支持的接口、节点、引脚、字段及模板。6.0.31 有 17 种数据源，包含固定数值。
2. 明确游戏、版本、目标窗口、事件条件、持续时间及输出名称。先找游戏公开接口、日志或已有合法数据。用 `anticheat` 核对限制。联机或有反作弊保护时，使用允许的画面采集、日志或官方遥测，跳过进程内存和引擎读取。被拦截时停止该方式。
3. 对照两个不同状态验证字段含义。例如满血和受伤时分别试读一次。血量上限没变过时，说明上限变化尚未验证。没有实测数据就保留待核对项，不要伪造地址、偏移、类名或读数。

| 需要什么 | 可用命令 |
| --- | --- |
| 游戏、窗口、模块和限制状态 | `processes`、`windows`、`process-modules`、`anticheat` |
| 画面采样、数字识别和采集状态 | `sample-pixel`、`ocr-preview`、`capture-pool` |
| 文件、日志、HTTP、WebSocket、UDP、管道的最新数据 | `channel-latest` |
| 获准的离线游戏数据源检查 | `il2cpp-search`、`il2cpp-inspect`、`unreal-search`、`unreal-inspect` |
| 本地数据探查与候选结果 | `mem-scan`、`mem-filter`、`mem-refresh`、`mem-reset`、`mem-rtti-trace`、`mem-watch-access`、`pointer-candidates`、`pointer-report`、`pointer-clear` |

### 在蓝图里组织输出

一个脚本可以有多路输入和多个输出事件。每条需要输出的分支都接到 `triggerOutput`，保存前至少要有一个有效输出。需要独立分配的事件请用不同的固定名称，例如“受击”和“阵亡”。相同事件名在运行配置里会合并。纯 Lua 模式使用 `sdk.triggerEvent(...)`。

- 白线负责执行顺序，绿线传值。第二个数据源若只提供上限，就只接数值线，避免重复触发。
- 连续联动显式设置 `durationSec=0`。运行时会按启动页强度缩放每拍的事件强度。一次性事件填正时长，按运行配置核对实际强度。避免同一状态每拍重复触发。
- 先使用现有节点。需要处理集合、历史样本或复杂计算时再用自定义 Luau。仅调整画布布局时保留原脚本和绑定。

### 编辑草稿和仓库文件

每次写操作前确认目标。仓库参数用 `testing` 或 `completed`，省略时通常是 `completed`。以下带尖括号的参数需要替换成真实值，不要原样执行。

| 操作 | CLI 参数与检查点 |
| --- | --- |
| 查看仓库 | `project -Repo testing`、`get -File <名称> -Repo testing`。打开编辑器用 `editor`，打开脚本界面用 `open`。 |
| 建立草稿 | `draft-list`、`draft-new -Repo testing -Template`、`draft-open -File <名称> -Repo testing`。检查已有草稿，保留玩家未保存的编辑。 |
| 读取草稿 | `draft-inspect -Draft <草稿ID>`，记录当前 `draftRev`。修改请求显式携带 `-Draft <草稿ID> -DraftRev <当前值>`，之后重新读取。 |
| 修改节点 | `node-add -Kind <类型>`、`node-param -Node <编号> -Pin <引脚> -Value <JSON>`、`node-binding -Node <编号> -Binding <JSON>`、`node-move`、`node-delete`。都要指定上面的草稿和修订号。 |
| 连线与批量修改 | `link-add`、`link-remove` 用 `-From 节点号:输出端口 -To 节点号:输入端口`。批量修改用 `draft-patch -Ops <JSON数组>`。使用目录里的端口键，别猜界面文案。 |
| 验证草稿 | `draft-probe -Draft <草稿ID> -Node <编号>` 试读指定数据源。`draft-debug` 按样本回放。 |
| 保存草稿 | `draft-save -Draft <草稿ID> -DraftRev <当前值> -Repo testing`。只有任务要求关闭时才用 `draft-close`。 |
| 编译外部蓝图 | `graph -BlueprintFile <蓝图文件> -Strict`。文件只放含 `mode` 和 `graph` 的蓝图对象，完整创建请求请用 `-Stdin`。编辑源码后用 `sync-code -BlueprintFile <蓝图文件> -SourceFile <源码文件>` 核对反向同步结果。 |
| 新建或保存文件 | 新建用 `create`。更新用 `save -File <名称> -Revision <当前版本> -Repo testing`，提交相符的源码、蓝图和元数据。版本取自 `get` 的 `data.document.revision`。它与 `draftRev` 不通用。 |
| 参数与文件管理 | 临时参数用 `-Params <JSON>`。`save-params` 会替换已保存的参数集合。`move-repo` 需要明确来源和目的仓库，`delete` 会删除文件。 |

传入 `-Metadata` 时填写 `appName`、有效的 HTTP(S) 地址 `downloadUrl`、`description` 和 `remark`，`version` 可选。缺资料时向玩家索取，别填虚构链接。出现修订冲突时重新读取、对比、合并，不能直接把修订号加一重试。

### 验证与运行

- `check` 做静态检查。单源回放用 `debug -Samples '[100,80,0]'`，多源用 `-SourceSamples`，两种样本只选一种。按节点 ID 填每拍的值，每次 1 至 256 拍。提供脚本文件名及仓库参数。
- `probe -File <名称> -Repo testing` 试读主数据源。其他来源用 `probe -Binding <JSON>` 或按节点 `draft-probe`。多源不能只验证第一项。
- `run -File <名称> -Repo testing -Monitor` 会启动仅监看任务，不向硬件输出。启动节点仍可能执行文件操作。先检查脚本内容，再决定是否需要启动。单独的 `monitor -Id <任务ID>` 只打开监控窗口。
- 已获授权的设备运行可用 `devices` 核对可选通道，通过 `-EventOverrides` 或 `-Targets` 分配。优先让玩家在启动页确认各事件和目标的对应关系。
- `status` 返回当前会话的 `active` 和 `recent`。用 `trace -Id <任务ID>` 查看指定任务，用 `stop -Id <任务ID>` 停止它。结束后可查 `runtime-history`。`stop-all` 影响当次会话的所有脚本，不能用它清理单次测试。

## 4. 设备查询与遥控器

### 先选目标

```powershell
$list = & $cli remote-devices | ConvertFrom-Json
if (-not $list.ok) { throw '通道查询失败' }
$list.data.channels | Select-Object scope, deviceName, actuatorName, maxStrength
```

在本机用 `data.channels` 匹配用户指定的设备和通道。使用同一行的 `deviceId` 和 `actuatorId`。一个设备可以有多个执行器，同名设备也可能有多个。不能确定时先请用户选择。

| scope | 代表的通道 |
| --- | --- |
| `local` | 本机已连接的设备 |
| `mutual` | 普通互控中对方授权的远程设备 |
| `masterSlave` | 主仆绑定中获准控制的远程设备 |

`remote-refresh` 发起刷新并立即返回当前快照。对端回复后，再用 `remote-devices` 复查。远端条目的 `maxStrength` 是标称值，不能用它推断实际输出或对方设备当前强度。离线、解绑或目标消失后，停止向原目标发送请求。

### 按任务选择命令

以下是命令参考。尖括号表示调用方要填写的参数。带输出、配置、删除、监听或停止作用的命令只在相应任务中使用。启用 CLI 输出和启用 WebSocket 输出是两个不同的设置。

| 功能 | 命令与参数 |
| --- | --- |
| 状态及权限 | `ai-status`、`ai-configure -AllowOutput true` 或 `false`。局域网服务另有 `-WsEnabled`、`-WsAddress`、`-WsPort`、`-WsToken`、`-WsAllowOutput`。本机脚本开发不需要启用它。 |
| 连接 | `device-scan -Enabled true` 或 `false`，`device-connect -Device <ID>`、`device-disconnect -Device <ID>`。 |
| 备注和上限 | `device-alias -Device <ID> -Alias <名称>`、`device-limit -Device <ID> -Actuator <通道ID> -Limit <0到100>`。上限只按玩家明确要求设置。 |
| 查看遥控器 | `remote-status` 查看当前设备、任务和监听状态。`remote-waveforms` 查询真实的内置和自定义波形名及采样。 |
| 手动输出 | `remote-output` 可用 `-Device <ID> -Actuator <通道ID>` 选单通道，或用 `-Targets` 传由 `deviceId`、`actuatorId` 组成的对象数组。只有明确要求全选时才用 `-AllLocal` 或 `-AllRemote`。指定 `-Strength` 和有限的 `-DurationMs`，按需用 `-Waveform` 或 `-Samples`。不省略持续时间，避免持续输出。 |
| 波形库 | `remote-waveform-save -Name <名称> -Samples <采样数组>`、`remote-waveform-delete -Name <名称>`。覆盖前核对已有名称。 |
| 波形预览 | `remote-waveform-preview` 会驱动真实设备。指定一个设备和执行器、强度、波形名或采样数组，结束用 `remote-waveform-preview-stop`。 |
| 定时 | `remote-timer-list`、`remote-timer-start`、`remote-timer-stop -TaskId <任务ID>`。启动模式 `-StartMode` 可取 `immediate`、`delay`、`clock`，分别对应立即、延迟、预约。延迟用 `-DelayMs`，预约用 `-StartDate`、`-StartTime`。 |
| 定时模板 | `remote-timer-templates` 读取模板，`remote-timer-template-delete -TemplateJson <完整模板JSON>` 删除指定模板。 |
| 设备循环 | `remote-cycle-start`、`remote-cycle-stop`。选定目标用 `-Targets`，换道间隔用 `-IntervalMs`。 |
| 鼠标与滚轮速度 | `remote-mouse-speed-status`、`remote-mouse-speed-start`、`remote-mouse-speed-configure`、`remote-mouse-speed-stop`。滚轮对应 `remote-wheel-speed-status`、`remote-wheel-speed-start`、`remote-wheel-speed-configure`、`remote-wheel-speed-stop`。灵敏度参数为 `-Threshold`。 |
| 键盘与鼠标按键 | `remote-keyboard-status`、`remote-keyboard-start`、`remote-keyboard-stop`、`remote-keyboard-stop-all`。鼠标对应 `remote-mouse-input-status`、`remote-mouse-input-start`、`remote-mouse-input-stop`、`remote-mouse-input-stop-all`。按键用 `-Keys` 或 `-Codes`，触发方式为 `timed` 或 `hold`。 |

### 停止时先分清范围

| 目标 | 选择 |
| --- | --- |
| 只停一个手动通道 | `remote-stop -Device <设备ID> -Actuator <通道ID>`，多个指定通道用 `-Targets`。 |
| 停止手动输出 | 无目标的 `remote-stop` 会扩大到整组手动输出。**不要单独传 `-AllLocal` 或 `-AllRemote` 试图限制它的范围。** |
| 遥控器急停 | 6.0.31 的 `remote-emergency-stop` 停止遥控器相关输出与工具任务。**正在运行的脚本会继续运行，局域网服务也不会因此关闭。** 该版本内置帮助仍有旧的“全局”描述。 |
| 单个脚本任务 | 在 `status` 中核对 ID，再用 `stop -Id <任务ID>`。 |
| 任务管理器中的指定任务 | `tasks-list` 查目标，再用 `tasks-stop -TaskKind <类别> -TaskId <任务ID>`。类别取 `output` 或 `program`。 |

## 5. 页面、窗口与设置

- `navigate -Page <页面>` 可选 `overview` 首页、`devices` 设备连接、`script` 脚本中心、`tools` 应用工具、`discipline` 自律模式、`remote` 遥控器、`tasks` 运行任务、`agent` AI 控制、`partners` 主仆绑定、`mall` 商城、`settings` 设置和 `vip` 会员。
- `app-window -Target main -State focus` 聚焦主窗口。其他目标有 `floating`、`device-panel`、`remote-window` 和 `editor`。每个窗口支持的状态不同，先查本机帮助并检查响应。
- `app-settings-get` 读取当前配置。`app-settings-set` 可调整 `-Theme`、`-Accent`、`-ReduceMotion`、`-CloseToTray`。只传玩家要求更改的字段。

## 6. 故障处理与交付

| 遇到的情况 | 处理办法 |
| --- | --- |
| 找不到脚本或管道 | 核对安装目录、桌面端登录状态和当前配置目录。检查本机 CLI 状态，无需开启网络监听。 |
| VIP、锁定或输出权限错误 | 说明客户端返回的限制。让账号持有人处理登录和权限，不索取密码或验证码。 |
| 写入超时或修订冲突 | 用 `get`、`draft-inspect` 或 `status` 核对实际状态再决定下一步，避免重复创建、重复启动或覆盖玩家修改。 |
| 有读数，硬件没有反应 | 依次检查事件条件、事件输出、运行模式、执行器分配、目标在线状态和上限。不要自动提高强度。 |

向玩家汇报时写明操作对象、仓库和修订号，分开列出已完成的静态检查、样本回放、游戏试读和硬件验证。说明还在运行的任务及其停止方法。不要粘贴包含用户信息、设备标识、口令、个人路径、近期活动或整份项目的原始响应。

[脚本教程](./README.md) · [案例说明](../examples/kcd2-health/README.md) · [项目首页](../README.md)
