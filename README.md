<div align="center">

<img src="https://www.wellshr.top/images/logo.png" alt="W-Toys Engine Logo" width="96" height="96" />

# W-Toys Engine

**Windows 下一代游戏、生理信号与 AI 驱动的智能体感联动引擎**
<br />
*Next-Generation Windows Game, Biometric & AI Haptic Interaction Engine — Built with Rust, Tauri 2, Vue 3, Three.js & Luau*

<p>
  <a href="https://github.com/wellshrcn/GameToysTool/releases/latest">
    <img src="https://img.shields.io/github/v/release/wellshrcn/GameToysTool?style=for-the-badge&label=PC%20Release&color=00d2ff" alt="Latest Release" />
  </a>
  <a href="https://github.com/wellshrcn/GameToysTool/releases">
    <img src="https://img.shields.io/github/downloads/wellshrcn/GameToysTool/total?style=for-the-badge&label=Downloads&color=7c3aed" alt="Downloads" />
  </a>
  <a href="https://github.com/wellshrcn/GameToysTool/stargazers">
    <img src="https://img.shields.io/github/stars/wellshrcn/GameToysTool?style=for-the-badge&color=f59e0b" alt="Stars" />
  </a>
  <img src="https://img.shields.io/badge/Devices-84%20Brands%20%C2%B7%203%2C364%20Models-10b981?style=for-the-badge" alt="Supported Devices" />
  <img src="https://img.shields.io/badge/Core-Rust%20%C2%B7%20Tauri%202%20%C2%B7%20Luau-f43f5e?style=for-the-badge" alt="Tech Stack" />
  <img src="https://img.shields.io/badge/License-Commercial%20%C2%B7%20Low--Cost%20Subscription-3b82f6?style=for-the-badge" alt="Commercial Subscription" />
</p>

<p>
  <a href="https://www.wellshr.top/pc.php"><b>🌐 PC 官网</b></a> ·
  <a href="https://github.com/wellshrcn/GameToysTool/releases/latest"><b>⬇️ 下载最新版</b></a> ·
  <a href="https://www.wellshr.top/tutorial.php"><b>📖 使用教程</b></a> ·
  <a href="./tutorial/README.md"><b>🎬 脚本实战教程</b></a> ·
  <a href="https://www.wellshr.top/devices.php"><b>🎮 兼容设备清单</b></a> ·
  <a href="https://x.com/WELLS_HR_CN"><b>𝕏 实机演示</b></a> ·
  <a href="https://www.wellshr.top/invest.php"><b>🤝 Investor Relations</b></a>
</p>

</div>

---

## 为什么是 W-Toys Engine？

大多数体感联动工具仍停留在「单品牌封闭协议 + 简陋内存修改器 + 手写易碎脚本」的阶段。
**W-Toys Engine Windows 客户端** 从底层用 **Rust 原生全栈重构（26.7 万+ 行工程代码）**，将**统一蓝牙设备引擎、17 类零侵入游戏取数内核、全屏「蓝图 × Luau」双向同构编辑器、AI 智能体全栈制谱、蓝牙手柄与 BLE 心率闭环、视频/音频/通知/直播/3D 小游戏/自律模式**与**双向加密远程互控**深度整合为一套高性能桌面互动引擎。

<div align="center">
  <img src="https://www.wellshr.top/assets/site-20261108/pc-client-home-v6.jpg" alt="W-Toys Engine Windows PC 客户端实机界面" width="88%" />
  <br />
  <sub><b>W-Toys Engine Windows 客户端实机界面</b> · Rust + Tauri 2 + Vue 3 全栈重构（持续迭代至 V6.0.43+）</sub>
</div>

<br />

<div align="center">

| 84 品牌 / 3,364 款型号 | 17 类零侵入取数 SDK | 130+ 条 AI 原生 CLI 指令 | 26.7 万+ 行 Rust 全栈工程 |
| :---: | :---: | :---: | :---: |
| 统一 BLE 协议引擎与签名设备库<br />电刺激 / 震动 / 伸缩 / 旋转全覆盖 | Unity Mono / IL2CPP (含 Unity 6000.3)<br />Unreal 4.25–5 · WGC 视觉 · 遥测 | 完整 CLI + 局域网 WebSocket<br />让 AI 实时画蓝图并自动验收脚本 | 原生 WinRT BLE · Luau 沙箱<br />双向 AEAD 加密 · RSA-3072 验签 |

