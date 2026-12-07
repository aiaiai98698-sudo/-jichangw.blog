#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DOCS_DIR = ROOT / "docs"

brands = json.loads((DATA_DIR / "brands.json").read_text(encoding="utf-8"))
plans = json.loads((DATA_DIR / "plans.json").read_text(encoding="utf-8"))

def write_md(rel_path: str, content: str):
    p = DOCS_DIR / rel_path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content.strip() + "\n", encoding="utf-8")

# 1. 12 /recommend/* secondary pages
RECOMMEND_PAGES = [
    ("value", "高性价比机场推荐：20–35元月付与百元年付实算对比", "在非 historical 且提供明确套餐表的品牌中，结合每 GB 单价与流量周期挑选高性价比方案。例如光速云流光版（¥34/268GB，¥0.127/GB）、量子版（¥68/568GB，¥0.120/GB）、微风乘风版（¥27/200GB，¥0.135/GB）以及轻量年付光速云（¥99/年 69GB/月）。", "<BudgetBrandFinder />"),
    ("stable", "稳定机场怎么选？专线架构、晚高峰真相与多入口风险控制", "“稳定”无法靠广告词证明。选择相对稳健的路线应同时核查：1）是否拥有明确线路架构（如 IEPL/BGP）；2）是否有较早建档记录（如 2020 年建档的光速云、星岛梦）；3）是否提供月付短周期供本地运营商实测验证，并用一次性备用包对冲主线波动。", "<AffiliateCta brandSlug=\"guangsuyun\" :compact=\"true\" />"),
    ("established", "老牌机场档案研究：2020–2023年建档品牌对比与核查", "在 33 家档案中，明确记载建档年份较早的包括光速云（2020年）、星岛梦（2020年）以及 2023 年阵营（暮光加速、飞猫云、微风网络、唯兔云、二猫云）。需谨记：建档早仅是来源资料背景，购买前仍需核实最新入口与实际月付体验。", "<BrandDirectory />"),
    ("high-speed", "高速机场与大带宽节点研究：看懂 Mbps、MB/s 与单线程极限", "带宽标称（如单节点 2.5Gbps）代表服务器物理端口上限，不等同于个人本地家庭宽带的实际下载速率。通过观察光速云 2026-08-19 珠海联通 9Gbps 单线程测图，香港多节点单线程均速可达 375–424MB/s，但也存在个体异常节点（美国02仅1.60KB/s），因此需用原始测速图表交叉验证。", "<PlatinumLabCharts brandSlug=\"guangsuyun\" mode=\"brand\" />"),
    ("iepl", "IEPL 与 IPLC 专线机场推荐：内网跨境专线的成本与边界", "资料明确标注 IEPL 或 IPLC 专线的商业重点品牌包括光速云、微风网络、星岛梦、大佬云、速界、隐形人、U1S1、唯兔云、光年梯、二猫云等。需要理解的是，专线避开公网国际出口拥塞，但仍受国内 BGP 入口质量与商家单节点并发负载影响。", "<UnitCostCalculator />"),
    ("clash", "Clash 兼容机场推荐：严选支持第三方订阅的服务商", "并非所有机场都支持 Clash Verge Rev 或 FlClash。本站严选明确支持第三方订阅导入的品牌（如光速云支持 Clash / Shadowrocket，而隐形人明确不支持第三方订阅，飞猫云政策待核实）。建议直接使用下方兼容查询器过滤。", "<ClientCompatFinder />"),
    ("beginner", "新手机场入门推荐：自研免配置客户端 vs 通用订阅学习成本", "纯新手如果不希望面对 YAML 配置文件与分流规则，可先了解具备自研客户端的品牌（如飞猫云主打登录即用，光速云同时提供自研端与 Clash 订阅）。如果愿意花 5 分钟学习导入订阅，长远来看使用 Clash Verge Rev 或 FlClash 的迁移自由度更高。", "<FaultDiagnosticWizard />"),
    ("multi-device", "多设备与家庭软路由机场选择：不限设备条款与网关承载", "多设备家庭或工作室用户需重点核对“同时在线设备数”与“是否允许软路由 OpenClash/PassWall2 导入”。光速云、星岛梦等档案明确记载“不限设备”，且支持第三方订阅导入桌面、手机与路由器端。", "<ClientCompatFinder />"),
    ("large-traffic", "大流量机场套餐研究：500GB 至 3TB 月重置方案算账", "重度 4K 视频、海外软件镜像下载或团队协作每月通常消耗 500GB–1500GB。客观比价可见：光速云量子版 ¥68/568GB（¥0.120/GB）、一翻云极致版 ¥95/1.2TB（¥0.079/GB）、暮光至尊版 ¥180/1500GB（¥0.120/GB）。", "<PlanPriceComparator />"),
    ("free-research", "免费机场与“一元机场”深度研究：隐性成本与风险真相", "市面上常见“免费机场”或“极低价一元入口”往往伴随着剧烈晚高峰拥塞、极高节点失效率、强制插广告或数据日志审计不明风险。机场王不虚构或推广无真实保障的免费梯子；小预算用户建议考察 ¥5–¥15 明确明码标价的入门月付或可靠年付轻量档，并在安全软件隔离下谨慎评估。", "<EvidenceExplorer />"),
    ("backup", "备用机场怎么选？一次性不限时流量包性价比横评", "对于已有主力机场的用户，买一套按月清零的备用节点是一种浪费。此时应当挑选**一次性不限时流量包**：例如光速云致敬斯诺克147（¥147/247GB，¥0.595/GB）、二猫云不限时（¥99/100GB）、唯兔云（¥100/100GB）与星岛梦（¥100/100GB）。", "<ObjectiveRankingBoard board=\"one-time\" />"),
    ("vpn-vs-airport", "传统商业 VPN 与机场代理怎么选？技术架构与消费对比", "传统海外商业 VPN 多采用整机全局隧道（WireGuard/OpenVPN），优点是品牌法务架构相对透明、一键安装；短板是对国内直连路由优化较弱、分流国内应用不便且单月美元定价偏高。机场（Proxy）基于 Clash/sing-box 规则分流，国内直连不减速、亚太中转延迟低，但服务商透明度参差不齐，更依赖数据核实。", "<AnnualCostCalculator />"),
]

