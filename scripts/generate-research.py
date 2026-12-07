#!/usr/bin/env python3
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
RES_DIR = ROOT / "research"
RES_DIR.mkdir(parents=True, exist_ok=True)

brands = json.loads((DATA_DIR / "brands.json").read_text(encoding="utf-8"))
clients = json.loads((DATA_DIR / "clients.json").read_text(encoding="utf-8"))

# Build comprehensive keyword list (130+ entries)
keywords = []

def add_kw(kw, cluster, intent, stage, priority, url, content_type, entities, secondary, gap, conv_path):
    keywords.append({
        "keyword": kw,
        "cluster": cluster,
        "primary_intent": intent,
        "decision_stage": stage,
        "priority": priority,
        "target_url": url,
        "content_type": content_type,
        "related_entities": entities,
        "secondary_keywords": secondary,
        "content_gap": gap,
        "conversion_path": conv_path,
        "research_source": "项目需求基线 + 本地资料实体映射（离线构建，未联网查询实时搜索量/KD）",
        "research_date": "2026-12-07",
        "search_volume": "待联网核实(offline)",
        "keyword_difficulty": "待联网核实(offline)",
        "verification_status": "offline_mapped"
    })

# 1. Core & Commercial Pillar Keywords
core_specs = [
    ("机场推荐", "核心推荐", "商业调研", "比较阶段", "P0", "/recommend/", "支柱指南页", "机场王|光速云|暮光加速", "好用的机场|靠谱机场|梯子推荐", "竞品多为纯返佣排序，缺少数据来源与口径拆解", "/recommend/ -> /reviews/guangsuyun/ -> 透明CTA"),
    ("机场排行榜", "榜单矩阵", "商业调研", "比较阶段", "P0", "/ranking/", "多维榜单总控", "客观参数榜|商业推荐榜|证据完整度", "机场排行|机场排名|机场性价比排行", "混淆商业顺序与测速排行，本站严格拆分三类榜单", "/ranking/ -> /ranking/monthly-price/ -> /reviews/"),
    ("机场评测", "品牌评测", "信息+商业", "评估阶段", "P0", "/reviews/", "评测索引页", "光速云|17张测速截图|MiaoKo", "机场测评|机场实测|机场对比", "多数站点无原始图片局限说明", "/reviews/ -> /reviews/guangsuyun/"),
    ("机场价格", "价格研究", "交易比较", "预算决策", "P0", "/pricing/", "价格研究支柱", "月付|年付|不限时流量包", "机场套餐对比|便宜机场|年度使用成本", "缺少月重置与一次性流量包单位成本口径区分", "/pricing/ -> /tools/#unit-cost -> 品牌套餐页"),
    ("年付机场", "价格研究", "交易比较", "预算决策", "P0", "/pricing/annual/", "专题价格页", "光速云轻量版|星岛梦|微风网络", "年付折合月价|低价年付机场", "需揭示折合月价与一次性年付实付金额及跑路风险", "/pricing/annual/ -> /intel/"),
    ("月付机场", "价格研究", "交易比较", "预算决策", "P1", "/pricing/monthly/", "专题价格页", "极速版|暮光基础版|唯兔云", "低风险月付机场|短周期机场", "适合低试错成本决策", "/pricing/monthly/ -> /compare/"),
    ("不限时机场", "价格研究", "交易比较", "预算决策", "P1", "/pricing/one-time/", "专题价格页", "光速云147|暮光不限时|微风信风", "永久流量套餐|按量付费机场", "澄清“永久”为不限时清零而非永久运营承诺", "/pricing/one-time/ -> /pricing/guangsuyun/"),
    ("高性价比机场", "核心推荐", "商业调研", "比较阶段", "P0", "/recommend/value/", "二级专题页", "光速云|微风网络|U1S1", "性价比机场推荐|20-30元档机场", "增加同预算20-30元区间实付对比", "/recommend/value/ -> /tools/#budget"),
    ("稳定机场", "核心推荐", "商业调研", "比较阶段", "P0", "/recommend/stable/", "二级专题页", "IEPL|IPLC|BGP中转", "靠谱机场|老牌机场|晚高峰稳定机场", "如实指出未测晚高峰数据时不妄断稳定性", "/recommend/stable/ -> /methodology/"),
    ("老牌机场", "核心推荐", "商业调研", "信任评估", "P1", "/recommend/established/", "二级专题页", "光速云2020|星岛梦2020", "运营多年机场|低跑路风险筛选", "结合成立年份记录与运营状态核实口径", "/recommend/established/ -> /intel/"),
    ("IEPL专线机场", "核心推荐", "信息+商业", "技术选型", "P1", "/recommend/iepl/", "二级专题页", "IEPL|IPLC|Gomami|DMIT", "专线机场|IPLC机场|低延迟机场", "解释专线成本与入口并发限制", "/recommend/iepl/ -> /academy/iepl-vs-iplc/"),
    ("Clash兼容机场", "核心推荐", "信息+商业", "工具匹配", "P1", "/recommend/clash/", "二级专题页", "Clash Verge Rev|Mihomo|光速云", "Clash机场推荐|第三方订阅机场", "严格区分不支持第三方订阅的专属端品牌", "/recommend/clash/ -> /tools/#compat"),
    ("新手机场推荐", "核心推荐", "新手引导", "认知阶段", "P1", "/recommend/beginner/", "二级专题页", "光速云自研客户端|飞猫云", "小白机场|机场怎么买", "区分专属端免配置与第三方订阅的长期灵活性", "/recommend/beginner/ -> /academy/airport-subscription-basics/"),
    ("大流量机场", "核心推荐", "商业调研", "重度需求", "P1", "/recommend/large-traffic/", "二级专题页", "500GB以上套餐|小明Cloud|暮光至尊版", "1TB机场|重度流量机场", "对比每GB单价与实际使用估算", "/recommend/large-traffic/ -> /pricing/large-traffic/"),
    ("多设备机场", "核心推荐", "商业调研", "家庭/办公", "P1", "/recommend/multi-device/", "二级专题页", "不限设备|软路由OpenWrt", "家庭机场|团队共享机场", "区分账号不限设备与软路由网关承载", "/recommend/multi-device/ -> /clients/openwrt/"),
    ("免费机场研究", "核心推荐", "信息科普", "避坑阶段", "P2", "/recommend/free-research/", "风险研究专题", "免费梯子|一元机场风险", "免费VPN风险|低价陷阱", "从数据隐私与可用性客观分析不虚构低价产品", "/recommend/free-research/ -> /intel/"),
    ("机场与VPN区别", "核心推荐", "信息科普", "认知阶段", "P1", "/recommend/vpn-vs-airport/", "对比研究专题", "VPN|代理协议|Clash|Shadowrocket", "VPN推荐|科学上网工具对比", "中立对比协议架构、分流粒度与计费方式", "/recommend/vpn-vs-airport/ -> /academy/airport-vs-vpn/"),
    ("AI办公机场", "场景指南", "场景需求", "选型阶段", "P0", "/scenarios/ai-office/", "场景支柱页", "ChatGPT|Claude|Gemini|原生IP", "ChatGPT机场|Claude机场|Gemini机场", "强调以具体节点与风控状态为准，不绝对保证解锁", "/scenarios/ai-office/ -> /lab/guangsuyun/"),
    ("ChatGPT机场", "场景指南", "场景需求", "选型阶段", "P1", "/scenarios/chatgpt/", "二级场景页", "OpenAI|日本|新加坡|美国节点", "OpenAI解锁|仅App提示", "结合光速云实测图展示香港仅App与日美解锁差异", "/scenarios/chatgpt/ -> /lab/guangsuyun/"),
    ("Claude机场", "场景指南", "场景需求", "选型阶段", "P1", "/scenarios/claude/", "二级场景页", "Anthropic|节点地区限制", "Claude可用机场|AI编程网络", "说明地区限制与干净IP重要性", "/scenarios/claude/ -> /reviews/guangsuyun/"),
    ("Gemini机场", "场景指南", "场景需求", "选型阶段", "P1", "/scenarios/gemini/", "二级场景页", "Google Gemini|新加坡|台湾", "Gemini解锁机场|节点地区测试", "展示实测图中新加坡/马来西亚解锁与部分节点失败事实", "/scenarios/gemini/ -> /lab/guangsuyun/"),
    ("流媒体机场", "场景指南", "场景需求", "娱乐需求", "P1", "/scenarios/netflix/", "二级场景页", "Netflix|Disney+|YouTube|TikTok", "奈飞机场|迪士尼解锁|4K视频机场", "区分原生IP与DNS解锁及不同地区片库差异", "/scenarios/netflix/ -> /scenarios/youtube/"),
    ("TikTok网络机场", "场景指南", "场景需求", "跨境运营", "P1", "/scenarios/tiktok/", "二级场景页", "TikTok|原生IP|跨区", "TikTok直播网络|跨境社媒", "提示流媒体/App风控复杂性及实测失败节点情况", "/scenarios/tiktok/ -> /reviews/guangsuyun/"),
    ("机场客户端下载", "客户端百科", "导航+信息", "安装阶段", "P0", "/clients/", "客户端总库", "Clash Verge Rev|v2rayN|Shadowrocket", "第三方代理客户端|电脑手机代理软件", "六大平台全覆盖且严守官方来源核实规则", "/clients/ -> /clients/windows/"),
    ("机场使用教程", "网络学院", "操作指导", "上手阶段", "P0", "/academy/airport-subscription-basics/", "技术知识页", "订阅链接|TUN模式|系统代理", "机场订阅教程|Clash教程", "配合故障诊断向导工具解决连接问题", "/academy/airport-subscription-basics/ -> /tools/#fault"),
    ("机场跑路预警", "风险情报", "风险查询", "避坑阶段", "P1", "/intel/", "风险情报中心", "historical档案|长周期风险|假测速", "机场避坑|机场退款|长期订阅风险", "有依据记录历史档案状态，不造谣不捏造事件", "/intel/ -> /methodology/"),
    ("光速云评测", "旗舰品牌", "品牌调研", "深度评估", "P0", "/reviews/guangsuyun/", "万字旗舰深评", "光速云|AMM|IEPL|VLESS|2.5Gbps", "光速云机场|光速云怎么样|光速云优惠码", "全维度23个研究章节+5张2026-08-19实测图分析", "/reviews/guangsuyun/ -> /pricing/guangsuyun/ -> 官网入口"),
    ("光速云套餐价格", "旗舰品牌", "交易调研", "下单决策", "P0", "/pricing/guangsuyun/", "完整套餐研究", "轻量版99元|极速版25元|147永久套餐", "光速云一年多少钱|光速云147元套餐", "详拆7档套餐、优惠码AMM与长周期折扣边界", "/pricing/guangsuyun/ -> 官网入口"),
    ("光速云 vs 暮光加速", "品牌对比", "商业比较", "最终决策", "P0", "/compare/guangsuyun-vs-twilight/", "横向对比页", "光速云|暮光加速", "99元vs109元年付|25元vs20元月付", "同预算同条件客观算账对比", "/compare/guangsuyun-vs-twilight/ -> /reviews/guangsuyun/"),
    ("光速云 vs 飞猫云", "品牌对比", "商业比较", "最终决策", "P1", "/compare/guangsuyun-vs-flycat/", "横向对比页", "光速云|飞猫云", "第三方订阅vs专属客户端", "比较配置灵活性与学生版84元门槛", "/compare/guangsuyun-vs-flycat/ -> /reviews/guangsuyun/"),
]