</div>

---

## 系统架构全景

```mermaid
flowchart LR
    subgraph IN["多维信号输入层（零侵入 · 多模态）"]
        G1["游戏只读反射<br/>Mono · IL2CPP v24–v39+ · UE4/5"]
        G2["反作弊零接触视觉<br/>纯 WGC 共享池 · 血条 · OCR · UI 门控"]
        G3["官方遥测与通道<br/>HTTP · WS · UDP · Pipe · LogTail"]
        B1["生理与外设输入<br/>BLE 0x180D 心率 · Xbox 手柄震动"]
        M1["互动应用与 AI<br/>视频 · 音乐 · 通知 · 直播 · 3D小游戏 · 自律 · AI"]
    end

    subgraph CORE["W-Toys Engine 核心引擎（Rust + Luau 沙箱）"]
        BP["全屏蓝图 × Luau 双向同构编译器<br/>AST 双向同步 · 多帧无硬件回放 · 数据探查"]
        ARB["多触发器事件连线与优先级仲裁<br/>独立通道并行 · 同通道 (P优先级/强度/时序) 抢占"]
        SCHED["任务优先级调度器 & 安全保护<br/>拖拽排序 · 断线归零 · 分级急停 · 反作弊熔断"]
    end

    subgraph OUT["低延迟执行与远程中继"]
        BLE["WinRT 原生低延迟 BLE 引擎<br/>84 品牌 · 3,364+ 型号 · 94/94 GATT 族"]
        RELAY["双向 AEAD 加密远程中继<br/>远程互控 · 主仆绑定 · 控制方优先级排序"]
    end

    G1 & G2 & G3 --> BP --> ARB --> SCHED
    B1 & M1 --> SCHED
    SCHED --> BLE
    SCHED --> RELAY
```

---

## 旗舰核心：新一代「蓝图 × Luau」游戏脚本系统

脚本系统是 W-Toys Engine 最核心的护城河。无论你是**完全不懂代码的普通玩家**、**喜欢精细调参的进阶创作者**，还是**希望让 AI 几分钟自动适配新游戏的极客**，都能在这套体系里一步到位。

### 1. 脚本中心：四仓管理 + 云端公共脚本广场

- **完成脚本仓库 / 测试脚本仓库**：将打磨好的正式脚本与开发中的测试脚本清晰隔离，支持按更新时间、名称、版本号或**自定义拖拽排序**，右键一键编辑、安全重命名、另存副本、跨仓移动。
- **公共脚本广场（38+ 款官方审核游戏脚本）**：按游戏名、脚本名或进程名秒搜，支持按名称与热度排序。点击「直接运行」后脚本**仅在内存中加载执行（不落盘明文源码）**，开箱即玩。
- **我的共享管理**：自制脚本可直接提交到社区共享，支持多版本迭代、查看审核状态/驳回原因与申请下架。

### 2. 全屏「蓝图 × Luau」双向同构编辑器（Blueprint Studio）

彻底告别「纯节点太死板」与「纯代码难上手」的二选一：

- **真·双向同构画布**：左侧卡片式节点库直接拖拽或右键搜索节点，连线即时编译出干净的 **Luau 沙箱代码**；在右侧代码区修改可识别表达式、分支与引脚，Rust AST 引擎实时反向同步回蓝图节点；点击任意节点或源码行双向高亮定位。
- **零门槛可视化取数辅助**：
  - 顶栏「选择游戏」一键绑定目标进程并自动回填画布节点；
  - 内置 **PointerExplorer（指针/特征码探查面板）**，支持扫描/溯源结果一键回填；
  - 视觉节点内置**窗口截屏取点、划线段、框选 ROI、5 标记点 AND/OR 门控与 60 秒自动学习**；
  - 文本/遥测通道内置实时报文监控窗，**划词右键一键生成门禁正则与数值提取正则**。
