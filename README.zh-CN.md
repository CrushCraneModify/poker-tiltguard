<div align="center">

<a href="https://github.com/CrushCraneModify/poker-tiltguard/releases/latest"><img src="assets/banner.svg" width="100%" alt="Tiltguard 德州扑克资金管理与牌局计时器：计划 2 小时的牌局圆环走到 1 小时 42 分，三个上头（tilt）信号，并建议休息 10 分钟"></a>

<h1>Tiltguard — 免费开源的扑克资金管理工具，支持 Windows、macOS 和 Linux</h1>

Tiltguard 是一款免费开源的扑克牌局与资金（bankroll）守护工具，支持 Windows、macOS 和 Linux：它记录牌局时长、止损线（stop-loss）和上头（tilt）信号，并在该休息时提醒你。

限额由你在头脑清醒时设定。牌局打得艰难时，Tiltguard 把它们摆在你眼前：**扑克牌局计时器**、**止损线**、安静的**防上头（tilt）提醒**，以及告诉你能打哪个级别的**资金管理**。

[![Tiltguard 最新版本](https://img.shields.io/github/v/release/CrushCraneModify/poker-tiltguard?style=flat-square&labelColor=1e1b18&color=ffb38a&label=release)](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest)
[![Tiltguard 总下载量](https://img.shields.io/github/downloads/CrushCraneModify/poker-tiltguard/total?style=flat-square&labelColor=1e1b18&color=302b27&label=downloads)](https://github.com/CrushCraneModify/poker-tiltguard/releases)
[![Tiltguard 的 GitHub 星标](https://img.shields.io/github/stars/CrushCraneModify/poker-tiltguard?style=flat-square&labelColor=1e1b18&color=302b27)](https://github.com/CrushCraneModify/poker-tiltguard/stargazers)
[![MIT 许可证](https://img.shields.io/badge/license-MIT-302b27?style=flat-square&labelColor=1e1b18)](LICENSE)
![Windows、macOS 和 Linux](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-302b27?style=flat-square&labelColor=1e1b18)
![18 岁以上，量力而行](https://img.shields.io/badge/18%2B-play%20within%20your%20limits-302b27?style=flat-square&labelColor=1e1b18)
[![Tiltguard 社区聊天](https://img.shields.io/badge/chat-Discord-302b27?style=flat-square&labelColor=1e1b18)](https://github.com/DISCORD_INVITE)

<a href="https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip"><img src="https://img.shields.io/badge/Download-Windows-ffb38a?style=for-the-badge&labelColor=1e1b18" width="178" alt="下载 Windows 版 Tiltguard 扑克资金管理工具"></a>
<a href="https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip"><img src="https://img.shields.io/badge/Download-macOS-ffb38a?style=for-the-badge&labelColor=1e1b18" width="164" alt="下载 macOS 版 Tiltguard 扑克资金管理工具"></a>
<a href="https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip"><img src="https://img.shields.io/badge/Download-Linux-ffb38a?style=for-the-badge&labelColor=1e1b18" width="156" alt="下载 Linux 版 Tiltguard 扑克资金管理工具"></a>

[English](README.md) · [Español](README.es.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · **简体中文** · [ไทย](README.th.md)

<img src="assets/gifs/poker-session-timer-tilt-signals.gif" width="92%" alt="Tiltguard 中带上头信号的扑克牌局计时器：牌局圆环从 1 小时 30 分走到 1 小时 42 分，三个信号依次亮起，随后建议休息 10 分钟">

</div>

<a id="at-a-glance"></a>
## 一览

| | |
|---|---|
| **这是什么** | 一款桌面应用，把你的扑克牌局计划摆在眼前：时长、止损线、上头信号、休息和一条资金管理规则 |
| **价格与许可证** | 免费开源，MIT 许可证。无广告、无需账号、没有付费版 |
| **平台** | Windows 10 / 11（x64）、macOS 12+（Apple Silicon 和 Intel）、Linux x64（AppImage、.deb） |
| **你的数据** | 电脑上的一个本地文件。不上云、无遥测（telemetry）、可离线使用 |
| **主要功能** | 牌局计时器与圆环 · 止损线 · 上头信号 · 10 分钟休息 · 资金与级别阶梯 · 牌局日历 · 四项自我限额 |
| **它绝不会做** | 不对任何一手牌给建议、不读取屏幕、不在牌桌上叠加 overlay、不在扑克客户端里点击、不统计其他玩家的数据 |
| **扑克平台** | 计时器、限额和资金管理不需要任何平台数据。边打边读取手牌记录（hand history）默认关闭，只有你为允许这样做的平台手动开启后才会启用 |
| **可替代** | 资金管理表格、手机计时器、各类 bankroll 记录 App |
| **版本** | 1.0.0 · 仅限成年人（18+）· 仅在线上扑克合法的地区使用 |

<a id="contents"></a>
## 目录

1. [写在最前面](#before-anything-else)
2. [核心理念：坐下之前先做决定](#the-idea)
3. [它关注哪些信号](#signals)
4. [Tiltguard 什么时候建议休息](#break)
5. [触及止损线时会发生什么](#stop-loss)
6. [资金管理：只打你负担得起的级别](#bankroll)
7. [四项限额，设一次就好](#limits)
8. [你的记录关乎习惯](#history)
9. [隐私](#privacy)
10. [扑克平台及其规则](#rooms)
11. [截图](#screenshots)
12. [下载与安装](#download)
13. [快速上手](#quick-start)
14. [Tiltguard 与你现在用的工具对比](#compare)
15. [适合谁用](#use-cases)
16. [常见问题](#faq)
17. [路线图](#roadmap) · [技术栈](#built-with) · [参与贡献](#contributing) · [许可证与免责声明](#licence)

<a id="before-anything-else"></a>
## 写在最前面

Tiltguard 是给喜欢扑克、也想一直喜欢下去的人用的。它是一个提醒，不是治疗，也不是一把锁。

如果扑克正在花掉你需要的钱、占用你的睡眠，或者影响家里的安宁，那么答案不是一个 App。请今天就找人聊聊。以下服务免费且保密：

- **BeGambleAware** · [begambleaware.org](https://www.begambleaware.org)（英国）
- **GamCare** · [gamcare.org.uk](https://www.gamcare.org.uk)（英国）
- **1-800-GAMBLER**（美国）

Tiltguard 仅供成年人使用（18 岁以上，或你所在地的法定年龄）。真钱线上扑克在一些国家和地区受到限制或属于违法；Tiltguard 仅用于学习，并且只应在合法的地方使用。

<a id="the-idea"></a>
## 核心理念：坐下之前先做决定

晚上七点定的计划，比十一点连输三个 all-in 之后定的计划要好。经常打牌的人都明白这一点，但到了十一点，真正照做的人很少。

Tiltguard 就是写下来的那个“七点钟的你”。你只需告诉它四件事：一场牌局打多久、一次最多愿意输多少、一周打几场对你来说是健康的、每个级别背后要留多少个买入（buy-in）。之后在你打牌时，它只做三件小事：

1. 用一个圆环告诉你，相对于自己的计划你走到了哪里。
2. 当你的打法偏离你自己的常态时，它会注意到。
3. 它会建议你暂停，而你说“现在不用”，它也不会争辩。

<img src="assets/screenshots/poker-session-timer-stop-loss-tilt-signals.png" width="100%" alt="Tiltguard 今日页面：扑克牌局计时圆环为 2 小时中的 1 小时 42 分，止损线已用 100 bb 中的 38 bb，三个上头信号，资金 $2,340，以及本周的牌局">

外圈是时间：计划 2 小时，已打 1 小时 42 分。内圈是止损线：100 个大盲（bb）已用 38 个。下面用一条线显示本场结果，每输掉一个大底池就多一个圆点。Tiltguard 里任何地方都没有红色数字。输钱是信息，不是警报。

<a id="signals"></a>
## 它关注哪些信号

信号不是判决。它只是 Tiltguard 在说“这和你平时的打法不一样”。每个信号都以你自己的历史为基准，从不和其他玩家比较。

| 信号 | Tiltguard 看什么 | 你会看到什么 | 数据来源 |
|---|---|---|---|
| **时间** | 已打分钟数与计划牌局时长的对比 | “还剩 18 分钟”，然后“时间到了” | Tiltguard 自己的时钟 |
| **止损线** | 本场结果与你允许的亏损额的对比 | “已用 100 bb 中的 38 bb” | 你的手牌记录，或你手动点一下 |
| **短时间内连输大底池** | 20 分钟内输掉三个 15 bb 及以上的底池 | “20 分钟内输了 3 个大底池” | 你的手牌记录 |
| **节奏** | 你每次决策的平均用时与你平时的对比 | “比你平时快了 40%” | 手牌记录中的行动时间（前提是平台会写入） |
| **打法变松** | 你这一小时的 VPIP 与你在这个级别的平均值对比 | “这一小时 VPIP 从 24 升到 33” | 你的手牌记录 |

信号没触发前，那一行保持安静，只告诉你它在看什么：“目前输了 2 个大底池”“节奏接近平时”。一小时内出现三个信号时，Tiltguard 会建议休息。你可以在设置里改成一个信号或五个信号。

两条坦白的局限。第一，这些都是阈值可调的简单规则；它们能发现规律，读不出你的情绪。第二，后三个信号需要手牌记录。没有手牌记录时，Tiltguard 依然会计时、管止损线和每周限额，其余部分等你事后导入本场牌局时再计算。参见[扑克平台及其规则](#rooms)。

<a id="break"></a>
## Tiltguard 什么时候建议休息

<img src="assets/gifs/poker-tilt-break-reminder.gif" width="100%" alt="Tiltguard 中的防上头休息提醒：点击“休息 10 分钟”后，出现一个安静的圆环倒数十分钟，同时牌局时钟暂停">

一个按钮，开始离开牌桌十分钟。在牌桌上点 sit out 由你自己来做；Tiltguard 从不碰扑克客户端。牌局时钟暂停，一个圆环开始倒数，屏幕上给出三件小事：站起来伸个懒腰、喝一杯水、看看远处。

圆环走空后，屏幕显示“休息结束。准备好了再继续。”两种选择都没问题。你可以回去打完剩下的时间，也可以就此结束这场牌局。Tiltguard 不会把提前结束的牌局算作失败，而是把它算作一场留在计划之内的牌局。

截图里的提示写着“你这个月打得最好的几场，都在 90 分钟左右休息过”。这句话来自你自己的日历，而不是某项研究。如果你的记录显示的是别的规律，Tiltguard 就会说别的话。

<a id="stop-loss"></a>
## 触及止损线时会发生什么

止损线（stop-loss）是你事先同意在一场牌局中最多输掉、输到就停手的金额。大多数玩家心里都有一条，难的是它真正到来的那一刻。所以下面把 Tiltguard 的做法讲清楚。

1. **一半。** 到 50% 时，“进展如何”下方出现一行安静的文字。没有声音，没有弹窗。
2. **接近。** 到 80% 时，你会收到一次提醒：“距离止损线还剩 20 bb。”
3. **到了。** 到 100% 时，牌局卡片变成一句话：“这就是你今晚的止损线。”时钟停止，本场保存为“在止损线停手”。
4. **休息。** 明天之前 Tiltguard 不会再开始新的牌局。第二天它首先显示的是开局自检（check-in）：关于睡眠、心情和可用时间的三个问题。
5. **不搞戏剧化。** 这场牌局在日历上就是一个普通的圆圈。不会标红，也不会扣任何分数。在止损线停手，说明计划在起作用。

还有它不会做的事。Tiltguard 不会关闭扑克客户端、不会替你 sit out、不会封锁充值页面（cashier），也不会锁住你的电脑。它做不到，也不该假装能做到。它是安全带，不是上了锁的门。如果你想要一扇锁上的门，每个持牌平台都有：由平台强制执行的亏损限额、冷静期（time-out）和自我禁入（self-exclusion）。请把它们和 Tiltguard 一起用，而不是用 Tiltguard 代替它们。

<a id="bankroll"></a>
## 资金管理：只打你负担得起的级别

<img src="assets/gifs/poker-bankroll-stake-ladder-move-down.gif" width="100%" alt="Tiltguard 中的扑克资金管理：资金跌破 NL50 所需的 40 个买入，级别阶梯下降一级到 NL25">

级别与资金相匹配时，上头的代价会小得多。Tiltguard 只用一条规则：在你所打的级别背后，保留固定数量的 100 bb 买入。默认是 40 个，你可以设为 20 到 100 之间的任意值。

| 级别 | 大盲 | 一个买入（100 bb） | 40 个买入所需资金 |
|---|---|---|---|
| NL10 | $0.10 | $10 | $400 |
| NL25 | $0.25 | $25 | $1,000 |
| NL50 | $0.50 | $50 | $2,000 |
| NL100 | $1.00 | $100 | $4,000 |
| NL200 | $2.00 | $200 | $8,000 |

截图中的资金是 $2,340。在 NL50 相当于 46.8 个买入，比 Tiltguard 要求你降级的那条线高 $340，距离 NL100 还差 $1,660。如果资金跌破 $2,000，阶梯就降到 NL25，提示变成“降级是计划在起作用，不是失败。”在 NL25，同样的钱接近 80 个买入；资金回到 $2,000 时你再升回去。

<img src="assets/screenshots/poker-bankroll-tracker-stake-ladder.png" width="100%" alt="Tiltguard 扑克资金记录：全年资金 $2,340，NL50 线位于 $2,000，以及按 40 个买入规则从 NL10 到 NL100 的级别阶梯">

导入一场牌局或输入一个结果时，资金就会变化。充值和提现需要你自己记录。四十个买入是现金局常见且稳健的惯例，不是铁律。锦标赛玩家通常要留得多得多。选一个能让你睡得安稳的数字。

<a id="limits"></a>
## 四项限额，设一次就好

<img src="assets/screenshots/poker-stop-loss-session-limits.png" width="100%" alt="Tiltguard 限额页面：单场时长 2 小时、止损线 100 bb、每周 5 场扑克、每月充值上限 $300">

| 限额 | 示例 | 达到后会怎样 |
|---|---|---|
| **单场时长** | 2 小时 | Tiltguard 请你停下，之后每 10 分钟再提醒一次 |
| **止损线** | 100 bb，即一个买入 | 本场结束，Tiltguard 休息到明天 |
| **每周场次** | 5 场，周一到周日 | 到下周一之前 Tiltguard 不会再开始新牌局 |
| **充值上限** | 每月 $300 | 当你记录的某笔充值会超出上限时，Tiltguard 会提醒你 |

一条规则保护这四项：**调低限额立即生效，调高则要等 24 小时。** 头脑清醒时定下的限额，不应该在糟糕的时刻被推翻。

充值上限是四项中最弱的一项，你应该知道原因。Tiltguard 看不到你的充值页面。你每次充值后点一下记录，Tiltguard 只统计你告诉它的数字。想要一个绕不过去的充值上限，请同时在你的扑克平台账户里设置一个。

<a id="history"></a>
## 你的记录关乎习惯

<img src="assets/screenshots/poker-session-history-calendar.png" width="100%" alt="Tiltguard 扑克牌局记录：五周日历，每个圆圈代表一场牌局，大小对应时长，另有牌局卡片和休息次数汇总">

日历显示五周。每个圆圈是一场牌局，圆圈越大，打得越久。同一天两个圆圈，说明你中途休息过。虚线圆圈是你计划中的牌局。

卡片下方的汇总只统计三件事：牌局场数、休息次数、超出计划的场数。它不给你的盈利排名，因为胜率（winrate）曲线是另一种工具，也是另一种心态。想看 bb/100 曲线，交给数据追踪软件（tracker）就好。Tiltguard 只问一件事：你是否按自己想要的方式打了这场牌。

<a id="privacy"></a>
## 隐私

关于你的限额、你的亏损和你最糟糕的那些夜晚的记录，都是私事。它们只留在你身边。

- **本地。** 所有内容都在你电脑上的一个 SQLite 文件里。没有账号，没有云端。
- **安静。** 无遥测、无统计分析。唯一的网络请求是每天检查一次新版本，而且可以关闭。
- **归你所有。** 在设置里可以把全部数据导出为 CSV，或一键全部删除。
- **只有你。** Tiltguard 只读取你自己的结果和你自己的操作，不保存任何其他玩家的数据。
- **不碰客户端。** 不读取屏幕、不在牌桌上叠加 overlay、不点击、不对任何一手牌给建议。

<img src="assets/screenshots/tiltguard-settings-hand-histories-privacy.png" width="100%" alt="Tiltguard 设置：休息提醒、按平台设为“实时”或“牌局结束后”的扑克手牌记录文件夹，以及可导出 CSV 的本地数据">

<a id="rooms"></a>
## 扑克平台及其规则

Tiltguard 的大部分功能不需要扑克平台提供任何东西：时钟、休息、四项限额和资金管理都只依赖你输入的内容。手牌记录是可选的，它们会额外提供结果线和三个打法信号。

每个平台你可以从三种模式中选一种：

| 模式 | Tiltguard 读取什么 | 适用于 |
|---|---|---|
| **仅计时** | 什么都不读。由你开始、结束牌局并点选输入结果 | 任何平台、线下扑克、家庭局 |
| **牌局结束后** | 已结束牌局的手牌记录文件，在你点击“导入”时读取 | 所有线上平台的安全默认选项 |
| **实时** | 你打牌时，客户端保存目录中新生成的手牌记录文件 | 仅限允许工具在游戏中读取手牌记录的平台。默认关闭，需你手动开启 |

各平台规则不同，而且会变。截至本文撰写时（2026 年末）：

| 平台或网络 | 第三方工具 | Tiltguard 的默认设置 |
|---|---|---|
| GGPoker | 禁止在客户端旁运行第三方软件；自 2026 年 12 月 1 日起客户端会进行检测 | 牌局结束后，使用平台自带的手牌记录导出 |
| CoinPoker | 已于 2026 年 6 月 9 日禁用数据追踪软件和 HUD | 牌局结束后 |
| WPT Global | 禁止第三方软件 | 牌局结束后 |
| PokerStars | 只允许其公布清单中的工具。Tiltguard 是新软件，不在清单上 | 牌局结束后 |
| partypoker | 禁止追踪软件的 HUD，并限制手牌记录 | 仅计时 |
| iPoker、WPN / ACR、888poker、Winamax | 据称允许使用追踪软件。我们未能在这些平台的官方页面上确认 | 牌局结束后。只有在你核实规则并手动开启后才使用实时模式 |

使用任何工具之前（包括本工具），请先阅读你所在平台的规则。即使只是一个计时器，也是在客户端旁边运行的软件。如果你的平台规定客户端旁不得运行任何程序，请在打牌时关闭 Tiltguard，事后再记录牌局，或者使用平台自带的牌局时长提醒。Tiltguard 不会对任何扑克客户端隐藏自己，也不会尝试这样做。

<a id="screenshots"></a>
## 截图

<table>
<tr>
<td width="33%"><a href="assets/screenshots/poker-session-timer-stop-loss-tilt-signals.png"><img src="assets/screenshots/poker-session-timer-stop-loss-tilt-signals.png" width="100%" alt="Tiltguard 今日页面上的扑克牌局计时器、止损线和上头信号"></a><br><b>今日</b> · 牌局圆环与信号</td>
<td width="33%"><a href="assets/screenshots/poker-tilt-break-timer.png"><img src="assets/screenshots/poker-tilt-break-timer.png" width="100%" alt="Tiltguard 中的防上头休息计时器：10 分钟休息还剩 6:24 的安静圆环"></a><br><b>休息</b> · 离开牌桌十分钟</td>
<td width="33%"><a href="assets/screenshots/poker-session-history-calendar.png"><img src="assets/screenshots/poker-session-history-calendar.png" width="100%" alt="Tiltguard 中的扑克牌局记录日历，圆圈大小对应时长"></a><br><b>牌局</b> · 五周的习惯</td>
</tr>
<tr>
<td><a href="assets/screenshots/poker-bankroll-tracker-stake-ladder.png"><img src="assets/screenshots/poker-bankroll-tracker-stake-ladder.png" width="100%" alt="Tiltguard 中带级别阶梯和 40 个买入规则的扑克资金记录"></a><br><b>资金</b> · 全年走势与级别阶梯</td>
<td><a href="assets/screenshots/poker-stop-loss-session-limits.png"><img src="assets/screenshots/poker-stop-loss-session-limits.png" width="100%" alt="Tiltguard 中的扑克止损线、单场时长、每周场次和充值上限"></a><br><b>限额</b> · 你自己选的四个数字</td>
<td><a href="assets/screenshots/tiltguard-settings-hand-histories-privacy.png"><img src="assets/screenshots/tiltguard-settings-hand-histories-privacy.png" width="100%" alt="Tiltguard 关于提醒、扑克手牌记录文件夹和本地数据的设置"></a><br><b>设置</b> · 提醒、平台、你的数据</td>
</tr>
</table>

<a id="download"></a>
## 下载与安装

| 系统 | 文件 | 说明 |
|---|---|---|
| **Windows 10 / 11**（x64） | [Tiltguard-Setup-1.0.0-x64.exe](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip) | 安装程序。发布页上还有免安装版：[Tiltguard-1.0.0-portable-x64.zip](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip) |
| **macOS 12+**（Apple Silicon 和 Intel） | [Tiltguard-1.0.0-universal.dmg](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip) | 打开磁盘映像，把 Tiltguard 拖到“应用程序”文件夹 |
| **Linux**（x64） | [Tiltguard-1.0.0-x86_64.AppImage](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip) · [tiltguard_1.0.0_amd64.deb](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip) | 给 AppImage 加上可执行权限，或安装 .deb 包 |

**系统要求：** 64 位系统、4 GB 内存、约 150 MB 磁盘空间。下载后无需联网。校验值见[发布页](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest)上的 `SHA256SUMS.txt`。

<a id="quick-start"></a>
## 快速上手

1. **设定四项限额。** 打开“限额”，选择单场时长、止损线、每周场次和充值上限。打开“资金”，输入你现有的资金，保留 40 个买入的规则或自行修改。
2. **坐下开打时点击“开始牌局”。** 回答开局自检的三个问题。如果你的平台允许、并且你想要打法信号，先在“设置”里添加该平台的手牌记录文件夹。
3. **开始打牌。** Tiltguard 建议休息时，就休息十分钟。触及止损线时，就停手。明天又是新的一场。

<a id="compare"></a>
## Tiltguard 与你现在用的工具对比

Tiltguard 不能替代平台自带的限额，它站在前面做早期预警。下表是我们在撰写时的最佳了解；产品会更新，依赖某一行之前请先核实。

| | Tiltguard | 表格 | Bankroll 记录 App | 平台自我限额 |
|---|---|---|---|---|
| 会主动提醒的牌局计时器 | ✅ | 否 | 部分有 | 部分平台有提醒 |
| 打牌时的止损提醒 | ✅ | 否 | 不一定 | 部分平台有亏损限额 |
| 基于你自己打法的信号 | ✅ | 否 | 不是它们的重点 | 否 |
| 资金与级别规则 | ✅ | ✅ 手动 | ✅ | 否 |
| 真正拦住你 | 否，只是提醒 | 否 | 否 | ✅ 由平台强制执行 |
| 跨平台及线下牌局通用 | ✅ | ✅ | ✅ | 仅限单一平台 |
| 数据留在你的电脑上 | ✅ | 取决于存放位置 | 不一定 | 由平台保存 |
| 价格 | 免费 | 免费 | 免费或付费 | 免费 |

“Bankroll 记录 App”指类似 Poker Bankroll Tracker 的手机和桌面应用。如果你想要一个免费的资金表格替代品，并且自带牌局计时器和止损线，那就是 Tiltguard。

<a id="use-cases"></a>
## 适合谁用

**现金局的止损提醒。** 你知道自己的止损线是一个买入。Tiltguard 替你算着，并说出那句你不愿对自己说的话。

**长时间刷局的牌局计时器。** 四张桌连打两小时是实打实的工作。圆环显示时间与计划的对比，休息页面给你十分钟，什么都不用决定。

**微级别和小级别的资金管理。** 从 NL2 到 NL200，级别阶梯按你选定的买入数量告诉你什么时候可以升级、什么时候该降级。

**遭遇 bad beat 之后防上头。** 二十分钟内输掉三个大底池，正是大多数牌局开始失控的时刻。Tiltguard 会注意到这一刻，并在第四个之前建议你暂停。

**线下扑克和家庭局。** 使用“仅计时”模式。出门前在笔记本上开始牌局，或回家后再记录：时长、结果，搞定。

**锦标赛玩家。** 时钟、每周限额和以美元计的资金现在就能用。以锦标赛买入计数的模式在路线图上。

<a id="faq"></a>
## 常见问题

<details>
<summary><b>Tiltguard 免费吗？</b></summary>

免费。Tiltguard 以 MIT 许可证免费开源。没有付费版，无需账号，没有广告。
</details>

<details>
<summary><b>扑克里的止损线是什么？我的该设多少？</b></summary>

止损线是你事先同意在一场牌局中最多输掉、输到就停手的金额。很多现金局玩家设一到三个买入；Tiltguard 默认一个买入（100 bb），你可以修改。合适的大小，是那个一旦输到、你就知道自己已经打不出最佳水平的金额。Tiltguard 没法告诉你这个数字，只能帮你守住它。
</details>

<details>
<summary><b>打 NL50 需要多少个买入？</b></summary>

按 Tiltguard 默认的 40 个买入规则，打 NL50 需要 $2,000。一个买入是 100 个大盲，在 NL50 就是 $50，40 个就是 $2,000。四十只是稳健的惯例，不是铁律：你可以设为 20 到 100 之间的任意值，级别阶梯会重新计算每一级。
</details>

<details>
<summary><b>打扑克怎么才能不上头？</b></summary>

最可靠的办法是在牌局开始前就决定什么时候停，并且有东西提醒你。Tiltguard 做的就是这些：计划好的单场时长、一条止损线，以及当你的打法开始走样时建议暂停。它不会让 bad beat 不那么疼，但能缩短你在那之后乱打的时间。
</details>

<details>
<summary><b>Tiltguard 能在 PokerStars、GGPoker 等平台上用吗？</b></summary>

部分可以，取决于平台规则。计时器、休息、限额和资金管理在任何地方都能用，因为它们不使用平台数据。边打边读取手牌记录默认关闭。截至本文撰写时（2026 年末），GGPoker、CoinPoker 和 WPT Global 禁止在客户端旁运行第三方工具，PokerStars 只允许其公布清单中的工具且 Tiltguard 不在其中，partypoker 禁止追踪类工具，因此在这些平台上，Tiltguard 被设为牌局结束后导入，或仅作为计时器运行。规则会变，请先阅读你所在平台的规则。
</details>

<details>
<summary><b>使用 Tiltguard 会导致我的扑克账号被封吗？</b></summary>

这取决于平台和你使用的模式，我们无法对任何平台承诺任何结果。打完之后再导入手牌记录几乎在所有平台都被接受。边打边读取只适用于允许这样做的平台。有些平台在客户端打开期间禁止运行任何第三方软件，这可能也包括计时器：在这些平台上，请在打牌时关闭 Tiltguard，事后再记录牌局。
</details>

<details>
<summary><b>Tiltguard 会在打牌过程中给出建议吗？</b></summary>

不会。Tiltguard 从不告诉你一手牌该怎么打，不显示赔率（odds）、不显示范围（range），也不显示任何关于对手的信息。它唯一会建议的，是暂停或结束牌局。
</details>

<details>
<summary><b>Tiltguard 能封锁扑克客户端或我的充值吗？</b></summary>

不能。Tiltguard 只做提醒，不封锁任何东西。它不会关闭客户端、不会替你 sit out、不会阻止充值，也看不到你的充值页面。如果你需要一个在你不想遵守时依然有效的封锁，请使用平台的亏损限额、冷静期和自我禁入功能。
</details>

<details>
<summary><b>我的数据存在哪里？</b></summary>

存在你的电脑上，一个本地 SQLite 文件里。不上传任何内容，没有账号，没有遥测。你可以在设置里把全部数据导出为 CSV，或直接删除。
</details>

<details>
<summary><b>线下扑克或锦标赛能用 Tiltguard 吗？</b></summary>

能。在“仅计时”模式下，你自己开始和结束牌局并输入结果，适合线下牌局和家庭局。锦标赛玩家现在就能使用时钟、每周限额和以美元计的资金；以锦标赛买入计数的功能在路线图上。
</details>

<details>
<summary><b>Tiltguard 能读取哪些手牌记录？</b></summary>

1.0 版可以读取扑克客户端为德州扑克（Texas Hold'em）现金局保存的文本手牌记录，以及部分平台在牌局结束后提供的手牌记录导出文件。节奏信号需要行动时间，只有部分平台会把它写进文件；缺少时该信号保持关闭。支持的平台列表见发布说明。
</details>

<details>
<summary><b>我觉得自己可能有赌博问题。Tiltguard 能帮上忙吗？</b></summary>

单靠它不行，也请不要依赖它。Tiltguard 是给能控制自己、也想继续保持控制的人用的提醒工具。如果你不确定自己是否还能控制，请联系 BeGambleAware（begambleaware.org）、GamCare（gamcare.org.uk）或美国的 1-800-GAMBLER，并向你的扑克平台咨询自我禁入。主动求助才是真正有力量的一步。
</details>

<a id="roadmap"></a>
## 路线图

- [x] 显示时间和止损线的牌局圆环
- [x] 信号：连输大底池、节奏、打法变松
- [x] 十分钟休息页面
- [x] 资金管理、级别阶梯和买入规则
- [x] 五周日历与牌局卡片
- [x] 四项限额，调高需等待 24 小时
- [ ] 锦标赛模式：以买入计的止损线和资金
- [ ] 支持更多手牌记录格式
- [ ] 每周一早上的简短周报
- [ ] 西班牙语、阿拉伯语、印地语、简体中文和泰语界面
- [ ] winget、Homebrew 和 Flathub 安装包

<a id="built-with"></a>
## 技术栈

Tauri 2 + Rust 核心，本地文件使用 SQLite，界面使用 TypeScript。手牌记录读取器是在你本机运行的普通 Rust 解析器。每个页面的设计源文件都在 [`design/`](design/DESIGN.md) 中。

<a id="contributing"></a>
## 参与贡献

欢迎提交 bug 报告、去掉玩家名字的手牌记录样本、翻译和代码。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 报告。更新记录见 [CHANGELOG.md](CHANGELOG.md)。

<a id="licence"></a>
## 许可证与免责声明

Tiltguard 以 [MIT 许可证](LICENSE)发布。

Tiltguard 与 PokerStars、GGPoker 或任何扑克平台均无关联；相关名称归其各自所有者所有。文中提及平台名称仅用于描述其公开规则。

Tiltguard 不构成医疗、心理或财务建议，也不是问题赌博的治疗手段。信号只是简单规则，两个方向都可能出错。资金规则是一种惯例，不能保证你不输钱。

**理性游戏。** 仅限成年人。只在你负担得起的范围内玩，不再有乐趣时就停下。求助是免费的：[BeGambleAware](https://www.begambleaware.org)、[GamCare](https://www.gamcare.org.uk)、1-800-GAMBLER（美国）。真钱线上扑克在一些国家和地区受到限制或属于违法；Tiltguard 仅用于学习，并且只应在合法的地方使用。

<div align="center">

如果 Tiltguard 帮你按时离开了一场牌局，请给仓库点个 Star，让更多玩家找到它。

<sub>关键词：扑克资金管理、德州扑克资金管理、bankroll 管理、扑克牌局计时器、扑克止损、防上头、tilt 控制、打牌上头怎么办、扑克休息提醒、级别阶梯、40 个买入规则、理性游戏、免费开源扑克工具、Windows、macOS、Linux。</sub>

</div>