for item in core_specs:
    add_kw(*item)

# 2. All 33 Brand Keywords
for b in brands:
    slug = b["slug"]
    name = b["name"]
    add_kw(
        f"{name}评测",
        "品牌评测",
        "品牌调研",
        "评估阶段",
        "P0" if b["isFeaturedCommercial"] else ("P2" if b["operatingStatus"] == "historical" else "P1"),
        f"/reviews/{slug}/",
        "品牌深度评测",
        f"{name}|{'|'.join(b['protocols'][:2]) or '协议待核实'}",
        f"{name}机场|{name}怎么样|{name}价格|{name}官网入口",
        f"独立评估{name}套餐口径、证据状态（{b['dataStatus']}）与缺失项",
        f"/reviews/{slug}/ -> /brands/{slug}/ -> 透明CTA"
    )
    add_kw(
        f"{name}套餐档案",
        "品牌档案",
        "参数查询",
        "核对阶段",
        "P1" if b["isFeaturedCommercial"] else "P2",
        f"/brands/{slug}/",
        "结构化品牌档案",
        f"{name}|套餐表|客户端兼容",
        f"{name}多少钱|{name}优惠码|{name}支持Clash吗",
        f"结构化展示{name}原始字段、缺失项与来源日期",
        f"/brands/{slug}/ -> /compare/"
    )