- **无硬件回放与全链路调试**：
  - 「数据探查」支持一键全源实时试读，立即验证游戏读数是否准确；
  - 「离线多帧回放」在不触发任何真实硬件的前提下注入测试样本，直接把每帧求值贴在画布节点旁与底部「变量监视」面板；
  - 底部 4 标签控制台实时汇总**运行日志、CLI 调用记录、变量监视与编译错误诊断**。

### 3. 17 类零侵入游戏取数 SDK（单机 / 反作弊网游 / 遥测全路线打通）

| 适用路线 | 内置数据源节点 | 核心技术亮点 |
| :--- | :--- | :--- |
| **无反作弊单机 / 合作**<br />*(外部只读结构化反射)* | `sourceMono`<br />`sourceIl2cpp`<br />`sourceUnreal` | **免改游戏文件、免装 Mod、重启不失效**：<br />• **Unity Mono**：支持 64 位外部进程导出探测，原生支持数组 / `List<T>` `[i]` 下标越界检查、内联结构体自动穿透（自动扣 0x10 头）与原始偏移。<br />• **Unity IL2CPP**：原生支持 `global-metadata` **v24–v39+（已适配最新 Unity 6000.3）**、列表下标与聚合 **`[max] / [sum] / [min] / [avg] / [count]`**、无静态单例时 `@instance` 堆实例直读，以及专为混淆游戏打造的 **`@类名` / `锚点字段:类型#N` 零偏移语义选择器**。<br />• **Unreal Engine 4.25–5**：支持 `LocalPlayer` 子类属性链、`FStructProperty` / 位域 `FBoolProperty`，以及 **`nearestDistance` 3D 最近实体空间距离联动**。 |
| **非通用原生游戏引擎**<br />*(特征码指针链)* | `sourcePointer` | 优先采用带 `??` 通配符的 **AOB 特征码定位**（自动解算 x64 RIP-relative 全局单例指令）与多级指针链；配套只读 `mem-rtti-trace` 反向指针 + MSVC RTTI 类名溯源与 `mem-watch-access` 硬件断点观测。 |
| **反作弊竞技网游**<br />*(零内存接触 WGC 视觉)* | `sourceLinearPixel`<br />`sourcePixelPoint`<br />`sourceOcr`<br />`sourceUiTemplate` | **严禁读内存/注入，纯外部画面识别**：<br />• 底层统一走纯 **Windows.Graphics.Capture (WGC)** 共享采集池（多脚本复用单会话，Rust RAII 绑定任务生命周期，停止即释放无系统黄框残留）；<br />• **线性血条/护甲识别**支持九宫格锚点、宽屏/异形屏宽高比自适应、`bandRadius` 抗锯齿、`localContrast` 抗半透明与三帧中值抗闪烁；<br />• 内置 **Rust 进程内 WinRT 原生 OCR** 与 **抗半透明 UI 边缘骨架模板门控**（支持动态背景提纯），切菜单/开背包自动静默。 |
| **官方遥测与外部通道** | `sourceHttpPost`<br />`sourceWebSocket`<br />`sourceUdp` / `sourcePipe`<br />`sourceLogTail` / `sourceFileJson`<br />`sourceJson` / `sourceAudioPeak`<br />`sourceConstant` | 原生对接 **CS2 GSI** 等 Steam 官方配置型遥测（配合 `ensureSteamFile` 启动前自动定位 Steam 目录并安全生成配置文件，绝不覆盖已有文件）、Minecraft / 饥荒等日志与 JSON 数据帧、`stringInput` 启动参数输入与音频电平采集。 |

### 4. 可视化事件连线板、`P1~P4` 优先级仲裁与悬浮监控

- **启动页逐事件自由调参**：打开任意脚本即可看到其内置全部事件（例如《疯狂兔子人》的「自己死亡」与「好友/本地2P死亡」，或动作游戏的「快感攀升 / 掉血 / 破甲 / 死亡惩罚」），玩家**无需改一行代码**即可分别拖动滑块自定义**触发强度、持续时长（实时 / 3秒 / 5秒 / 10秒 / 0~600秒 / 持续）与波形**，支持一键恢复默认。
- **可视化执行器连线板 & 精确仲裁**：右侧连线板可自由把不同事件连向不同本机或远程设备通道（甚至同一事件广播给多台设备）：
  - **绑定不同通道**：各通道完全独立并行、互不干扰；
  - **绑定同一通道且同时生效**：按 **`优先级 P（数字越大越优先）→ 强度越高越优先 → 后触发覆盖先触发`** 精准仲裁，高优先级脉冲结束后自动无缝接回仍在有效期内的低优先级事件，绝不互相归零。
