#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DOCS_DIR = ROOT / "docs"

brands = json.loads((DATA_DIR / "brands.json").read_text(encoding="utf-8"))
plans = json.loads((DATA_DIR / "plans.json").read_text(encoding="utf-8"))
clients = json.loads((DATA_DIR / "clients.json").read_text(encoding="utf-8"))
compat_list = json.loads((DATA_DIR / "compatibility.json").read_text(encoding="utf-8"))
avail_list = json.loads((DATA_DIR / "availability.json").read_text(encoding="utf-8"))
aff_list = json.loads((DATA_DIR / "affiliate-links.json").read_text(encoding="utf-8"))

compat_by_slug = {c["brandSlug"]: c for c in compat_list}
avail_by_slug = {a["brandSlug"]: a for a in avail_list}
aff_by_slug = {a["brandSlug"]: a for a in aff_list}
plans_by_slug = {}
for p in plans:
    plans_by_slug.setdefault(p["brandSlug"], []).append(p)

def write_md(rel_path: str, content: str, overwrite=True):
    p = DOCS_DIR / rel_path
    if p.exists() and not overwrite:
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content.strip() + "\n", encoding="utf-8")

# Custom deep research angles for reviews (never template-swapping!)
CUSTOM_ANGLES = {
    "twilight": {
        "focus": "付款周期跨度、1.5TB 高流量档位与多设备覆盖能力研究",
        "thesis": "暮光加速在商业推荐序列中居第 02 位，核心特点在于拥有 9 档完整阶梯（月付 ¥20–¥180 涵盖 120GB–1500GB、年付 ¥109/70GB/月、定制 ¥600 以及三档 150GB/400GB/800GB 一次性包）。与光速云相比，暮光加速月付起步更低（¥20 vs ¥25），但一次性流量包门槛明显更高（¥219 vs ¥147）。",
        "diff": "BGP 智能调度与全平台覆盖定位，拥有 1500GB/月大流量选项，而缺席 2026-08-11 原始测速 PNG 截图，是选型时需核验的证据短板。",
    },
    "flycat": {
        "focus": "专属客户端免配置体验与第三方订阅政策待核实边界",
        "thesis": "飞猫云商业序列第 03 位，主打“下载专属客户端登录即用、无需用户自己选客户端或导订阅”的新手低门槛体验，学生版年付 ¥84（50GB/月，折合 ¥7/月）入门价格极低。",
        "diff": "关键限制在于原始资料未明确公布其当前是否开放 Clash / Shadowrocket 等第三方通用订阅导入，因此机场王不将其自动归入 Clash 兼容榜；购买前若打算在软路由或第三方端使用，务必先向官方确认。",
    },
    "breezenet": {
        "focus": "旧摘要 7 元与详细套餐表 137 元价格冲突溯源及单位成本分析",
        "thesis": "微风网络（BreezeNet）在原始资料中存在一处重要冲突：历史旧摘要写“7元/月、50GB”，而当前详细套餐表记录为清风年付 ¥137（100GB/月，折合约 ¥11.42/月）、乘风月付 ¥27（200GB/月）。机场王已将 7 元记录转入 `price-history.json` 并坚持以详细表为准。",
        "diff": "配备 IEPL 专线与 VLESS 协议记录，且资料包根目录额外收录了 `微风-节点测速实测.png`（2026-08-11 原始图），月付 200GB/¥27（¥0.135/GB）在中流量用户中效率不错。",
    },
    "dalaoyun": {
        "focus": "同规格集群现象（大佬云/闪电鼠/云界线/榴莲云/环球梯）与缺表风险",
        "thesis": "大佬云在原始档案中记载为 2024 年运营、IEPL+VLESS、年付折合约 ¥5.6/月（60GB/月）、季付及以上 7 折。但审计发现大佬云与闪电鼠、云界线、榴莲云、环球梯五家品牌在现有资料中的公开参数高度同构，且均缺少完整套餐表与逐地区测速记录。",
        "diff": "缺少完整套餐表意味着无法直接确认年付一次性实付总价与续费条款，消费者应先以最短周期核实真实节点与结算规则。",
    },
    "xingdaomeng": {
        "focus": "2020 年老牌运营背景、1 倍率不限设备与 1TB 一次性流量梯度",
        "thesis": "星岛梦与光速云同为资料记载 2020 年起步的品牌，记录采用 IEPL 专线、全节点 1 倍率且不限设备。年付贴心小包 ¥96/年（60GB/月）紧贴光速云 ¥99/年，同时提供 100GB/300GB/1TB 三档一次性不限时流量包。",
        "diff": "其 1TB 一次性套餐（¥600）每 GB 单价 ¥0.600，与光速云 147 永久（¥0.595/GB）几乎处于同一单价线，适合明确需要单包 1TB 超长备用额度的场景。",
    },
    "sujie": {
        "focus": "入门参考价、2026-08-11 实测截图存在但完整套餐表缺失的评估",
        "thesis": "速界处于商业第 07 位，资料记载 VLESS/SS 与 IEPL 专线定位，18 元/月参考起价。优势在于拥有 `2026-08-11 15:39:36 CST` 节点测速原始 PNG 可查，短板在于目前尚未补齐完整多档套餐明细表与 AI/流媒体专项测试记录。",
        "diff": "在完整套餐表补全前，速界适合作为备选核实对象，而非预算精密算账时的首选样本。",
    },
    "yinxingren": {
        "focus": "强制专属客户端（明确不支持第三方订阅）与候补优惠码差异",
        "thesis": "隐形人定位 IPLC 专线与专属客户端，**明确不提供 Clash/Shadowrocket 等第三方订阅**。月付白银纪元 ¥24/144GB、年付 ¥109/80GB/月，并有 1.6TB 重度档与一次性小/中/大流量包。",
        "diff": "对无法折腾或不想折腾客户端的纯终端用户较友好，但软路由（OpenClash）及小火箭重度用户无法导入使用；此外需核查 `yxr888` 与 `moon80` 的折扣适用边界。",
    },
    "u1s1": {
        "focus": "2025 年新晋品牌极简五档结构与 2026-08-11 夜间测速表现",
        "thesis": "U1S1 建档于 2025 年，套餐结构极为简洁：4 档月付（¥20/120GB、¥40/300GB、¥100/700GB、¥180/1500GB）加 1 档年付（¥96/60GB/月），优惠码 `akaka`。其 `2026-08-11 22:33:29 CST` 测速 PNG 恰好落于晚高峰时段（仅限单日单测点参考）。",
        "diff": "缺少一次性不限时流量包，更适合按月或按年周期常规消费的群体。",
    },
    "weituyun": {
        "focus": "14.9 元节假日限时档 vs 19.9 元常规月付及 Trojan 协议特征",
        "thesis": "唯兔云在原始记录中采用 Trojan 协议与 IPLC 资料定位，拥有少见的“节假日限时开启（¥14.9/100GB）”和两个档位的年付方案（¥79.9/45GB/月 与 ¥120/75GB/月），常规月付普通版为 ¥19.90/150GB。",
        "diff": "选购时切勿将 ¥14.9 节假日限时档当成全年随时可续的常态定价，同时拥有 2026-08-11 测速 PNG 与 100/200/500GB 一次性包可供比对。",
    },
    "guangnianti": {
        "focus": "2025 年建档、VLESS+IEPL 定位及 2026-08-11 测速图与套餐表待补",
        "thesis": "光年梯在商业推荐第 11 位，记载为 2025 年运营、18元/月 110GB 参考规格、VLESS 协议与 IEPL 专线，且拥有 `2026-08-11 14:38:04 CST` 节点测速 PNG。但当前尚未提取到完整多档套餐价格表。",
        "diff": "需登录实际下单面板核对季付/年付或大流量档的实际支付总额与折扣口径。",
    },
    "kuaili": {
        "focus": "链接前缀纠偏、年付 120 元重置周期缺失与 9Gbps/VLESS 测速界面",
        "thesis": "快狸记录了 5 档月付（¥15/50GB 起至 ¥180/1TB）和 1 档年付（¥120/30GB）。需特别披露两项数据细节：1）原始资料链接曾出现 `https://https://` 重复前缀（本站已规范化保留 `AiqyM8oG`）；2）年付 30GB 档原文未注明每月重置还是全年总量，已标为待核实。",
        "diff": "快狸在 2026-08-11 测速包中是唯二使用 VLESS 协议 + 珠海联通 9Gbps 界面展示的品牌之一（测试时间 19:52:22 CST），月付 ¥35/250GB 的单价（¥0.140/GB）具备竞争力。",
    },
    "ermaoyun": {
        "focus": "20元月付130GB、89元年付小包与99元不限时入门的梯度平衡",
        "thesis": "二猫云（2MaoYun）以猫系命名区分月付 130GB–850GB 梯度，另有 ¥89/年（60GB/月）和 ¥99/次（100GB 一次性），配合 `2026-08-11 10:45:27 CST` 测速截图与 IEPL+VLESS 记录，整体定位均衡。",
        "diff": "99 元一次性包与 89 元年付小包仅相差 10 元，高频用户选 89 元（全年累计额度高得多），纯低频备用才选 99 元一次性。",
    },
    "xiaoming-cloud": {
        "focus": "极低价表象下的“1年总流量”口径防误读深度提醒",
        "thesis": "小明 Cloud 商业序列第 14 位，其月付档（¥5/600GB、¥7.9/1500GB、¥16/3000GB）单价极低；而最易被误读的是年付档：**`365天-600G（¥20）` 与 `365天-2000G（¥40）` 的流量周期均标明为“1年”总量，并非每月 600GB**。",
        "diff": "极低单价（最低月付低至约 ¥0.005/GB）在消费逻辑上意味着极高的单节点负载或线路波动敏感度，建议仅以月付小额试错为主，避免对其赋予不切实际的专线 SLA 预期。",
    },
}