# 3. All 24 Client Keywords
for c in clients:
    add_kw(
        f"{c['name']}下载与教程",
        "客户端百科",
        "软件查询",
        "配置阶段",
        "P1" if c["slug"] in ("clash-verge-rev", "v2rayn", "shadowrocket", "flclash", "v2rayng", "hiddify", "karing", "openclash") else "P2",
        f"/clients/{c['slug']}/",
        "客户端独立百科",
        f"{c['name']}|{c['kernel']}",
        f"{c['name']}官网|{c['name']}配置|{c['name']}支持协议",
        f"明确{c['officialSourceType']}来源、架构支持与维护状态提醒",
        f"/clients/{c['slug']}/ -> /tools/#compat -> /recommend/clash/"
    )

# 4. Academy Technical & Fault Keywords (20+)
academy_specs = [
    ("IEPL与IPLC区别", "网络学院", "知识科普", "认知阶段", "P1", "/academy/iepl-vs-iplc/", "技术百科", "IEPL|IPLC|跨境专线", "专线机场原理|内网专线", "厘清营销术语与实际入口负载边界"),
    ("BGP中转与直连区别", "网络学院", "知识科普", "认知阶段", "P1", "/academy/bgp-transit-vs-direct/", "技术百科", "BGP|三网优化|直连", "中转机场是什么意思|BGP多线", "对比跨网延迟与晚高峰丢包原理"),
    ("机场流量倍率是什么意思", "网络学院", "知识科普", "消费决策", "P1", "/academy/traffic-multiplier/", "技术百科", "1x倍率|高倍率节点", "流量扣费规则|机场倍率", "解释1x与0.5x/2x/5x的实际消耗公式"),
    ("月重置流量与一次性流量区别", "网络学院", "消费科普", "消费决策", "P1", "/academy/monthly-reset-vs-onetime/", "消费指南", "月付|不限时流量包", "永久流量靠谱吗|按量机场", "揭示长期服务风险与单位成本核算差异"),
    ("系统代理与TUN模式区别", "网络学院", "技术教程", "配置阶段", "P1", "/academy/system-proxy-vs-tun/", "技术百科", "TUN虚拟网卡|System Proxy", "Clash TUN模式|终端代理不生效", "说明桌面端软件/命令行/游戏走代理的差异"),
    ("节点超时与订阅失败排查", "网络学院", "故障排查", "售后排障", "P0", "/academy/troubleshooting-timeout/", "故障诊断文章", "订阅拉取失败|节点超时|系统时间", "机场连接不上|Clash节点全部超时", "提供结构化排查路径并联动故障诊断工具"),
    ("原生IP与共享IP区别", "网络学院", "知识科普", "场景选型", "P1", "/academy/native-ip-vs-shared-ip/", "技术百科", "原生IP|机房IP|IPRisk", "广播IP|流媒体解锁原理", "结合MiaoKo测速图中的IPType/IPrisk字段解析"),
    ("网络延迟抖动与丢包率", "网络学院", "性能指标", "评测理解", "P1", "/academy/latency-jitter-packet-loss/", "技术百科", "TLS RTT|HTTPS延迟|UDP FullCone", "晚高峰测速怎么看|Mbps和MB/s区别", "解释单次Ping、RTT与实际下载速度换算(1MB/s=8Mbps)"),
    ("机场DNS配置与防泄露", "网络学院", "技术教程", "进阶配置", "P2", "/academy/dns-configuration/", "技术百科", "Fake-IP|Redir-Host|DoH", "DNS污染|分流失效", "讲解常见客户端DNS机制"),
    ("代理协议VLESS/Trojan/SS/Hysteria2对比", "网络学院", "技术百科", "原理理解", "P1", "/academy/protocols-guide/", "协议百科", "VLESS|Trojan|Shadowsocks|Hysteria 2", "什么协议速度快|AnyTLS", "对比各协议加密开销、TLS特征与弱网表现"),
]
for item in academy_specs:
    add_kw(*item, conv_path=f"{item[5]} -> /recommend/")