- **跨局待机不误触 + 反作弊启动门控**：可先开脚本再开游戏；游戏退出、切图或断流时保留任务与设备绑定并自动归零，新局重连后重建采样基准，避免两局血量差造成误触发；同时支持「**仅监看模式**」不连玩具先看曲线。
- **独立可锁定任务监控悬浮窗**：实时展示输出强度历史曲线、顶部主指标卡片、模块数据列表与逐帧触发追踪；支持透明度调节、置顶与**一键锁定鼠标穿透**（不挡游戏操作，任务停止时自动解除穿透关闭，无幽灵窗口残留）。

### 5. AI-Native 全栈自动制谱（把做脚本交给 AI）

- **130+ 条结构化 CLI 命令（`wtoys-script.ps1`）**：完整覆盖反作弊核查、引擎符号搜索、WGC 截屏采样、UI 模板提取、蓝图画布实时增量构建（用户肉眼可见 AI 一步步添节点、连线、填元数据）、全源试读、多帧回放验收及设备控制。
- **云端热更新官方 AI 提示词**：在编辑器顶栏点击「复制给 AI 的提示词」，自动从云端拉取最新全套制谱 SOP、反作弊红线与避坑规范，直接粘贴给 **Antigravity / Claude Code / Cursor / Codex** 等 AI 助手，即可让 AI 自动连接本机编辑器完成新游戏脚本制作与验收。
- **局域网 WebSocket 控制中心**：开放局域网智能体接入能力，带独立设备输出权限开关、鉴权令牌与调用日志审计。

---

## 全软件功能全景（不止于游戏脚本）

除了游戏脚本引擎，W-Toys Engine 内置了覆盖日常娱乐、影音、外设、生理与远程互动的全套工具矩阵：