# 1. Generate 33 Brand Profile Pages (/brands/<slug>/index.md)
for b in brands:
    slug = b["slug"]
    name = b["name"]
    compat = compat_by_slug[slug]
    avail = avail_by_slug[slug]
    b_plans = plans_by_slug.get(slug, [])
    aff = aff_by_slug.get(slug, {})
    is_hist = b["operatingStatus"] == "historical"

    missing_md = "\n".join(f"- {m}" for m in b["missingFields"])
    coupon_str = "、".join(f"`{c}`" for c in b["coupons"]) if b["coupons"] else "未提供 / 待核实"
    route_str = " / ".join(b["routes"]) if b["routes"] else "待核实"
    proto_str = " / ".join(b["protocols"]) if b["protocols"] else "待核实"
    hist_banner = (
        "> **历史档案警告（`historical`）**：本品牌在 2026-08-09 原始档案中明确标注为历史记录，其推广入口、价格及当前运营状态均未核实，不参与当前在售推荐榜与客观价格计算。\n\n"
        if is_hist else ""
    )

    brand_profile_md = f"""---
title: {name}（{b['englishName']}）品牌档案：套餐参数、客户端兼容与证据核查｜机场王
description: 机场王结构化品牌档案：{name}的基础运营记录、全部套餐计费口径、第三方客户端兼容性、数据缺失项审计及来源台账。
schemaType: Article
datePublished: "2026-12-07"
dateModified: "{b['verifiedDate']}"
---

# {name}（{b['englishName']}）结构化品牌档案

{hist_banner}本页是 **{name}** 在机场王数据库中的实体参数档案（原始档案编号 `#{str(b['rawNumber']).padStart(2, '0') if False else f'{b["rawNumber"]:02d}'}`），聚焦数据口径核查、客户端兼容性与证据清单；如需阅读消费分析与同价位建议，请跳转至[《{name}深度评测报告》](/reviews/{slug}/)。

<AffiliateCta brandSlug="{slug}" :showCompareLink="true" />

## 一、核心实体参数表

| 字段名称 | 档案记录值 | 数据状态 / 说明 |
|---|---|---|
| 品牌中英文 | {name} / {b['englishName']} | 实体 Slug：`{slug}` |
| 商业展示位置 | {"第 " + str(b['commercialRank']) + " 位" + ("（第一主推）" if b['isPrimaryPromote'] else "") if b['commercialRank'] else "非商业展示序列（补充库）"} | 商业顺序不代表客观排名 |
| 建档运营时间 | {b['foundedNote']} | 来源资料记载，待独立审计 |
| 线路架构资料 | {route_str} | vendor_reported |
| 传输协议资料 | {proto_str} | vendor_reported / 截图核查 |
| 优惠码记录 | {coupon_str} | 以实际结算页为准 |
| 第三方订阅政策 | {compat['note']} | 状态：`{compat['thirdPartySubscriptionPolicy']}` |
| 已提取套餐条数 | {b['planCount']} 条 | {"含历史补充或缺失字段" if b['planCount'] > 0 else "完整套餐表待核实"} |
| 原始测速截图 | {"已归档 2026-08-11 截图" if b['hasSpeedtestScreenshot'] else "未提供"} | {"measured / review-required" if b['hasSpeedtestScreenshot'] else "pending"} |
| 资料最近核查日 | {b['verifiedDate']} | 来源：`{b['source']}` |

## 二、结构化套餐参数与计费口径

<PlanTable brandSlug="{slug}" :includeHistorical="true" />

## 三、客户端兼容性核查矩阵

| 客户端生态 | 核实状态 | 说明 |
|---|---|---|
| Clash / Mihomo 系 (Clash Verge Rev / FlClash / OpenClash) | `{compat['clashVergeRev']}` | {compat['note']} |
| Shadowrocket (iOS 小火箭) | `{compat['shadowrocket']}` | {"不支持第三方订阅" if compat['shadowrocket'] == 'not_supported' else "未明确记录时请先查后台订阅格式"} |
| v2rayN / v2rayNG (Xray 系) | `{compat['v2rayN']}` | 取决于是否开放通用链接及协议匹配 |
| sing-box 系 (Hiddify / Karing) | `{compat['singBoxClients']}` | 支持多格式导入，仍受限于后台是否开放订阅 |

## 四、实验室数据与缺失/待核实字段清单

<PlatinumLabCharts brandSlug="{slug}" mode="brand" />

### 当前档案尚未核实或缺失的项目
{missing_md}

## 五、相关页面导航
- [阅读《{name}独立评测报告》](/reviews/{slug}/)
- [进入全部 33 家品牌档案库](/brands/)
- [打开多品牌同屏对比工具](/compare/)
"""
    write_md(f"brands/{slug}/index.md", brand_profile_md, overwrite=True)