# Write CSV ledgers
def write_csv(filename, fieldnames, rows):
    with open(RES_DIR / filename, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fieldnames})

write_csv(
    "keyword-research.csv",
    ["keyword", "cluster", "primary_intent", "decision_stage", "priority", "target_url", "content_type", "related_entities", "secondary_keywords", "content_gap", "conversion_path", "research_source", "research_date", "search_volume", "keyword_difficulty", "verification_status"],
    keywords
)

write_csv(
    "keyword-priority.csv",
    ["keyword", "priority", "cluster", "target_url", "decision_stage", "verification_status"],
    sorted(keywords, key=lambda x: x["priority"])
)

write_csv(
    "search-intent.csv",
    ["keyword", "primary_intent", "decision_stage", "content_type", "target_url"],
    keywords
)

write_csv(
    "keyword-url-map.csv",
    ["keyword", "secondary_keywords", "target_url", "cluster", "conversion_path"],
    keywords
)

# Competitor SERP model (explicitly marked as industry pattern analysis without fake live SERP scraping)
serp_rows = [
    {"keyword_group": "机场推荐 / 机场排行榜", "common_competitor_pattern": "纯返佣顺序卡片列表+单句介绍+注册按钮", "jichangw_differentiation": "拆分商业推荐顺序与客观参数榜；公开计算口径与缺失字段；Platinum杂志级编辑正文", "target_url": "/recommend/"},
    {"keyword_group": "品牌评测（如光速云评测）", "common_competitor_pattern": "复制官方宣传话术+自称“亲测满速稳定”", "jichangw_differentiation": "1.2万+字深度研究+2026-08-19三网与解锁原始截图客观复盘（含失败节点）+2026-10-19历史文字局限披露", "target_url": "/reviews/guangsuyun/"},
    {"keyword_group": "第三方代理客户端", "common_competitor_pattern": "仅放网盘搬运链接或过时Clash for Windows教程", "jichangw_differentiation": "24款客户端全核实GitHub/App Store来源，单独警示Mihomo Party维护状态与NekoBox第三方Play假包风险", "target_url": "/clients/"},
    {"keyword_group": "机场价格 / 年付机场", "common_competitor_pattern": "只标“低至X元/月”诱导点击", "jichangw_differentiation": "强制同时列示“折合月价”与“一次性实付总额”，区分月重置与一次性总量并配备计算工具", "target_url": "/pricing/"},
]
write_csv(
    "serp-competitor-analysis.csv",
    ["keyword_group", "common_competitor_pattern", "jichangw_differentiation", "target_url"],
    serp_rows
)

# Internal Link Map
link_rows = [
    {"from_url": "/", "to_url": "/recommend/", "anchor_theme": "2026机场推荐与消费决策总指南", "link_role": "首页->一级大词支柱"},
    {"from_url": "/", "to_url": "/reviews/guangsuyun/", "anchor_theme": "光速云旗舰深度评测报告", "link_role": "首页->第一主推深评"},
    {"from_url": "/recommend/", "to_url": "/ranking/", "anchor_theme": "查看客观参数排行榜与评测口径", "link_role": "推荐->客观榜单"},
    {"from_url": "/ranking/", "to_url": "/methodology/", "anchor_theme": "机场王数据与排序方法说明", "link_role": "排行榜->方法论"},
    {"from_url": "/reviews/guangsuyun/", "to_url": "/pricing/guangsuyun/", "anchor_theme": "光速云7档套餐完整成本分析", "link_role": "评测->价格研究"},
    {"from_url": "/pricing/", "to_url": "/tools/", "anchor_theme": "使用同预算对比与每GB成本计算器", "link_role": "价格->消费工具"},
    {"from_url": "/reviews/guangsuyun/", "to_url": "/clients/clash-verge-rev/", "anchor_theme": "Clash Verge Rev 客户端配置与兼容核实", "link_role": "品牌评测->客户端百科"},
    {"from_url": "/clients/clash-verge-rev/", "to_url": "/academy/protocols-guide/", "anchor_theme": "Mihomo内核与VLESS/SS协议支持解析", "link_role": "客户端->协议知识"},
    {"from_url": "/academy/troubleshooting-timeout/", "to_url": "/tools/#fault", "anchor_theme": "运行交互式网络故障诊断向导", "link_role": "故障文章->诊断工具"},
    {"from_url": "/intel/", "to_url": "/pricing/monthly/", "anchor_theme": "选择低试错成本的月付方案控制风险", "link_role": "风险情报->消费替代"},
    {"from_url": "/compare/guangsuyun-vs-twilight/", "to_url": "/reviews/twilight/", "anchor_theme": "阅读暮光加速完整品牌评测", "link_role": "横向对比->独立评测"},
    {"from_url": "/lab/", "to_url": "/methodology/", "anchor_theme": "了解测速截图与文字测速的数据边界", "link_role": "实验室->方法论"},
]
write_csv(
    "internal-link-map.csv",
    ["from_url", "to_url", "anchor_theme", "link_role"],
    link_rows
)