for rslug, rtitle, rintro, rcomp in RECOMMEND_PAGES:
    write_md(
        f"recommend/{rslug}/index.md",
        f"""---
title: {rtitle}｜机场王
description: {rintro}
schemaType: CollectionPage
datePublished: "2026-12-07"
dateModified: "2026-12-07"
---

# {rtitle}

> **核心导读（Answer-First）**：{rintro}

## 实时数据交互筛选与核验

{rcomp}

## 相关专题与横向决策通道
- [返回 2026 综合机场推荐指南](/recommend/)
- [查看客观参数排行榜（商业与客观隔离）](/ranking/)
- [阅读光速云万字旗舰评测](/reviews/guangsuyun/)
- [打开网络学院补全基础原理](/academy/)
""",
    )

# 2. 8 /ranking/* secondary pages
RANKING_PAGES = [
    ("editorial", "商业编辑推荐榜（14家固定展示序列 · 含推广披露）", "editorial", "本榜严格遵循《商业推广披露》展示本站 14 家商业合作推荐品牌（第 1 名光速云至第 14 名小明 Cloud），明确含推广佣金关系，不代表客观价格最低或网速第一。"),
    ("monthly-price", "2026 机场月付入门门槛客观排行榜", "monthly-price", "剔除 4 家 historical 历史档案与缺少完整套餐表的品牌后，按现存记录的最低实际月付金额升序客观排序。"),
    ("annual-price", "2026 机场年付实付门槛客观排行榜", "annual-price", "仅纳入明确提供年付实际付款总额的品牌，同时列出年付实付价与折合月价，绝不混入无总价支撑的估算价格。"),
    ("unit-cost", "每 GB 单位流量成本客观排行榜（月重置与一次性分榜）", "unit-cost", "月重置套餐与一次性总流量包具有截然不同的折旧逻辑，以下严格分成两张独立榜单计算每 GB 成本。"),
    ("large-traffic", "大流量套餐榜（月重置 ≥ 500GB 档案筛选）", "unit-cost", "聚焦单月流量 500GB 及以上的高容量套餐，重点考察边际每 GB 成本降幅。"),
    ("one-time", "不限时一次性流量包客观排行榜", "one-time", "按一次性实付金额升序排列，再次提醒“不限时/永久流量”不等于服务商永久不倒闭。"),
    ("client-compat", "客户端兼容性核实榜（第三方订阅政策透明梳理）", "evidence-coverage", "严格区分“资料支持 Clash/Shadowrocket 第三方导入”“仅专属客户端不支持第三方”与“政策待核实”。"),
    ("evidence-coverage", "数据与证据完整度客观榜（研究透明度排行）", "evidence-coverage", "统计各品牌在套餐明细、2026-08-11 PNG 截图、文字测速、协议、线路与解锁图上的字段覆盖率。"),
]
for kslug, ktitle, kboard, kintro in RANKING_PAGES:
    extra = "<ClientCompatFinder />" if kslug == "client-compat" else (
        "<PlanPriceComparator />" if kslug == "large-traffic" else f'<ObjectiveRankingBoard board="{kboard}" />'
    )
    write_md(
        f"ranking/{kslug}/index.md",
        f"""---
title: {ktitle}｜机场王
description: {kintro}
schemaType: CollectionPage
datePublished: "2026-12-07"
dateModified: "2026-12-07"
---

# {ktitle}

> **排序口径说明（Answer-First）**：{kintro}

{extra}

## 延伸阅读
- [返回排行榜总控台](/ranking/)
- [阅读《评测方法与五级数据状态定义》](/methodology/)
""",
    )