# 2. Generate remaining 32 Brand Reviews (/reviews/<slug>/index.md — skipping guangsuyun!)
for b in brands:
    slug = b["slug"]
    if slug == "guangsuyun":
        continue
    name = b["name"]
    is_hist = b["operatingStatus"] == "historical"
    ang = CUSTOM_ANGLES.get(slug, None)
    b_plans = plans_by_slug.get(slug, [])

    if is_hist:
        focus_title = "2026-08-09 历史存档复盘与失效风险提示"
        thesis = f"{name}在原始参考文档中明确标示为 `historical`（历史记录）。虽然文本保留了过往价格表或早期起价，但历史推广入口、当前可用性与实际在售套餐均未获得近期核验，按照机场王编辑规范，本页仅作为历史数据归档与风险警示参考，不向当前消费者作在售推荐。"
        diff = "保留其历史定价形态（如 2026-08-09 多周期表或缺失流量行）旨在帮助检索过该品牌老文章的用户核对真伪，防止误按过时报价或失效链接下单。"
    elif ang:
        focus_title = ang["focus"]
        thesis = ang["thesis"]
        diff = ang["diff"]
    else:
        if b["planCount"] == 0:
            focus_title = "入门参考定位与缺失完整套餐表核验要点"
            thesis = f"{name}目前属于机场王补充研究档案（非商业序列）。原始文本记录了其核心线路/协议方向与参考入门价，但**缺少完整的月付/季付/年付多档套餐明细表**，且大多缺少独立测速证据支撑，因此尚无法参与全站精准单位成本排名。"
            diff = "与商业序列中有完整 7–9 档明细的品牌相比，选购此类仅见参考起步价的机场时，必须在下单前手动核对官网结算总额、流量重置规则及客户端导入形式。"
        else:
            focus_title = f"完整 {b['planCount']} 档套餐梯度、每 GB 成本与实测证据拆解"
            thesis = f"{name}在补充研究库中保留了较为完整的 {b['planCount']} 档套餐结构，部分条目配有 2026-08-11 原始测速截图或 2026-10-19 非晚高峰文字记录。本文将其真实实付成本、流量周期与待核实短板统一纳入对比框架。"
            diff = f"相较商业主推序列，{name}适合有明确对应周期或协议偏好的读者纳入横向比对工具进行二次核对。"

    hist_notice = (
        "\n> **重要状态提示**：`operatingStatus: historical` —— 本品牌当前处于历史存档状态，已禁止常规推广跳转并移出在售排行榜。\n"
        if is_hist else ""
    )

    special_notes = ""
    if slug == "breezenet":
        special_notes = "\n### 特别纠偏：旧摘要 7 元与详细表 137 元的价格冲突说明\n原始文档同时保存了早期摘要“7元/月、50GB”与详细套餐表“清风年付 ¥137/100GB/月、乘风月付 ¥27/200GB”。本评测以详细套餐表为当前核算基准，旧摘要已移入历史价格库留档，下单前请务必以品牌实时结算页为准。\n"
    elif slug == "xiaoming-cloud":
        special_notes = "\n### 特别提醒：年付 600G/2000G 为“1 年总流量”\n请务必注意：小明 Cloud 价格表中 `365天-600G（¥20）` 与 `365天-2000G（¥40）` 的流量周期明确写为 **1年**，意味着全年总计 600GB 或 2000GB，而不是每月重置 600GB。\n"
    elif slug == "kuaili":
        special_notes = "\n### 特别核实：年付重置周期与链接规范化\n原始新增文本曾存在协议前缀重复（本站已规范化保留推广码 `AiqyM8oG`）；此外，年付 120 元 30GB 档原文未注明每月重置还是全年总额，已标注为待核实。\n"

    faq_items = [
        {
            "q": f"{name}支持 Clash Verge Rev 或 Shadowrocket 吗？",
            "a": compat_by_slug[slug]["note"],
            "url": f"/brands/{slug}/"
        },
        {
            "q": f"{name}的测速数据可以作为绝对排名依据吗？",
            "a": "不能。现有 2026-08-11 测速截图属于单日单环境样本，2026-10-19 文字测速缺乏截图与并发环境（user_supplied），均不作为全网绝对速度排名。",
            "url": "/methodology/"
        }
    ]
    faq_json = json.dumps(faq_items, ensure_ascii=False)

    review_md = f"""---
title: {name}机场评测：{focus_title}｜机场王
description: 机场王对{name}（{b['englishName']}）的独立研究评测：{focus_title}，覆盖真实套餐表、每GB成本、客户端兼容与证据限制。
schemaType: Article
datePublished: "2026-12-07"
dateModified: "{b['verifiedDate']}"
---

# {name}深度评测：{focus_title}
{hist_notice}
> **答案优先结论（Answer-First）**：{thesis}

<AffiliateCta brandSlug="{slug}" :showCompareLink="true" :compact="true" />

## 一、品牌独立研究视角与差异化观察

{diff}

- **运营建档记载**：{b['foundedNote']}
- **线路与协议资料**：线路 `{" / ".join(b['routes']) or '待核实'}` · 协议 `{" / ".join(b['protocols']) or '待核实'}`
- **原始摘要**：{b['summary'] or '当前档案仅记录基础核心字段，详细体验描述待补充。'}
{special_notes}
## 二、套餐价格结构与消费账目

<PlanTable brandSlug="{slug}" :includeHistorical="true" />

## 三、性能证据、AI/流媒体资料与局限性

<PlatinumLabCharts brandSlug="{slug}" mode="brand" />

## 四、适合与不适合的人群判断

- **可考虑纳入对比的人群**：符合上述套餐周期预算，且确认支持自身常用设备客户端（{compat_by_slug[slug]['note']}）的用户。
- **不建议直接盲买的人群**：若你的核心需求高度依赖某个尚未核实的字段（如未注明完整退款政策、缺完整套餐表或不支持你必需的第三方订阅工具），建议先通过[品牌横向对比中心](/compare/)对照[光速云](/reviews/guangsuyun/)等透明档案后再决定。

<FaqSection :items='{faq_json}' />

## 五、相关内部链接与核实台账
- [查看 {name} 结构化品牌档案与缺失项清单](/brands/{slug}/)
- [进入 9 大交互消费决策工具（算单价/同预算筛选）](/tools/)
- [查看评测方法与五级数据状态定义](/methodology/)
"""
    write_md(f"reviews/{slug}/index.md", review_md, overwrite=True)