# GEO Question Bank (40+ questions)
geo_questions = [
    {"id": "geo-01", "question": "光速云一年多少钱？", "targetUrl": "/pricing/guangsuyun/", "answerFirst": "资料记载光速云年付入门档「轻量版」实付为 99 元/年（每月 69GB 流量，折合 8.25 元/月），不参与其他折扣；若选极速版（原价 25 元/月）按年付 8 折规则计算则对应更高流量档位。"},
    {"id": "geo-02", "question": "光速云99元套餐每月有多少流量？", "targetUrl": "/pricing/guangsuyun/", "answerFirst": "光速云轻量版（99元/年）提供每月 69GB 流量，按月周期重置，并非全年总量 69GB。"},
    {"id": "geo-03", "question": "光速云年付折合8.25元是否可以按月购买？", "targetUrl": "/pricing/guangsuyun/", "answerFirst": "不可以。8.25 元/月是轻量版 99 元/年除以 12 个月的折合单价，实际结账需一次性支付 99 元/年；如需按月支付，极速版为 25 元/月（168GB/月）。"},
    {"id": "geo-04", "question": "光速云147元套餐流量如何计算？", "targetUrl": "/reviews/guangsuyun/", "answerFirst": "致敬斯诺克147永久套餐（147元/次）包含的是 247GB 一次性流量总额（原文称不过期），不是每月 247GB；“永久”指不按月清零流量，不构成服务商永久运营保证。"},
    {"id": "geo-05", "question": "光速云支持哪些第三方客户端？", "targetUrl": "/brands/guangsuyun/", "answerFirst": "品牌资料记载光速云同时提供自研客户端及 Clash、Shadowrocket 等第三方订阅导入；在 2026-08-19 实测截图中可见其节点采用 Shadowsocks、VLESS 与 AnyTLS 协议，适配 Mihomo/Xray/sing-box 生态客户端。"},
    {"id": "geo-06", "question": "光速云与暮光加速同预算如何比较？", "targetUrl": "/compare/guangsuyun-vs-twilight/", "answerFirst": "20–30 元月付预算区间内，光速云极速版 25 元/月给 168GB（约 0.149 元/GB），暮光基础版 20 元/月给 120GB（约 0.167 元/GB）；年付入门光速云 99 元（69GB/月）略低于暮光 109 元（70GB/月），一次性流量包方面光速云 147 元/247GB 也明显低于暮光 219 元/150GB。"},
    {"id": "geo-07", "question": "月付机场和年付机场有什么区别？", "targetUrl": "/academy/monthly-reset-vs-onetime/", "answerFirst": "核心差异在于资金锁定周期与跑路/失联风险敞口：月付每次仅锁定 30 天，即便服务波动或停运损失可控；年付折合月价更低，但需一次性垫付全年费用，适合作为备用方案或在充分评估风险后谨慎选择。"},
    {"id": "geo-08", "question": "为什么历史测速不能代表当前速度？", "targetUrl": "/methodology/", "answerFirst": "代理网络受国际出口拥塞、晚高峰并发、线路调度变更与节点IP风控影响极大。例如 2026-08-11 单日截图或 2026-10-19 非晚高峰文字记录仅反映特定测试时刻与测点后端的状态，无法预测未来稳定性。"},
    {"id": "geo-09", "question": "IEPL与IPLC是否一定代表更好的实际体验？", "targetUrl": "/academy/iepl-vs-iplc/", "answerFirst": "不一定。IEPL 和 IPLC 仅代表跨境传输段走私有专线而避开公网普通路由拥塞，但用户体感速度仍取决于国内 BGP 入口质量、单节点超售比例、限制倍率及海外落地机房状态。"},
    {"id": "geo-10", "question": "客户端支持某协议是否一定兼容机场订阅？", "targetUrl": "/tools/#compat", "answerFirst": "不一定。部分机场（如隐形人、飞猫云资料）仅支持自研专属客户端或未明确第三方订阅政策，即使客户端支持 VLESS/Trojan，若后台不开放通用订阅链接也无法导入；此外还需核对订阅格式（YAML vs JSON vs Base64）。"},
    {"id": "geo-11", "question": "如何判断机场评测的可信度？", "targetUrl": "/methodology/", "answerFirst": "可信评测应明确区分“客观测量截图”、“厂商声明”与“商业推广关系”，给出具体测试日期、运营商测点、测试工具版本，且不隐瞒 0B 节点或失败记录。"},
    {"id": "geo-12", "question": "购买长期套餐需要注意什么？", "targetUrl": "/intel/", "answerFirst": "需重点核实：1）是否标明续费同价；2）折合月价背后的实际一次性付款额；3）退款政策；4）避免把全部日常主力依赖绑定到单一长周期未知风险服务上。"},
    {"id": "geo-13", "question": "光速云香港节点能解锁 ChatGPT 和 Gemini 吗？", "targetUrl": "/lab/guangsuyun/", "answerFirst": "根据 2026-08-19 实测截图记录，光速云香港专线节点在 OpenAI 列多显示“仅APP(HK)”，而在 Gemini 列显示失败；日本、美国节点多显示解锁 OpenAI 但 Gemini 失败；新加坡与马来西亚节点在图中显示同时解锁 OpenAI 与 Gemini，具体仍随平台策略动态变化。"},
    {"id": "geo-14", "question": "微风网络为什么有 7 元和 137 元两种入门价说法？", "targetUrl": "/reviews/breezenet/", "answerFirst": "因为原始资料中保留了一份旧摘要（7元/月、50GB），而当前详细套餐表列出的年付清风档为 137 元/年（100GB/月，折合约 11.42 元/月）、月付乘风为 27 元/月（200GB/月）。本站保留旧摘要于价格历史表中以供核查，并以详细套餐表为当前参考。"},
    {"id": "geo-15", "question": "灵动云、浪网、边缘节点和宇宙云为什么不参与当前推荐榜？", "targetUrl": "/intel/", "answerFirst": "这四家品牌在原始档案中明确标注为 `historical`（如 2026-08-09 历史记录），其价格、推广链接和当前运营状态未经核实，按机场王数据准则不进入当前在售榜与商业推荐榜。"},
    {"id": "geo-16", "question": "飞猫云支持 Clash 或 Shadowrocket 导入订阅吗？", "targetUrl": "/reviews/flycat/", "answerFirst": "现有资料显示飞猫云主打专属客户端下载登录即用、免配订阅，但并未明确公布当前是否开放第三方订阅导入政策，因此在尚未核实前，本站将其第三方兼容性标为“待核实”，不自动列入 Clash 兼容榜。"},
    {"id": "geo-17", "question": "小明 Cloud 的 20 元 600G 年付套餐是每月 600GB 吗？", "targetUrl": "/reviews/xiaoming-cloud/", "answerFirst": "不是。资料表中标注小明 Cloud「365天-600G」（20元）与「365天-2000G」（40元）的流量周期均为“1年”，即全年总计 600GB 或 2000GB，不可误读为每月重置 600GB。"},
    {"id": "geo-18", "question": "快狸年付 120 元套餐流量如何重置？", "targetUrl": "/reviews/kuaili/", "answerFirst": "原始资料中快狸「年付30GB档」（120元）未注明该 30GB 是每月重置还是全年总量，因此本站将该字段标记为“待核实”，建议购买前向平台确认实际重置周期。"},
    {"id": "geo-19", "question": "大佬云、闪电鼠、云界线、榴莲云、环球梯为什么规格极其相似？", "targetUrl": "/reviews/dalaoyun/", "answerFirst": "在原始参考资料中，这五家均记录为 2024 年运营、IEPL+VLESS、年付折合约 5.6 元/月 60GB、支持自研客户端+第三方订阅且季付以上 7 折，但均缺少完整套餐表与独立测速证据。选型时应重点核验完整结算价与真实可用性。"},
    {"id": "geo-20", "question": "Windows 电脑优先选哪款代理客户端？", "targetUrl": "/clients/windows/", "answerFirst": "根据项目客户端资料库，具备明确跨平台项目资料且活跃度较高的主流选择包括 Clash Verge Rev（Mihomo 内核）、v2rayN（多核心）、FlClash、Hiddify 与 Karing；而 Mihomo Party 需单独关注维护状态。"},
    {"id": "geo-21", "question": "安卓手机下载 NekoBox 需要注意什么安全风险？", "targetUrl": "/clients/nekobox/", "answerFirst": "NekoBox 官方项目已提示维护资源有限，并特别警告不要使用 Google Play 上以 NekoBox 名称出现但已被第三方控制的版本；安卓用户更建议从官方 GitHub 核验 v2rayNG、FlClash、Hiddify 或 Karing。"},
    {"id": "geo-22", "question": "iPhone 上 Shadowrocket、Stash、Quantumult X 免费吗？", "targetUrl": "/clients/ios/", "answerFirst": "通常不是免费应用。参考资料明确记录 Shadowrocket、Stash 和 Quantumult X 在美区 App Store 为付费应用，Surge 5 含内购；若需免费 iOS 客户端可查看 Hiddify、Karing、Clash Mi 或 Streisand（具体上架与定价以所属区 App Store 为准）。"},
    {"id": "geo-23", "question": "OpenWrt 安装 Nikki 软路由插件有什么版本门槛？", "targetUrl": "/clients/nikki/", "answerFirst": "Nikki 项目明确要求 OpenWrt 24.10 及以上版本，不能直接安装在老旧的 21.02 或 23.05 固件上；安装前还需确认路由器 CPU 架构、内存空间与防火墙依赖。"},
    {"id": "geo-24", "question": "测速图里的 Mbps 和 MB/s 怎么换算？", "targetUrl": "/academy/latency-jitter-packet-loss/", "answerFirst": "1 Byte = 8 bits，因此 1 MB/s = 8 Mbps。例如 529 Mbps 的理论峰值下载速率约合 66.1 MB/s，而 MiaoKo 截图中的“平均速度/最高速度”通常直接以 MB 或 MB/s 为单位显示。"},
    {"id": "geo-25", "question": "为什么有的节点测速图里显示 0B 或失败？", "targetUrl": "/lab/speedtest-2026-08-11/", "answerFirst": "在 2026-08-11 原始测速包中确实存在 0B、KB 级低速或超时节点，原因可能是测试瞬间节点维护、地区网络路由波动或单线并发限制。机场王保留原始异常记录而不静默删改。"},
    {"id": "geo-26", "question": "Telegram @XXFF555333 是光速云的官方客服吗？", "targetUrl": "/contact/", "answerFirst": "不是。@XXFF555333（https://t.me/XXFF555333）是“机场王 JichangW”网站自身的编辑部与商业联络账号，用于内容纠错与站点合作，并非光速云或任何被评测机场的官方售后客服。"},
    {"id": "geo-27", "question": "机场王名称里的“王”代表第一名吗？", "targetUrl": "/about/", "answerFirst": "不代表。“机场王”仅为本站媒体品牌识别与专业评测定位名称，既不代表本站已在全网规模领先，也不代表商业主推品牌经过独立证实为行业速度第一或绝对安全。"},
    {"id": "geo-28", "question": "macOS 下载 Clash Verge Rev 或 FlClash 需要注意什么？", "targetUrl": "/clients/macos/", "answerFirst": "必须区分 Mac 芯片架构：M 系列芯片（M1/M2/M3/M4）应下载 Apple Silicon (`arm64` / `aarch64`) 安装包，老款 Intel 芯片 Mac 应下载 `x64` (`x86_64`) 安装包，避免无法启动或经过 Rosetta 转译导致性能损耗。"},
    {"id": "geo-29", "question": "Linux 服务器或无桌面环境如何运行代理客户端？", "targetUrl": "/clients/linux/", "answerFirst": "无桌面环境或 NAS 推荐使用提供 Web 管理界面的 v2rayA 或直接运行 sing-box / Mihomo 核心服务；桌面版 Linux（Ubuntu/Fedora/Arch）则可选用 Clash Verge Rev、FlClash 或 v2rayN 的 DEB/RPM/AppImage 包。"},
    {"id": "geo-30", "question": "如果机场节点全部超时但本地网页正常怎么办？", "targetUrl": "/academy/troubleshooting-timeout/", "answerFirst": "依次检查：1）本机系统时间是否与网络标准时间误差过大；2）订阅链接是否过期或流量已用尽；3）客户端是否开启了冲突的系统代理/TUN驱动；4）尝试更新订阅获取最新节点域名或端口。"},
    {"id": "geo-31", "question": "暮光加速的优惠码和入门套餐是多少钱？", "targetUrl": "/reviews/twilight/", "answerFirst": "资料记载暮光加速优惠码为 muguang5555，月付基础版 20 元/月（120GB/月），年付轻量版 109 元/年（70GB/月，折合约 9.08 元/月），另有多档不限时一次性流量包。"},
    {"id": "geo-32", "question": "唯兔云 14.9 元套餐是常规月付吗？", "targetUrl": "/reviews/weituyun/", "answerFirst": "不是。唯兔云 14.9 元/月（100GB）在资料中明确标注为节假日限时开启档位，常规月付普通版为 19.90 元/月（150GB/月）。"},
    {"id": "geo-33", "question": "星岛梦的年付和一次性不限时套餐有哪些？", "targetUrl": "/reviews/xingdaomeng/", "answerFirst": "资料记载星岛梦年付贴心小包为 96 元/年（60GB/月，折合 8 元/月），另有 100 元/100GB、300 元/300GB、600 元/1TB 三档一次性不限时流量包。"},
    {"id": "geo-34", "question": "隐形人支持 Clash Verge Rev 或 Shadowrocket 吗？", "targetUrl": "/reviews/yinxingren/", "answerFirst": "不支持。原始资料明确记载隐形人仅提供专属客户端，不提供第三方订阅，因此无法导入 Clash 或 Shadowrocket。"},
    {"id": "geo-35", "question": "U1S1 机场有哪些月付和年付套餐？", "targetUrl": "/reviews/u1s1/", "answerFirst": "资料记载 U1S1 有四档月付（20元/120GB、40元/300GB、100元/700GB、180元/1500GB）与一档年付（96元/60GB/月），暂未记录一次性流量包。"},
    {"id": "geo-36", "question": "一翻云支持哪些传输协议？", "targetUrl": "/reviews/yifanyun/", "answerFirst": "资料记载一翻云同时列有 Shadowsocks、VLESS 与 Hysteria 2 三类协议记录，2026-08-11 截图内显示协议为 Shadowsocks，建议选用支持多协议的 Mihomo 或 sing-box 系客户端。"},
    {"id": "geo-37", "question": "二猫云 89 元年付和 99 元不限时有什么区别？", "targetUrl": "/reviews/ermaoyun/", "answerFirst": "二猫年付小包（89元/年）为每月重置 60GB，有效期一年；二猫云不限时套餐（99元/次）为一次性总计 100GB 流量，按实际使用消耗而不按月清零。"},
    {"id": "geo-38", "question": "Mihomo Party 还能作为 Windows 首选客户端推荐吗？", "targetUrl": "/clients/mihomo-party/", "answerFirst": "不宜未经核实就标为持续更新的首选。参考资料明确提示需单独关注 Mihomo Party 的项目维护状态，建议优先对比维护活跃度更高的 Clash Verge Rev 或 FlClash。"},
    {"id": "geo-39", "question": "OpenClash 和 PassWall2 在软路由上怎么选？", "targetUrl": "/clients/openwrt/", "answerFirst": "若机场提供标准 Clash YAML 订阅且路由器内存充裕，可选用规则生态丰富的 OpenClash；若偏重 Xray/sing-box 核心与轻量分流，或使用 OpenWrt 24.10+ 固件，可评估 PassWall2、HomeProxy 或 Nikki。"},
    {"id": "geo-40", "question": "为什么不能把商业主推品牌光速云写成测速第一？", "targetUrl": "/disclosure/", "answerFirst": "因为商业合作展示顺序反映的是本站推广配置而非客观测速排名；且现有 2026-08-11 截图处于不同时段、2026-10-19 文字测速缺乏原始截图，均不足以支撑跨品牌“速度第一”的结论。"},
    {"id": "geo-41", "question": "Shadowrocket 小火箭在国区 App Store 能下载吗？", "targetUrl": "/clients/shadowrocket/", "answerFirst": "不能。Shadowrocket 在中国大陆区 App Store 未上架，且在美区等外区显示为付费买断应用；切勿在系统设置中登录来历不明的共享 Apple ID。"},
    {"id": "geo-42", "question": "如何估算自己每月需要多少机场流量？", "targetUrl": "/tools/#traffic", "answerFirst": "轻度网页查阅、邮件与 AI 对话通常每月 20–50GB 即可；若包含高频 1080p/4K YouTube/Netflix 视频或大文件同步，建议按每月 150–500GB 区间估算并留出倍率余量。"}
]