# 3. 7 /pricing/* secondary pages
PRICING_PAGES = [
    ("all", "全部套餐实时价格表（225 条原始档案记录检索）", "收录全部 33 家档案提取的 225 条含价格符号套餐记录，支持按月付/年付/一次性及是否包含 historical 过滤。", "<PlanPriceComparator />"),
    ("monthly", "月付机场套餐专题：低试错成本短周期方案对比", "适合初次接触新品牌、先行验证本地宽带晚高峰连通率的用户，规避年付资金锁定风险。", "<BudgetBrandFinder />"),
    ("annual", "年付机场套餐专题：折合月价 vs 一次性实付总额核算", "重点拆解 ¥79.9–¥195 区间年付方案的真实资金投入与续费同价确认要求。", "<ObjectiveRankingBoard board=\"annual-price\" />"),
    ("one-time", "不限时一次性流量包专题：按量付费成本与盈亏平衡点", "适合低频备用用户。需牢记“不限时”仅指流量不按月作废，并非永久运营承诺。", "<ObjectiveRankingBoard board=\"one-time\" />"),
    ("low-budget", "20–30 元低预算月付机场对比专题", "以每月 ¥20–¥30 为预算上限筛选主力方案（如暮光 ¥20/120GB、光速云 ¥25/168GB、微风 ¥27/200GB）。", "<BudgetBrandFinder />"),
    ("large-traffic", "500GB+ 大流量套餐成本效率研究", "观察 500GB、700GB、1000GB、1500GB 乃至 3000GB 档位的单位成本拐点。", "<UnitCostCalculator />"),
    ("coupons", "机场优惠码与折扣排除条款台账", "汇总各品牌已知优惠码（如光速云 `AMM`、暮光 `muguang5555`、飞猫 `flycat888`、微风 `flat888`、星岛梦 `nmw888` 等），并重点列出不参与打折的入门/特惠档。", "<AffiliateCta brandSlug=\"guangsuyun\" :compact=\"true\" />"),
]
for pslug, ptitle, pintro, pcomp in PRICING_PAGES:
    write_md(
        f"pricing/{pslug}/index.md",
        f"""---
title: {ptitle}｜机场王
description: {pintro}
schemaType: CollectionPage
datePublished: "2026-12-07"
dateModified: "2026-12-07"
---

# {ptitle}

> **核心说明**：{pintro}

{pcomp}

[返回价格研究总览](/pricing/) · [查看光速云 7 档完整套餐](/pricing/guangsuyun/)
""",
    )