| 功能模块 | 入口位置 | 核心能力详解 |
| :--- | :--- | :--- |
| **🔌 多品牌统一设备连接 & 设备浮窗** | `设备连接` / `设备浮窗` | 支持 **84 品牌 · 3,364 款型号**（DG-Lab 郊狼 2.0/3.0、负鼠、役次元一/二代、Lovense、Satisfyer、Svakom、LELO、Kiiroo、We-Vibe、HoneyPlayBox、MonsterPub、羞羞哒、ZALO、MysteryVibe 等）；Windows 端 **94/94 GATT 设备族**全路径对齐；内置 WinRT 低延迟电刺激直连驱动、通道上限实时生效、设备备注、双击快捷测试与桌面置顶设备浮窗。 |
| **🎛️ 全能遥控器 & 独立弹窗** | `遥控器` | 统一操控本机、普通互控与主仆设备；**60 FPS 实时波形曲线**、内置与自定义波形库、**鼠标速度 / 滚轮速度跟随**、**全局键盘 / 鼠标按键联动**、**定时任务与设备循环切换**；一键弹出为独立遥控窗口。 |
| **🎮 蓝牙手柄震动监听** | `手柄监听` | 监听兼容 **Xbox 蓝牙震动协议**的手柄左右马达实时强度、6 秒动态曲线与监听日志，左右马达可分别映射至不同执行器，**无需脚本通吃绝大多数支持震动的手柄游戏**。 |
| **❤️ 心率联动（限时免费）** | `应用工具` | 扫描并连接**任意开启标准 BLE 心率广播（`0x180D / 0x2A37`）**的手表、手环与心率带（首次核验真实心率后自动记住，下次一键重连）。支持**反向联动**（低心率加强、高心率平滑衰减保护停振）、正向联动与自定义区间，所有规则自由调节。<br />配备 **60 FPS 动画可锁定穿透桌面心率悬浮窗**：平滑滚动 BPM 数字 + 同步真实心跳节拍的心形动效 + 60 Hz 实时心电图 Canvas。 |
| **🎬 视频联动** | `应用工具` | 选取任意本地播放器或浏览器窗口并自由框选局部画面区域，实时捕捉画面往返运动节拍（每秒往返次数），提供**杯类 / 蛋类双映射模式**、实时运动轨迹曲线与每通道独立强度上限。 |
| **🎵 音乐律动** | `应用工具` | 捕获系统实时音频流，驱动沉浸式动态频谱背景，支持剧烈程度与多设备通道映射，让音乐节奏直接化作体感律动。 |
| **🔔 Windows 通知联动** | `应用工具` | 接入 Windows 通知中心与推送日志，自动发现本机桌面应用并筛选指定通知来源，收到消息即按自定义强度、脉冲时长、冷却时间与波形自动触发反馈。 |
| **📺 B 站直播联动** | `应用工具` | 连接 B 站直播间，实时响应观众弹幕关键词与礼物打赏事件，触发对应的波形与强度互动。 |
| **✨ 捣蛋鬼模式** | `应用工具` | 自定义随机等待时间区间、随机强度区间、最长动作时长与候选波形池，启动后在设定范围内完全不可预测地随机发动刺激。 |
| **🎲 3D 物理小游戏游乐场 & 摩斯密码** | `应用工具` | 基于 **Three.js** 打造的 5 款全屏 3D 交互小游戏：**3D 俄罗斯轮盘 · 3D 华丽抽卡包 · 3D 霓虹大转盘 · 3D 物理掷骰子 · 3D 赌场 21 点**，以及独立全屏**摩斯密码互动窗**，局内胜负与结果直接联动真实设备奖惩。 |
| **🛡️ 自律模式** | `自律模式` | 专注工作/学习防摸鱼系统：设定目标专注时长，自由挑选「工作软件白名单」与「摸鱼软件 / 浏览器关键词黑名单」，检测到分心摸鱼即触发警示与惩戒，持续专注达标赢取倒计时减时与奖励。 |
| **📡 加密远程互控 & 主仆绑定** | `主仆绑定` / `设备连接` | 官方双向 AEAD 加密中继，支持互控码建联与主仆授权；支持**多控制方拖拽排序优先级**、对方实时状态桌面悬浮窗、各链路独立急停，控制方与接收方上限严格隔离互不干扰。 |
| **⚙️ 统一任务管理器 & 屏幕准星** | `运行任务` / `作者私货` | 所有脚本、手柄、心率、视频、律动与遥控任务统一纳管，**拖动任务卡片即可实时调整通道抢占优先级**，系统托盘一键「关闭任务」或「全局急停」；另附作者私货 **FPS 屏幕中心置顶准星**。 |

---

## 安全架构、反作弊红线与隐私保护

- **严格反作弊红线**：面对 EAC、BattlEye、VAC、Vanguard、ACE 等带反作弊的竞技网游，官方规范与审核机制**严禁任何进程内存读取或注入**，只采用纯外部 WGC 零接触画面识别或游戏官方遥测接口，并内置实时反作弊熔断门控（`requireNoAnticheat`）。
- **端到端通信与更新防篡改**：
  - 核心业务网关与签名设备库全面采用 **双向 AEAD 加密信封（AES-256-GCM + HKDF-SHA256 + 防重放）**；
  - 客户端自动更新内置 **RSA-3072 公钥验签**（`.exe.sig` 绑定版本号与安装包 SHA-256 摘要），验签通过才允许静默升级。
- **多重硬件安全兜底**：电刺激全局上限默认 `0`（须用户主动解锁安全范围）、首次连接与断线重连先发归零帧、信号超时自动归零，并区分遥控器停止与托盘全局急停，任何时刻都能毫秒级切断输出。

---

## 快速开始

### 下载 Windows 客户端（Win10 / Win11 64 位）