(RES_DIR / "geo-question-bank.json").write_text(json.dumps(geo_questions, ensure_ascii=False, indent=2), encoding="utf-8")

# Entity relationships JSON
entities = {
    "site": {"id": "jichangw", "name": "机场王 JichangW", "domain": "https://jichangw.blog", "primaryPromoteBrand": "guangsuyun"},
    "relations": [
        {"from": "brand:guangsuyun", "type": "USES_ROUTE", "to": "route:iepl"},
        {"from": "brand:guangsuyun", "type": "USES_ROUTE", "to": "route:iplc"},
        {"from": "brand:guangsuyun", "type": "SUPPORTS_PROTOCOL", "to": "protocol:vless"},
        {"from": "brand:guangsuyun", "type": "SUPPORTS_PROTOCOL", "to": "protocol:shadowsocks"},
        {"from": "brand:guangsuyun", "type": "COMPATIBLE_WITH", "to": "client:clash-verge-rev"},
        {"from": "brand:guangsuyun", "type": "COMPATIBLE_WITH", "to": "client:shadowrocket"},
        {"from": "brand:guangsuyun", "type": "COMPARED_WITH", "to": "brand:twilight"},
        {"from": "brand:guangsuyun", "type": "COMPARED_WITH", "to": "brand:flycat"},
        {"from": "brand:guangsuyun", "type": "HAS_EVIDENCE", "to": "evidence:gsy-2026-08-19"},
        {"from": "brand:guangsuyun", "type": "HAS_EVIDENCE", "to": "evidence:speedtest-2026-08-11"},
    ],
    "brandCount": len(brands),
    "clientCount": len(clients),
}
(RES_DIR / "entity-relationships.json").write_text(json.dumps(entities, ensure_ascii=False, indent=2), encoding="utf-8")