# 4. 10 /scenarios/* pages
SCENARIO_PAGES = [
    ("ai-office", "AI 办公网络机场选型指南：ChatGPT、Claude 与 Gemini 的风控现实", "AI 平台对代理出口 IP 干净度、ASN 类型及归属地区高度敏感。例如在光速云 2026-08-19 实测截图中，新加坡/马来西亚可同时解锁 OpenAI 与 Gemini，而香港节点对 OpenAI 多提示仅限 App 且不支持 Gemini。建议使用规则分流将 AI 域名固定指向对应有效地区节点。"),
    ("chatgpt", "ChatGPT / OpenAI 网络适配专题：为何香港节点常提示“仅 App”或受限？", "OpenAI 在香港地区并不提供正式商业网页接入，因此在常见机场的香港节点上往往出现 `仅APP(HK)` 或被 Cloudflare 拦截。解决思路是在 Clash / Shadowrocket 中为 `openai.com` / `chatgpt.com` 配置独立策略组，自动或手动指向日本、新加坡、台湾或美国原生/洁净落地节点。"),
    ("claude", "Claude 与海外 AI 编程工具（Codex/IDE）网络要求", "Anthropic Claude 对数据中心异常高并发 IP 的封号/风控策略远严于常规网页服务，且不支持香港等受限地区。建议挑选支持多地区切换（如新加坡、日本、美国、英国）、具备较低抖动（TLS RTT 稳定）并避免频繁跨洲跳变 IP 的节点配置。"),
    ("gemini", "Google Gemini 网络适配专题：2026-08-19 实测揭示的地区分化", "在光速云 2026-08-19 三网 62 节点实测图中，日本、美国、台湾、香港与欧洲节点在 Gemini 测试列多数返回失败，唯独新加坡（SG）、马来西亚（MY）与土耳其（TR）节点稳定返回解锁。使用 Gemini 时切忌盲目默认香港或日本节点，应依据实际返回情况定向分流。"),
    ("netflix", "Netflix 与 Disney+ 流媒体机场指南：原生 IP 与自制剧区分", "当代理节点并非原生住宅/地区广播 IP 时，Netflix 常只能观看自制剧（Originals）而无法解锁完整地区片库。在 2026-08-19 珠海联通 70 节点测试图中，光速云多数 JP/SG/US/TW/HK 节点显示返回对应地区解锁，但流媒体解锁随时可能随 IP 段被封锁而变化，请勿轻信“永久全解锁”。"),
    ("youtube", "YouTube 4K 观影与“送中（CN）”IP 修正说明", "4K 60fps 视频稳定加载通常要求持续下载速率达到 35–50 Mbps（约 4.5–6.5 MB/s）以上且低丢包。此外，实测图显示部分台湾与新加坡节点曾出现 YouTube 地区被识别为 `送中(CN)`（影响 Premium 后台缓存或免广告），此时只需切换其他未受污染的节点即可。"),
    ("disney-plus", "Disney+ 与区域限定内容访问条件分析", "Disney+ 的区域版权隔离与节点 IP 风险评分密切相关。在 2026-08-19 长沙电信与广西移动测图中，香港专线、日本、新加坡、美国节点大多正常解锁对应区域 Disney+，而台湾、法国、英国、德国与泰国在该次测试中多返回失败，体现出强烈的“按节点地区分化”特征。"),
    ("tiktok", "TikTok 运营与跨区内容网络环境约束", "TikTok 对设备 SIM 卡国家码、系统时区与出口 IP 纯净度要求极高，并非单靠机场节点就能解决所有直播或推流风控。即使在实测解锁图中，同一机场的新加坡、日本或香港节点也存在部分成功、部分 `失败` 或显示 `ALISG` 的差异，重度商业运营建议审慎评估独享原生环境。"),
    ("multi-device", "跨设备日常办公与家庭多设备网络配置方案", "同时拥有 Windows/Mac 笔记本、iPhone/Android 手机以及平板的家庭或团队，选型重点是：1）确认服务商“不限设备”且开放 Clash/Shadowrocket 第三方订阅；2）在家中部署 OpenWrt（OpenClash / PassWall2 / Nikki）减少每台设备单独配置客户端的维护成本。"),
    ("vpn-accelerator", "商业 VPN、游戏加速器与代理机场的边界区分", "传统商业 VPN 侧重加密整机流量、海外本地合规隐私；网络游戏加速器专攻 UDP 低抖动与游戏服务器专口转发（常采用独立客户端计费）；机场代理则面向网页、AI 与流媒体的规则分流。不要用普通机场节点代替专业游戏联机加速器期望获得 0 丢包竞技体验。"),
]
for sslug, stitle, sintro in SCENARIO_PAGES:
    write_md(
        f"scenarios/{sslug}/index.md",
        f"""---
title: {stitle}｜机场王
description: {sintro}
schemaType: Article
datePublished: "2026-12-07"
dateModified: "2026-12-07"
---

# {stitle}

> **场景结论（Answer-First）**：{sintro}

## 实测证据对照与客户端分流建议
1. **查看实测可用性矩阵**：前往[光速云 2026-08-19 解锁实验室](/lab/guangsuyun/)查看真实各节点成功与失败原始分布。
2. **利用策略组精细分流**：配合 [Clash Verge Rev](/clients/clash-verge-rev/)、[Shadowrocket](/clients/shadowrocket/) 或 [Karing](/clients/karing/) 按域名将 AI、流媒体与日常浏览拆向不同地区节点组。
3. **核算流量消耗**：使用[月度流量需求估算器](/tools/#traffic)评估 1080p/4K 视频或高频 AI 请求的真实流量需求。

<TrafficEstimator />
""",
    )