| 下载渠道 | 适用场景 | 地址 |
| :--- | :--- | :--- |
| **国内高速加速线路** *(推荐)* | 中国大陆用户，Win10 / Win11 64 位直连高速下载 | [官网下载页（自动同步最新版）](https://www.wellshr.top/pc.php#download) |
| **GitHub Releases 官方直链** | 海外用户 / 查看完整更新日志与 `.sig` 签名 | [Releases Latest](https://github.com/wellshrcn/GameToysTool/releases/latest) |

> **安装与升级提示**：已安装旧版 W-Toys Engine 的用户直接覆盖安装即可自动保留配置；从 `V6.0.31` 起支持软件加载页自动检测新版、校验 RSA-3072 签名并一键静默升级。

### 关于订阅与收费说明

> [!IMPORTANT]
> **W-Toys Engine 并非免费软件（采用低价订阅制）。**
>
> - **免费体验与付费功能**：本机设备搜索连接、基础遥控器以及**心率联动（限时免费）**等功能可直接免费使用；蓝图/Lua 游戏脚本系统、公共脚本广场、蓝牙手柄震动监听、视频联动、音乐律动、通知/直播联动、捣蛋鬼模式、3D 小游戏、自律模式、加密远程互控与主仆绑定、AI 局域网控制等完整进阶能力需要开通会员订阅。
> - **为什么不是免费软件**：从 26.7 万+ 行 Rust 原生桌面端全栈重构、持续自费采购真机并适配 84 品牌 / 3,364 款设备协议，到全天候运行的加密远程中继节点、高速下载加速线路、云端脚本审核与长期高频迭代，作者在研发时间、测试硬件与服务器带宽上投入了极高的真实成本。
> - **费用非常亲民**：为了让大家都能轻松用上，订阅定价已经压得非常便宜；你的每一份订阅都将直接支撑服务器长期稳定运行、新设备适配与持续功能更新，感谢对独立开发者的理解与支持！

### 仓库内实战教程与示例（视频 · AI CLI · 完整蓝图案例）

本仓库内置一套从零上手蓝图脚本与 AI CLI 自动制谱的完整图文/视频教程与可运行案例：

<div align="center">
  <a href="./tutorial/README.md">
    <img src="./tutorial/cover.jpg" alt="跟着《天国：拯救 2》做第一张血量蓝图 — 实战视频教程封面" width="72%" />
  </a>
  <br />
  <sub>点击封面进入 <a href="./tutorial/README.md"><b>《天国：拯救 2》血量蓝图实战教程</b></a>（含 1080p · 8 分 31 秒中文配音与字幕完整视频）</sub>
</div>

<br />

| 仓库教程与案例 | 内容说明 | 直达入口 |
| :--- | :--- | :--- |
| **🎬《天国：拯救 2》血量联动脚本实战教程** | 1080p 完整演示（8 分 31 秒 / 23 章节），从 3 个样本练连线、特征码/基址偏移核对到真实试读验算 | [图文教程与章节索引](./tutorial/README.md) · [下载 1080p 视频 (66 MB)](https://github.com/wellshrcn/GameToysTool/raw/refs/heads/main/tutorial/W-Toys-KCD2-v2.mp4)<br />[完整口播稿](./tutorial/narration.md) · [简体中文字幕 SRT](./tutorial/zh-CN.srt) |
| **🤖 给 AI 的本机 CLI 使用指南** | 教 AI 助手通过本机 CLI（`wtoys-script.ps1`）连接编辑器、探索游戏并增量绘制/调试脚本 | [阅读指南](./tutorial/cli-for-ai.md) · [复制给 AI 的 Markdown 原文](https://raw.githubusercontent.com/wellshrcn/GameToysTool/main/tutorial/cli-for-ai.md) |
| **💬 AI 查基址与偏移提示词范例** | 五轮可直接复制的 AI 提问模板、核对方法及本次试读使用的特征码与偏移参数 | [查看五轮提示词](./tutorial/ai-prompts.md) |
| **🧩《天国：拯救 2》完整蓝图示例** | 含蓝图、Lua 源码与双数据源配置的完整案例，支持不连设备直接导入测试仓试读 | [案例导入与试读说明](./examples/kcd2-health/README.md) · [下载案例 JSON](https://github.com/wellshrcn/GameToysTool/raw/refs/heads/main/examples/kcd2-health/kcd2-health.create.json) |

### 官网文档与实用工具

| 资源 | 说明 | 入口 |
| :--- | :--- | :--- |
| **PC 新手使用教程** | 安装升级、郊狼 v3 配对技巧、驱动排查、脚本运行与 `P1~P4` 优先级详解 | [tutorial.php](https://www.wellshr.top/tutorial.php) |
| **支持设备查询目录** | 搜索全部 84 个品牌、3,364 款已适配蓝牙设备型号 | [devices.php](https://www.wellshr.top/devices.php) |
| **AI 游戏脚本制作实战指南** | 反作弊红线、6 步 CLI 流程、各引擎真实案例，可直接喂给 AI 助手 | [下载 .md 文档](https://www.wellshr.top/download/W-Toys-Engine-AI-%E8%84%9A%E6%9C%AC%E5%88%B6%E4%BD%9C%E5%AE%9E%E6%88%98%E6%8C%87%E5%8D%97.md) |
| **Lua 蓝图编辑器与 SDK 手册** | 蓝图 × Luau 双向架构、17 类取数 SDK 与沙箱执行机制 | [下载 .md 文档](https://www.wellshr.top/download/W-Toys-Engine-Lua-%E8%84%9A%E6%9C%AC%E7%BC%96%E8%BE%91%E5%99%A8%E4%B8%8ESDK%E8%AF%B4%E6%98%8E.md) |
| **W-Toys 公开 BLE 硬件协议** | DIY 与第三方硬件无缝接入规范 | [protocol.php](https://www.wellshr.top/protocol.php) |
| **蓝牙 BLE 支持检测脚本** | 双击检测电脑蓝牙适配器是否支持低功耗蓝牙（BLE） | [下载检测脚本 (.bat)](https://www.wellshr.top/download/WToys_Engine_BLE_Check.bat) |

---

## 同生态配套产品（简要介绍）

除本仓库主打的 **Windows PC 客户端** 外，W-Toys 生态还提供以下配套产品与开放协议（账号与统一 BLE 协议体系互通）：

- **📱 Android App（Android 8.0+）**：支持蓝牙直控、音频/体感控制、手游/背词联动及伴侣远程控屏，正全面转向 Google Play 全球化发行（[查看详情](https://www.wellshr.top/app.php)）。
- **🎛️ ESP32-C6 自研实体遥控器**：2.16" AMOLED 触屏 + 三实体键盲操 + 六轴体感，固件内置 264 款型号，脱机直连最多 3 台设备并支持 Web OTA（[查看详情](https://www.wellshr.top/controller.php)）。
- **📡 W-Toys 公开 BLE 硬件协议**：面向 DIY 创客与第三方硬件免费开放的标准蓝牙接入规范（[协议文档](https://www.wellshr.top/protocol.php)）。

---

## 社区、实机演示、反馈与合作

- **实机视频演示（X / Twitter）**：[@WELLS_HR_CN](https://x.com/WELLS_HR_CN) — 持续更新游戏联动、实体遥控器、心率悬浮窗等真实实机演示
- **官方交流与问题反馈（QQ 群）**：`1007959399` — 遇到蓝牙连接问题可在软件「设备连接」页点击 **「上传设备日志」**，并附设备型号、软件版本和问题发生时间进群反馈，方便快速定位
- **官方主页**：[https://www.wellshr.top](https://www.wellshr.top)
- **商务合作与战略投资（IR）**：[https://www.wellshr.top/invest.php](https://www.wellshr.top/invest.php)
- **联系作者**：`wells_hr@qq.com`

---

## 授权说明与安全声明

- **软件授权**：本仓库用于 **W-Toys Engine** 官方安装包发布、更新签名分发及使用文档维护。W-Toys Engine 桌面客户端与云端服务为独立开发的商业软件（非免费软件，采用低价订阅制），未经授权禁止破解、倒卖或二次打包分发；公开硬件协议（[W-Toys BLE 协议](https://www.wellshr.top/protocol.php)）免费向所有 DIY 创客与硬件开发者开放。
- **成人合规与安全使用**：本软件及配套硬件**仅限年满 18 周岁的成年人**在合法、安全、自愿的前提下使用；使用电刺激类设备前请务必阅读设备原厂安全说明，严禁将电极放置于心脏、颈部或头部等危险区域，并在软件内由低到高循序调节安全上限。

<div align="center">
  <br />
  <sub>Crafted with Rust &amp; Passion by <b>WELLS_HR · 白银威尔科技工作室</b></sub>
</div>