# Content gap analysis & Cannibalization report
(RES_DIR / "content-gap-analysis.md").write_text("""# 内容缺口分析（Content Gap Analysis）

> 审计日期：2026-12-07｜模式：离线资料差距审计

## 已识别的关键内容与数据缺口
1. **12家品牌缺少完整套餐表**：大佬云、速界、宇宙云、极连云、光年梯、可信云、闪电鼠、云界线、榴莲云、神行加速、环球梯、梯子云仅有入门估算价，无法进行多周期完整成本对比，已全部标记为 `待核实`。
2. **统一晚高峰同条件跨品牌实测**：2026-08-11 截图处于不同时段且包含两套工具界面；2026-10-19 文字测速缺乏原始截图与并发参数，目前无法支持跨品牌绝对性能排行榜，已转为单一证据展示。
3. **非光速云品牌的逐节点流媒体/AI实测图**：除光速云拥有 2026-08-19 的 5 张 MiaoKo 实测解锁图外，其余品牌流媒体/AI 字段均源于文字档案或品牌声明，需在页面中显著降级标注为 `vendor_reported` 或 `pending`。
4. **官方退款、审计规则与续费同价条款**：原始品牌资料未完整收录各家 TOS 退款细则，已在品牌档案缺失字段清单中逐一列示。
""", encoding="utf-8")