# 5. 19 /academy/* deep technical & troubleshooting articles
ACADEMY_ARTICLES = [
    ("airport-subscription-basics", "机场订阅基础：从购买套餐到客户端导入的完整流程", "机场订阅本质上是一段包含多个代理服务器地址、端口、加密协议与认证密钥的托管 URL。用户将订阅链接粘贴进支持该格式的客户端（如 Clash Verge Rev 或 Shadowrocket）后，客户端会定时拉取最新节点配置。", "### 核心操作四步走\n1. **确认协议与客户端兼容性**：先查服务商是否开放第三方订阅；若开放，确认提供 Clash YAML、sing-box JSON 还是通用 Base64。\n2. **获取官方安全客户端**：从 GitHub 官方库或对应区 App Store 下载客户端，核对系统架构（如 macOS M 芯片选 arm64）。\n3. **导入订阅并更新**：在客户端 Profiles/订阅栏填入托管链接并更新一次。\n4. **切换规则模式（Rule）**：启用系统代理或 TUN 模式前，务必选择 `Rule（规则分流）`，避免国内网站也绕道海外节点浪费流量与延迟。"),
    ("airport-vs-vpn", "机场与传统 VPN 有什么区别？协议、分流与计费差异", "传统商业 VPN（如采用 WireGuard/OpenVPN 协议）通常将全部系统流量加密打包至海外出口；而“机场”是基于 Clash/Xray/sing-box 生态的智能分流代理服务，仅让命中规则的海外域名走代理通道，国内访问保持直连。", "### 五大核心差异对照\n| 对比项 | 传统商业 VPN | 规则分流机场（Proxy） |\n|---|---|---|\n| 流量分流 | 多为全局隧道或简单白名单 | 精细化国内外规则分流（国内外自动分道） |\n| 协议抗干扰 | 传统特征较明显，直连易波动 | 支持 VLESS/Trojan/AnyTLS/Hysteria 2 与专线中转 |\n| 计费方式 | 按月/年不限流量但限制设备数 | 按月流量额度（GB）计费，许多方案不限设备 |\n| 客户端生态 | 专属闭源 App 为主 | 支持开源第三方通用客户端（Clash Verge/sing-box） |"),
    ("iepl-vs-iplc", "IEPL 与 IPLC 专线区别：跨境内网专线到底强在哪里？", "IPLC（国际私有租用线路）和 IEPL（国际以太网专线）都是电信运营商提供的点对点跨境内网传输通道，它们不经由公网常规路由节点，因此在晚高峰国际出口拥塞时抗抖动能力远强于普通直连。", "### 理性破除“专线迷信”\n1. **专线只是中间段**：用户设备依然要先经过本地电信/联通/移动宽带连向国内 BGP 入口，如果入口服务器本身负载爆满或与你所在城市跨网，依然会高延迟丢包。\n2. **商业宣传混用**：部分机场会在文案中同时出现 IEPL 与 IPLC 字样，普通消费者难以从单张测速图反向审计物理电路合同，应结合实际月付体验判断。"),
    ("bgp-transit-vs-direct", "BGP 多线中转与直连线路区别：三网跨网拥塞原理", "直连机场直接把海外 VPS IP 写进订阅，国内不同运营商夜间跨网出境极易出现 20%–40% 丢包；BGP 中转则在国内机房同时接入电信、联通、移动三条骨干线路，就近吸收用户连接后再转发至海外落地。", "### 为什么国内三网对同一机场体验差异巨大？\n在光速云 2026-08-19 三网实测中即可清晰观察到：同一批 62 个节点，长沙电信与广西移动的香港专线 TLS RTT 维持在 `20–32ms`，而河北联通部分专线 HTTPS 延迟升至 `1200ms+`。这正是运营商本地接入与跨境入口路由差异的直观体现。"),
    ("node-regions-latency", "节点地区与物理延迟参考：香港、台湾、日本、新加坡与美国怎么选？", "网络延迟受物理光速传输极限限制，跨太平洋直达美国物理延迟必然高于近邻香港。正常非拥塞条件下，华南至香港典型 RTT 约 15–40ms，日本/新加坡约 45–80ms，美国西海岸约 130–190ms。", "### 按场景挑地区\n- **日常网页与港台流媒体**：首选香港、台湾，体感响应最快；\n- **ChatGPT / Claude / Gemini 等 AI 工具**：避开香港地区限制，优先选择新加坡、日本或美国节点；\n- **低延迟游戏/特定跨区业务**：优先核实节点是否支持 UDP FullCone 以及实际抖动。"),
    ("native-ip-vs-shared-ip", "原生 IP、广播 IP 与机房 IP 区别：为什么影响 AI 与流媒体？", "在 MiaoKo 测速图中常见 `IPType`（如商宽/机房IP vs 原生住宅IP）和 `IPRisk`（LOW/MEDIUM）两列。流媒体和 AI 风控数据库会识别 IP 段注册归属与历史滥用评分，机房 IP 更容易触发验证码或地区失败。", "### 解锁不是静态永久状态\n即使服务商宣称原生 IP，一旦该节点被成千上万用户高并发用于同一 AI 或流媒体平台，IP 信誉评分仍可能下降导致“送中”或突然失效。这也是机场王坚持只标注当次测试时间表现的原因。"),
    ("traffic-multiplier", "机场流量倍率是什么意思？0.5x、1x 与 3x 倍率扣费实算", "流量倍率是机场用于平衡不同成本线路的计费系数。当你通过一个标注 `×2` 倍率的专线节点下载 `10GB` 文件时，账户后台实际扣除的流量为 `10 × 2 = 20GB`；若为 `×0.5` 倍率下载 `10GB` 则只扣 `5GB`。", "### 选购核对要点\n光速云、星岛梦等档案中均重点标明“全节点 1 倍率”，意味着套餐标称的 168GB 就是实打实的 168GB 消耗上限；若某机场低价套餐搭配高倍率节点（如 3x–5x），实际可用流量会大幅缩水。"),
    ("monthly-reset-vs-onetime", "月重置流量与一次性不限时流量怎么选？", "月重置套餐（如 25元/月 168GB）每月固定日清零恢复；一次性流量包（如 147元/次 247GB）一次买断总量，不按月清零直到用尽。", "### 盈亏平衡决策参考\n利用站内[每 GB 单位成本计算器](/tools/#unit-cost)测算：月重置方案每 GB 成本通常在 ¥0.10–¥0.20 之间，一次性包通常在 ¥0.59–¥1.46 之间。月均流量低于 25GB 的备用党买一次性包更省总钱；主力日常用户买月重置性价比远高。"),
    ("bandwidth-vs-download-speed", "网络带宽 Mbps 与下载速度 MB/s 换算及晚高峰拥塞规律", "运营商宽带和测速摘要常用 **Mbps**（兆比特每秒），而浏览器下载和 MiaoKo 截图常显示 **MB/s**（兆字节每秒）。两者严格遵循 `1 MB/s = 8 Mbps` 换算关系。", "### 常见速度参考换算\n- 100 Mbps ≈ 12.5 MB/s（已足够流畅播放多路 4K 视频）\n- 500 Mbps ≈ 62.5 MB/s\n- 为什么晚 20:30–23:00 会降速？因为全网家庭娱乐与国际出口并发达到峰值，共享型中转带宽在此时竞争最激烈。"),
    ("latency-jitter-packet-loss", "网络延迟（TLS RTT / HTTPS Ping）、抖动与丢包率怎么看？", "在专业评测图中，“延迟”分为多层：ICMP Ping 只测底层可达，**TLS RTT** 测量单次 TLS 加密数据交换往返耗时，而 **HTTPS 延迟**更贴近浏览器打开完整网页的真实体感耗时。", "### 为什么有时延迟低但网页打不开？\n如果节点发生高丢包率或极高抖动（Jitter），重传机制会导致吞吐归零（即截图中的 `0B` 异常）。同时 `UDP类型` 显示为 `FullCone` 代表 NAT 穿透条件良好，而 `Unknown` 则可能影响部分语音通话或 UDP 应用。"),
    ("network-congestion-peak", "网络拥塞与晚高峰：为什么不能只看下午 14:00 的测速图？", "下午非晚高峰（如 14:00）国际骨干网与国内中转服务器处于低负载状态，几乎所有正常线路都能跑出亮眼下载数字。但真正决定日常办公体验的是晚间 20:00–23:00 的拥塞抗压表现。", "### 审计原则\n这正是机场王在归档 `2026-08-11` 测速包与 `2026-10-19` 文字摘要时反复标明具体时间点（如 14:32、非晚高峰）并禁止跨品牌排名的原因。"),
    ("system-proxy-vs-tun", "系统代理（System Proxy）与 TUN 虚拟网卡模式区别全解", "开启系统代理时，客户端只是在系统设置中填入一个本地 HTTP/SOCKS 端口（如 `127.0.0.1:7897`），只有主动读取系统设置的浏览器会走代理；而 **TUN 模式**会创建一张虚拟网卡，在三层/四层接管整个操作系统的几乎全部 TCP/UDP/ICMP 流量。", "### 何时必须开 TUN 模式？\n当你需要让终端命令行（git/npm/pip/docker）、部分不认系统代理的桌面软件或游戏客户端走分流规则时，必须在 Clash Verge Rev / sing-box 中启用 TUN（Windows 需配合 Service Mode 权限）。"),
    ("dns-configuration", "代理客户端 DNS 基本知识：Fake-IP、Redir-Host 与防泄露", "国内网络常见的“能连上节点但打不开网页”或“国外站点解析到了错误 IP”，往往源于 DNS 污染或规则判断阶段解析失误。", "### 两种主流模式\n- **Fake-IP**：客户端拦截域名请求并瞬间返回一个 `198.18.x.x` 保留段虚拟 IP，节点拿到域名直接由海外落地端发起真实解析，速度极快且彻底防本地 DNS 泄露；\n- **Redir-Host**：真实返回解析 IP，部分老旧局域网设备或特殊软件兼容性更好，但配置不当易受本地缓存影响。"),
    ("client-kernels-explained", "客户端内核科普：Mihomo、Xray-core 与 sing-box 怎么选？", "我们日常下载的 Clash Verge Rev、v2rayN、Karing 只是“图形外壳”，真正负责加解密与路由转发的是底层二进制内核：主要是 **Mihomo (Clash Meta)**、**Xray-core** 与 **sing-box**。", "### 核心兼容性趋势\n新协议（如 VLESS Reality、Hysteria 2、AnyTLS）推动了现代内核迭代。建议淘汰早已归档停更的旧版 Clash Core，优先选择内置 Mihomo 或 sing-box 的活跃维护端。"),
    ("client-compatibility-guide", "客户端与机场订阅兼容性避坑清单", "买机场前先核对三个问题：1）服务商是否仅限自研客户端、禁止第三方导出（如隐形人）；2）是否开放标准 Clash YAML 或通用订阅；3）你的设备上是否已安装了支持对应协议（如 VLESS / Trojan / AnyTLS）的客户端。", "### 使用兼容性工具提前核验\n在[客户端兼容性查询器](/tools/#compat)中可一键过滤未确认第三方订阅政策的服务商。"),
    ("subscription-management", "多订阅管理与规则覆写技巧：主备双机场如何无缝切换", "进阶用户通常会在 Clash Verge Rev 或 Karing 中同时导入两条订阅：一条包月主力，一条 147 元不限时备用包。借助延迟测速（url-test）和故障转移（fallback）策略组，即可在主线维护时实现秒级切换。", "### 配置覆写（Mixin / Override）\n利用覆写脚本统一指定 OpenAI 走新加坡/日本组、国内应用直连、广告域名拦截，避免每次机场更新订阅冲掉个性化规则。"),
    ("troubleshooting-timeout", "节点全部超时与订阅拉取失败故障排查全流程", "遇到“全部节点 Timeout（超时）”或“更新订阅报错”时，80% 的问题源自本地系统时间误差、订阅域名被污染或残留系统代理端口冲突，而非机场服务器跑路。", "### 五步自检法\n1. **校准系统时间**：Windows/Mac 开启自动同步时间（误差需 < 90 秒）；\n2. **检查套餐状态**：确认流量未用尽且未过期；\n3. **关闭冲突软件**：排查其他 VPN、网游加速器或安全卫士冲突；\n4. **尝试开启全局或切换网络更新订阅**；\n5. **使用[交互式故障诊断向导](/tools/#fault)** 定位具体报错。"),
    ("consumer-risk-guide", "网络服务消费风险与长期订阅避坑指南", "代理服务属于非标准化跨境网络产品，存在上游机房变动、支付通道调整与服务中断风险。", "### 四条防坑守则\n1. 首次购入只买单月；\n2. 警惕无依据的“永久无限速”广告词；\n3. 不在单一服务商账户内一次性预存两年、三年费用；\n4. 远离被标为 `historical` 的过时旧链接与来历不明的搬运安装包。"),
    ("software-security-privacy", "第三方代理软件来源核实与隐私安全规范", "无论线路多快，客户端运行在你的本机拥有最高网络接管权限，因此下载渠道的真实性高于一切。", "### 必须牢记的三项红线\n1. **只从官方 GitHub Release 或官方应用商店下载**：远离搜索引擎竞价广告中的仿冒官网；\n2. **警惕第三方接管包**：例如参考资料明确提示 NekoBox 切勿使用 Google Play 上已被第三方控制的同名包；\n3. **保护 Apple ID 安全**：切勿在 iOS 系统的“iCloud 设置”中登录他人共享账号下载小火箭，避免设备被远程锁定。"),
]

for aslug, atitle, alead, abody in ACADEMY_ARTICLES:
    write_md(
        f"academy/{aslug}/index.md",
        f"""---
title: {atitle}｜机场王网络学院
description: {alead}
schemaType: TechArticle
datePublished: "2026-12-07"
dateModified: "2026-12-07"
---

# {atitle}

> **核心摘要（Answer-First）**：{alead}

{abody}

## 相关工具与延伸专题
- [打开 9 大消费与故障诊断工具](/tools/)
- [浏览 24 款第三方客户端官方来源百科](/clients/)
- [返回网络学院目录](/academy/)
""",
    )

print("Generated 12 recommend, 8 ranking, 7 pricing, 10 scenarios, and 19 academy pages.")