# 3. Generate 24 Client Encyclopedia Pages (/clients/<slug>/index.md)
for c in clients:
    slug = c["slug"]
    cname = c["name"]
    plat_str = " / ".join(c["platforms"])
    arch_str = " / ".join(c["architectures"])
    proto_str = " / ".join(c["protocols"])
    warn_box = ""
    if c["maintenanceStatus"] != "active_from_source":
        warn_box = f"\n> **维护与安全特别警示**：{c['officialSourceNote']} — {c['caution']}\n"

    c_faq = json.dumps([
        {
            "q": f"{cname} 在哪里下载最安全？",
            "a": f"请仅从官方项目通道（{c['officialSourceType']}）获取安装包。{c['officialSourceNote']}，切勿在非官方搬运站或网盘下载未知修改包。",
            "url": "/academy/software-security-privacy/"
        },
        {
            "q": f"机场订阅一定能直接导入 {cname} 吗？",
            "a": f"不一定。{cname} 主要接受 {c['subFormat']}；若机场仅提供专属自研客户端且不开放第三方订阅，或未提供对应格式，则无法直接导入。",
            "url": "/tools/#compat"
        }
    ], ensure_ascii=False)

    client_md = f"""---
title: {cname}下载与使用百科：内核、支持协议、平台架构与兼容查询｜机场王
description: {cname}独立软件百科：覆盖支持平台（{plat_str}）、硬件架构、{c['kernel']}内核、{proto_str}协议支持及官方来源安全提醒。
schemaType: TechArticle
datePublished: "2026-12-07"
dateModified: "{c['verifiedDate']}"
---

# {cname} 完整百科：配置格式、平台架构与安全来源核查

> **核心定位（Answer-First）**：{c['positioning']}
{warn_box}
## 一、软件实体参数档案

| 属性 | 参数详情 |
|---|---|
| 软件名称与别名 | {cname}（{" / ".join(c['aliases'])}） |
| 官方项目渠道 | {c['officialSourceType']}（{c['officialSourceNote']}） |
| 支持操作系统 | {plat_str} |
| 支持硬件架构 | {arch_str} |
| 底层代理内核 | `{c['kernel']}` |
| 支持传输协议 | {proto_str} |
| 订阅与配置格式 | `{c['subFormat']}` |
| 授权与价格模型 | {c['pricingModel']} |
| 核实状态与日期 | `{c['dataStatus']}` · 核实日期 {c['verifiedDate']} |

## 二、使用要点与硬件/系统避坑注意事项

{c['caution']}

- **机场订阅兼容核对**：导入订阅前，请先确认目标机场支持 {c['subFormat']} 并已开放第三方订阅。例如光速云明确支持 Clash / Shadowrocket 第三方导入，而隐形人明确不提供第三方订阅。
- **在线排查**：使用下方工具筛选兼容机场，或运行故障向导排查超时与分流问题。

<ClientCompatFinder />

<FaqSection :items='{c_faq}' />

## 三、关联通道与延伸知识
- [返回 24 款客户端总库](/clients/)
- [阅读《Mihomo、Xray-core 与 sing-box 内核差异解析》](/academy/client-kernels-explained/)
- [阅读《系统代理与 TUN 虚拟网卡模式怎么选》](/academy/system-proxy-vs-tun/)
"""
    write_md(f"clients/{slug}/index.md", client_md, overwrite=True)