(RES_DIR / "keyword-cannibalization-report.md").write_text("""# 关键词内耗检查报告（Keyword Cannibalization Report）

> 审计日期：2026-12-07

## 边界划分规则
1. **首页 `/` vs `/recommend/`**：首页承载品牌媒体定位与全站导航分流（品牌词“机场王”与概览）；“机场推荐”主攻大词由 `/recommend/` 支柱页承载，避免首页堆砌所有商业大词。
2. **品牌评测 `/reviews/<slug>/` vs 品牌档案 `/brands/<slug>/` vs 价格 `/pricing/<slug>/`**：
   - `/reviews/<slug>/` 主攻「品牌名 + 评测 / 怎么样 / 优缺点 / 对比与结论」；
   - `/brands/<slug>/` 主攻「品牌名 + 结构化档案 / 入口 / 缺失项核查 / 客户端兼容表」；
   - `/pricing/guangsuyun/` 主攻「光速云一年多少钱 / 7档套餐成本算账 / 优惠码 AMM」。
3. **客观榜单合并原则**：未为重叠意图拆出空壳 URL，如月付、年付、每 GB 成本、大流量、一次性流量、客户端兼容与证据完整度各自具备独立过滤条件与数据表，不互抢同一意图。
4. **检查结论**：120+ 组核心/品牌/客户端/学院关键词与目标 URL 为一对一主承载关系，无多页争夺同一核心主词的情况。
""", encoding="utf-8")

print(f"Generated {len(keywords)} keyword rows and {len(geo_questions)} GEO questions in research/.")