# 4. Generate 6 Platform Client Pages
PLATFORMS = [
    ("windows", "Windows 电脑代理客户端大全：Clash Verge Rev、v2rayN 与 FlClash 选型", "Windows", "Windows 用户主力涵盖 Clash Verge Rev、v2rayN、FlClash、Clash Nyanpasu、Hiddify、Karing 与 Clash Mi。注意 Mihomo Party 需单独关注维护状态，不盲目列为首选；开启 TUN 模式需安装服务模式或管理员权限。"),
    ("macos", "macOS 苹果电脑代理客户端指南：区分 Apple Silicon 与 Intel 芯片", "macOS", "macOS 下载安装包时务必区分 M 系列芯片（Apple Silicon / arm64）与老款 Intel 芯片（x64 / x86_64）。Clash Verge Rev、FlClash、v2rayN、Hiddify、Karing、Surge Mac 与 sing-box (SFM) 均有对应桌面版本。"),
    ("android", "Android 安卓代理客户端大全：v2rayNG、FlClash 与 NekoBox 风险警示", "Android", "安卓阵营推荐使用官方 GitHub 验证的 v2rayNG、FlClash、Clash Meta for Android、Hiddify、Karing 与 sing-box (SFA)。特别警告：NekoBox 官方维护资源有限且严禁下载 Google Play 上已被第三方控制的同名假包。"),
    ("ios", "iPhone / iPadOS 代理客户端大全：Shadowrocket、Stash 与免费替代方案", "iOS", "iOS 生态必须注意商店区域与付费属性：Shadowrocket、Stash、Quantumult X 在美区 App Store 为付费应用，Surge 5 含内购；免费替代方向可关注 Hiddify、Karing、Clash Mi 与 Streisand。切勿登录来历不明的共享 Apple ID。"),
    ("linux", "Linux 桌面与服务器代理客户端：DEB / RPM / AppImage 与 v2rayA", "Linux", "Linux 桌面发行版可按系统架构下载 Clash Verge Rev、FlClash、v2rayN、Hiddify 等 DEB/RPM/AppImage 包；无图形界面的服务器、NAS 或容器环境推荐使用提供 Web 控制界面的 v2rayA 或原生 sing-box 服务。"),
    ("openwrt", "OpenWrt 与软路由代理客户端指南：OpenClash、PassWall2 与 Nikki 门槛", "OpenWrt", "路由器环境部署 OpenClash、PassWall2、Nikki、HomeProxy 或 v2rayA 前，必须确认 OpenWrt 版本、CPU 架构、Flash/RAM 剩余空间与防火墙（fw3/fw4）。其中 Nikki 明确要求 OpenWrt 24.10 及以上版本，旧版固件不兼容。"),
]
for pslug, ptitle, pkey, pintro in PLATFORMS:
    matched = [c for c in clients if any(pkey in pl for pl in c["platforms"])]
    rows_md = "\n".join(
        f"| [{c['name']}](/clients/{c['slug']}/) | `{c['kernel']}` | {c['subFormat']} | {c['officialSourceType']} | {c['caution']} |"
        for c in matched
    )
    write_md(
        f"clients/{pslug}/index.md",
        f"""---
title: {ptitle}｜机场王
description: {pintro}
schemaType: CollectionPage
datePublished: "2026-12-07"
dateModified: "2026-12-07"
---

# {ptitle}

> **平台选型结论（Answer-First）**：{pintro}

## 本平台已收录客户端对照表（共 {len(matched)} 款）

| 客户端 | 核心内核 | 订阅格式 | 官方来源 | 核心注意事项 |
|---|---|---|---|---|
{rows_md}

## 平台相关排障与进阶知识
- [系统代理与 TUN 模式怎么选](/academy/system-proxy-vs-tun/)
- [节点全部超时与订阅失败排查](/academy/troubleshooting-timeout/)
- [返回客户端总库筛选全部 24 款软件](/clients/)
""",
    )

print("Generated 33 brand profiles, 32 brand reviews, 24 client pages, and 6 platform client guides.")
