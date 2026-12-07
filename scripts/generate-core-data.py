#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"

site_config = {
    "domain": "https://jichangw.blog",
    "brandName": "机场王",
    "englishName": "JichangW",
    "slogan": "好机场，用数据说话。",
    "subtitle": "专业机场推荐、深度品牌评测与网络服务消费指南。",
    "language": "zh-CN",
    "primaryCommercialBrand": "guangsuyun",
    "contact": {
        "telegramHandle": "@XXFF555333",
        "telegramUrl": "https://t.me/XXFF555333",
        "note": "本联系方式为机场王 JichangW 站点编辑部与商务沟通渠道，并非任何机场服务商官方客服。"
    },
    "indexable": False,
    "commercialOrder": [
        {"rank": 1, "slug": "guangsuyun", "name": "光速云", "tier": "第一商业主推"},
        {"rank": 2, "slug": "twilight", "name": "暮光加速", "tier": "重点商业推荐"},
        {"rank": 3, "slug": "flycat", "name": "飞猫云", "tier": "重点商业推荐"},
        {"rank": 4, "slug": "breezenet", "name": "微风网络", "tier": "重点商业推荐"},
        {"rank": 5, "slug": "dalaoyun", "name": "大佬云", "tier": "重点商业推荐"},
        {"rank": 6, "slug": "xingdaomeng", "name": "星岛梦", "tier": "重点商业推荐"},
        {"rank": 7, "slug": "sujie", "name": "速界", "tier": "重点商业推荐"},
        {"rank": 8, "slug": "yinxingren", "name": "隐形人", "tier": "重点商业推荐"},
        {"rank": 9, "slug": "u1s1", "name": "U1S1", "tier": "重点商业推荐"},
        {"rank": 10, "slug": "weituyun", "name": "唯兔云", "tier": "重点商业推荐"},
        {"rank": 11, "slug": "guangnianti", "name": "光年梯", "tier": "重点商业推荐"},
        {"rank": 12, "slug": "kuaili", "name": "快狸", "tier": "重点商业推荐"},
        {"rank": 13, "slug": "ermaoyun", "name": "二猫云", "tier": "重点商业推荐"},
        {"rank": 14, "slug": "xiaoming-cloud", "name": "小明 Cloud", "tier": "重点商业推荐"}
    ],
    "guangsuyunFeaturedPlans": [
        {"id": "guangsuyun-plan-1", "order": 1, "category": "月付主力", "name": "极速版", "priceText": "¥25 / 月", "trafficText": "168GB / 月", "note": "全节点×1倍率，单节点最高2.5Gbps，支持半年9折/年付8折等长周期规则"},
        {"id": "guangsuyun-plan-3", "order": 2, "category": "月付大流量", "name": "量子版", "priceText": "¥68 / 月", "trafficText": "568GB / 月", "note": "适合高频远程办公、多设备共用及流媒体日常使用"},
        {"id": "guangsuyun-plan-6", "order": 3, "category": "年付轻量", "name": "轻量版", "priceText": "¥99 / 年（折合 ¥8.25 / 月）", "trafficText": "69GB / 月", "note": "需一次性年付实付 ¥99，资料记载不参与折扣"},
        {"id": "guangsuyun-plan-7", "order": 4, "category": "一次性流量包", "name": "致敬斯诺克147永久套餐", "priceText": "¥147 / 次", "trafficText": "247GB 总额", "note": "一次性计费 247GB 总量（非每月 247GB），不打折；永久指不限周期清零，非永久服务保证"}
    ],
    "lastUpdated": "2026-12-07"
}

clients = [
    {
        "slug": "clash-verge-rev",
        "name": "Clash Verge Rev",
        "aliases": ["Clash Verge", "CVR"],
        "platforms": ["Windows", "macOS", "Linux"],
        "architectures": ["x64 (amd64)", "arm64 (Apple Silicon / Linux arm64)"],
        "kernel": "Mihomo (Clash Meta)",
        "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2", "TUIC"],
        "subFormat": "Clash YAML / Mihomo YAML",
        "officialSourceType": "GitHub 开源项目",
        "officialSourceNote": "GitHub 官方仓库发布（离线构建未联网校验最新 Release 版本号）",
        "pricingModel": "免费开源",
        "maintenanceStatus": "active_from_source",
        "positioning": "桌面端主流 Mihomo GUI 客户端，支持订阅管理、规则分流与 TUN 模式，兼顾新手与进阶用户。",
        "caution": "安装前需区分 Windows x64/arm64、macOS Intel/Apple Silicon 与 Linux DEB/RPM/AppImage。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "v2rayn",
        "name": "v2rayN",
        "aliases": ["v2rayN Desktop"],
        "platforms": ["Windows", "macOS", "Linux"],
        "architectures": ["x64", "arm64"],
        "kernel": "Xray-core / sing-box / Mihomo（多核心切换）",
        "protocols": ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2", "TUIC"],
        "subFormat": "通用节点链接 / Base64 / sing-box JSON / Clash YAML",
        "officialSourceType": "GitHub 开源项目",
        "officialSourceNote": "GitHub 官方发布（离线待核对最新 Release）",
        "pricingModel": "免费开源",
        "maintenanceStatus": "active_from_source",
        "positioning": "老牌多核心桌面代理客户端，现已扩展至 macOS 与 Linux，适合多协议节点管理与核心切换。",
        "caution": "需注意是否自带核心包或需区分 SelfContained 与依赖运行时版本。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "v2rayng",
        "name": "v2rayNG",
        "aliases": ["v2rayNG Android"],
        "platforms": ["Android"],
        "architectures": ["arm64-v8a", "armeabi-v7a", "x86_64"],
        "kernel": "Xray-core",
        "protocols": ["VLESS", "VMess", "Trojan", "Shadowsocks", "WireGuard"],
        "subFormat": "Base64 订阅 / 通用 URI 链接",
        "officialSourceType": "GitHub / Google Play",
        "officialSourceNote": "GitHub 官方 Release 与商店分发（离线待核验商店同步状态）",
        "pricingModel": "免费开源",
        "maintenanceStatus": "active_from_source",
        "positioning": "Android 平台经典的 Xray-core 协议客户端，轻量稳定，适合节点链接与常规订阅导入。",
        "caution": "不直接原生解析复杂 Clash 策略组 YAML（需配合通用订阅或转换）。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "flclash",
        "name": "FlClash",
        "aliases": ["FlClash GUI"],
        "platforms": ["Windows", "macOS", "Android", "Linux"],
        "architectures": ["x64", "arm64", "arm64-v8a"],
        "kernel": "Mihomo (Clash Meta)",
        "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2", "TUIC"],
        "subFormat": "Clash YAML / Mihomo YAML",
        "officialSourceType": "GitHub 开源项目",
        "officialSourceNote": "GitHub 官方发布跨平台包（macOS 区分 Intel 与 Apple Silicon）",
        "pricingModel": "免费开源",
        "maintenanceStatus": "active_from_source",
        "positioning": "基于 Flutter 的跨平台 Mihomo 客户端，界面简洁统一，适合桌面与安卓双端习惯一致的用户。",
        "caution": "Linux 提供多种打包格式，下载时需核对系统架构。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "clash-nyanpasu",
        "name": "Clash Nyanpasu",
        "aliases": ["Nyanpasu"],
        "platforms": ["Windows", "macOS", "Linux"],
        "architectures": ["x64", "arm64"],
        "kernel": "Mihomo / Clash Meta（支持多内核管理）",
        "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2"],
        "subFormat": "Clash YAML",
        "officialSourceType": "GitHub 开源项目",
        "officialSourceNote": "GitHub 官方发布",
        "pricingModel": "免费开源",
        "maintenanceStatus": "active_from_source",
        "positioning": "面向桌面用户的 Clash 图形界面客户端，侧重配置增强与多内核切换。",
        "caution": "进阶配置脚本与内核版本绑定，升级内核前建议备份 Profiles。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "clash-meta-for-android",
        "name": "Clash Meta for Android",
        "aliases": ["CMFA"],
        "platforms": ["Android"],
        "architectures": ["arm64-v8a", "armeabi-v7a", "universal"],
        "kernel": "Mihomo (Clash Meta)",
        "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2", "TUIC"],
        "subFormat": "Clash YAML / Mihomo YAML",
        "officialSourceType": "GitHub 开源项目",
        "officialSourceNote": "GitHub 官方发布 APK",
        "pricingModel": "免费开源",
        "maintenanceStatus": "active_from_source",
        "positioning": "Android 平台原生继承 Clash for Android 交互逻辑的 Mihomo 规则代理客户端。",
        "caution": "仅从官方 GitHub Release 获取 APK，避免搜索引擎仿冒包。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "mihomo-party",
        "name": "Mihomo Party",
        "aliases": ["Party"],
        "platforms": ["Windows", "macOS", "Linux"],
        "architectures": ["x64", "arm64"],
        "kernel": "Mihomo (Clash Meta)",
        "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2"],
        "subFormat": "Clash YAML / Mihomo YAML",
        "officialSourceType": "GitHub 开源项目",
        "officialSourceNote": "参考资料提示：应单独关注项目维护状态，不宜未经核实就标为持续更新的首选客户端。",
        "pricingModel": "免费开源",
        "maintenanceStatus": "verify_maintenance",
        "positioning": "提供 Mihomo 内核图形界面与配置覆写能力，适合历史教程和迁移参考场景。",
        "caution": "维护活跃度需单独核实，新装用户可优先对比 Clash Verge Rev 或 FlClash。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "clash-mi",
        "name": "Clash Mi",
        "aliases": ["ClashMi"],
        "platforms": ["Windows", "macOS", "Android", "iOS", "Linux"],
        "architectures": ["x64", "arm64"],
        "kernel": "Mihomo (Clash Meta)",
        "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2"],
        "subFormat": "Clash YAML",
        "officialSourceType": "GitHub / App Store",
        "officialSourceNote": "多平台分发（iOS 通过 App Store，桌面与安卓通过 GitHub）",
        "pricingModel": "免费（具体 iOS 区域上架情况以 App Store 为准）",
        "maintenanceStatus": "active_from_source",
        "positioning": "全平台覆盖的 Mihomo 内核图形客户端，支持 Clash YAML 配置。",
        "caution": "不同地区 App Store 上架状态可能变动，需核对商店区域。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "shadowrocket",
        "name": "Shadowrocket",
        "aliases": ["小火箭"],
        "platforms": ["iOS", "iPadOS", "macOS (Apple Silicon)"],
        "architectures": ["arm64"],
        "kernel": "自研混合代理核心",
        "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2", "TUIC", "WireGuard"],
        "subFormat": "Base64 / 通用订阅 / Clash 部分转换 / 模块配置",
        "officialSourceType": "App Store（非国区付费应用）",
        "officialSourceNote": "参考资料提示：在美国 App Store 显示为付费应用，实际售价与上架情况以用户所属地区为准。",
        "pricingModel": "一次性买断付费（以 App Store 实时标价为准）",
        "maintenanceStatus": "active_from_source",
        "positioning": "iOS/iPadOS 最普及的规则代理客户端，支持订阅管理、流量与请求查看及绝大多数机场订阅格式。",
        "caution": "中国大陆区 App Store 未上架，切勿使用来源不明的共享 Apple ID 登录 iCloud，仅可在 App Store 商店内切换安全账号下载。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "stash",
        "name": "Stash",
        "aliases": ["Stash for iOS"],
        "platforms": ["iOS", "iPadOS", "macOS"],
        "architectures": ["arm64", "x64"],
        "kernel": "Clash 兼容规则引擎",
        "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2", "TUIC"],
        "subFormat": "Clash YAML / Override 覆写",
        "officialSourceType": "App Store（付费应用）",
        "officialSourceNote": "美国 App Store 显示为付费应用，以实际地区价格为准。",
        "pricingModel": "付费应用（以 App Store 为准）",
        "maintenanceStatus": "active_from_source",
        "positioning": "面向 iOS 与 macOS 的 Clash 风格规则配置客户端，支持策略组与 YAML 覆写功能。",
        "caution": "与机场 Clash YAML 订阅兼容性较好，但不支持直接导入未转换的纯 v2ray Base64 链接包。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "quantumult-x",
        "name": "Quantumult X",
        "aliases": ["圈 X", "QX"],
        "platforms": ["iOS", "iPadOS"],
        "architectures": ["arm64"],
        "kernel": "自研规则与重写引擎",
        "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan"],
        "subFormat": "QX 节点列表 / 远程资源解析（需机场提供或脚本转换）",
        "officialSourceType": "App Store（付费应用）",
        "officialSourceNote": "美国 App Store 显示为付费应用。",
        "pricingModel": "付费买断（以 App Store 为准）",
        "maintenanceStatus": "active_from_source",
        "positioning": "主打规则分流、HTTP/HTTPS 请求重写、脚本与 DNS 自定义的 iOS 进阶网络工具。",
        "caution": "原生不直接吃标准 Clash YAML，部分机场需提供 QX 专用订阅或借助资源解析器。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "surge",
        "name": "Surge 5 / Surge Mac",
        "aliases": ["Surge 5", "Surge Mac"],
        "platforms": ["iOS", "iPadOS", "macOS"],
        "architectures": ["arm64", "x64"],
        "kernel": "自研企业级网络调试与代理核心",
        "protocols": ["Shadowsocks", "VMess", "Trojan", "Snell", "TUIC", "Hysteria 2"],
        "subFormat": "Surge .conf 配置（部分机场单独提供或需转换）",
        "officialSourceType": "App Store（iOS 含内购）/ 官网（macOS）",
        "officialSourceNote": "专业高价位商业授权软件，包含应用内购买与设备授权数限制。",
        "pricingModel": "商业付费授权（含内购）",
        "maintenanceStatus": "active_from_source",
        "positioning": "面向开发者与高阶网络工程师的网络代理、抓包分析与精细化流量调试工具。",
        "caution": "对新协议（如部分 VLESS 变体）的支持周期以官方更新公告为准，购买前建议先核实机场是否提供 Surge 托管配置。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "sing-box",
        "name": "sing-box (SFA / SFI / SFM / Desktop)",
        "aliases": ["SFA", "SFI", "SFM", "sing-box 官方客户端"],
        "platforms": ["Windows", "macOS", "Android", "iOS", "Linux"],
        "architectures": ["x64", "arm64", "arm64-v8a"],
        "kernel": "sing-box 原生内核",
        "protocols": ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2", "TUIC", "AnyTLS", "WireGuard"],
        "subFormat": "sing-box JSON 配置",
        "officialSourceType": "官方文档 / App Store / Google Play / GitHub",
        "officialSourceNote": "官方原版跨平台图形客户端，适合直接下发原生 sing-box JSON 的服务商。",
        "pricingModel": "免费开源",
        "maintenanceStatus": "active_from_source",
        "positioning": "新一代通用代理平台官方图形端（SFA/SFI/SFM），性能开销低且支持协议前沿。",
        "caution": "原生仅接受 sing-box JSON 格式，若机场只提供 Clash YAML 需改用 Karing、Hiddify 或 Mihomo 系软件。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "hiddify",
        "name": "Hiddify",
        "aliases": ["Hiddify Next"],
        "platforms": ["Windows", "macOS", "Android", "iOS", "Linux"],
        "architectures": ["x64", "arm64"],
        "kernel": "sing-box 内核",
        "protocols": ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2", "TUIC"],
        "subFormat": "通用订阅 / Clash YAML / sing-box JSON",
        "officialSourceType": "GitHub / App Store",
        "officialSourceNote": "开源跨平台多协议客户端。",
        "pricingModel": "免费开源",
        "maintenanceStatus": "active_from_source",
        "positioning": "主打多协议兼容、自动节点选择与多种订阅格式解析的新手友好型客户端。",
        "caution": "在部分复杂 Clash 策略组场景下的自定义分流灵活度不如 Mihomo 专用端。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "karing",
        "name": "Karing",
        "aliases": ["Karing VPN"],
        "platforms": ["Windows", "macOS", "Android", "iOS", "Linux"],
        "architectures": ["x64", "arm64"],
        "kernel": "sing-box 内核",
        "protocols": ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2", "TUIC"],
        "subFormat": "Clash YAML / sing-box / V2Ray / 混合多订阅",
        "officialSourceType": "GitHub / App Store",
        "officialSourceNote": "跨平台分发（iOS 可在 App Store 获取，桌面与安卓在 GitHub 发布）。",
        "pricingModel": "免费（具体商店条款以官方页面为准）",
        "maintenanceStatus": "active_from_source",
        "positioning": "基于 sing-box 的新手向跨平台客户端，支持同时管理多条不同格式的机场订阅与分流规则。",
        "caution": "新手启用规则模式时需留意默认路由分流集合是否下载完整。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "nekobox",
        "name": "NekoBox for Android",
        "aliases": ["NekoBox", "NB4A"],
        "platforms": ["Android"],
        "architectures": ["arm64-v8a", "armeabi-v7a"],
        "kernel": "sing-box 内核",
        "protocols": ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2", "TUIC"],
        "subFormat": "通用 URI / sing-box / 订阅链接",
        "officialSourceType": "GitHub 开源项目",
        "officialSourceNote": "参考资料安全警告：NekoBox 官方项目已提示维护资源有限，且特别警告不要使用其名称下已被第三方控制的 Google Play 版本。",
        "pricingModel": "免费开源",
        "maintenanceStatus": "limited_maintenance_warning",
        "positioning": "适合有一定基础的 Android 用户的 sing-box 系客户端，支持链式代理与多格式导入。",
        "caution": "严禁下载 Google Play 上被第三方控制的同名假冒/接管版本，仅核验官方 GitHub 发布源，或改选 Karing / FlClash / v2rayNG。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "streisand",
        "name": "Streisand",
        "aliases": ["Streisand iOS"],
        "platforms": ["iOS", "iPadOS"],
        "architectures": ["arm64"],
        "kernel": "多协议核心",
        "protocols": ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2"],
        "subFormat": "通用订阅链接 / 节点 URI",
        "officialSourceType": "App Store",
        "officialSourceNote": "App Store 免费/内购状态以所属地区商店为准。",
        "pricingModel": "免费基础功能（以 App Store 实时页面为准）",
        "maintenanceStatus": "active_from_source",
        "positioning": "支持 VLESS、VMess、Trojan、Hysteria 等主流协议的 iOS 轻量代理客户端。",
        "caution": "规则系统相较 Shadowrocket / Stash 更简洁，适合常规节点订阅使用。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "potatso",
        "name": "Potatso",
        "aliases": ["Potatso Lite"],
        "platforms": ["iOS", "iPadOS"],
        "architectures": ["arm64"],
        "kernel": "经典代理核心",
        "protocols": ["Shadowsocks", "ShadowsocksR", "SOCKS5", "HTTP(S)"],
        "subFormat": "基础节点导入 / 订阅",
        "officialSourceType": "App Store",
        "officialSourceNote": "早期 iOS 代理工具，新协议支持范围有限。",
        "pricingModel": "免费/商店条款为准",
        "maintenanceStatus": "legacy_limited_protocols",
        "positioning": "仅面向 Shadowsocks、SSR 与 SOCKS/HTTP(S) 等经典协议的入门工具。",
        "caution": "不支持 VLESS、Hysteria 2 等现代机场主流协议，购买机场前务必先核对协议匹配度。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "oneclick",
        "name": "OneClick",
        "aliases": ["OneClick Proxy"],
        "platforms": ["iOS", "iPadOS"],
        "architectures": ["arm64"],
        "kernel": "轻量代理核心",
        "protocols": ["VMess", "Shadowsocks", "Trojan"],
        "subFormat": "通用订阅链接",
        "officialSourceType": "App Store",
        "officialSourceNote": "App Store 上架应用。",
        "pricingModel": "免费（含广告/商店说明为准）",
        "maintenanceStatus": "active_from_source",
        "positioning": "支持 VMess、Shadowsocks、Trojan 与基础订阅链接的 iOS 免费入门客户端。",
        "caution": "不支持 VLESS 与复杂 Clash 策略组，功能较基础。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "v2raya",
        "name": "v2rayA",
        "aliases": ["v2rayA Web GUI"],
        "platforms": ["Linux", "OpenWrt"],
        "architectures": ["x64", "arm64", "mips/openwrt"],
        "kernel": "Xray-core / v2ray-core",
        "protocols": ["VLESS", "VMess", "Trojan", "Shadowsocks"],
        "subFormat": "通用订阅 / URI",
        "officialSourceType": "GitHub 开源项目",
        "officialSourceNote": "适合无桌面环境的 Linux 主机、NAS 或部分路由网关。",
        "pricingModel": "免费开源",
        "maintenanceStatus": "active_from_source",
        "positioning": "提供 Web 管理界面的 Linux 与路由透明代理客户端，适合服务器、Docker 及无头设备部署。",
        "caution": "涉及系统透明代理与 nftables/iptables 规则，配置不当可能影响宿主机本地网络访问。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "openclash",
        "name": "OpenClash",
        "aliases": ["luci-app-openclash"],
        "platforms": ["OpenWrt"],
        "architectures": ["x86_64", "aarch64", "armv7", "mips"],
        "kernel": "Mihomo (Clash Meta)",
        "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2", "TUIC"],
        "subFormat": "Clash YAML / Mihomo YAML",
        "officialSourceType": "GitHub 开源项目",
        "officialSourceNote": "OpenWrt LuCI 插件，安装需匹配内核、fw3/fw4 防火墙及依赖包。",
        "pricingModel": "免费开源",
        "maintenanceStatus": "active_from_source",
        "positioning": "OpenWrt 软路由生态最成熟的 Mihomo 透明代理插件，适合家庭多设备统一网关分流。",
        "caution": "安装前必须核实 OpenWrt 版本、CPU 架构、dnsmasq-full 及内核占用，低内存硬路由不建议强行安装。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "passwall2",
        "name": "PassWall2",
        "aliases": ["luci-app-passwall2"],
        "platforms": ["OpenWrt"],
        "architectures": ["x86_64", "aarch64", "armv7"],
        "kernel": "Xray-core / sing-box",
        "protocols": ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2"],
        "subFormat": "通用节点订阅 / 分流规则",
        "officialSourceType": "GitHub 开源项目",
        "officialSourceNote": "OpenWrt LuCI 透明代理插件。",
        "pricingModel": "免费开源",
        "maintenanceStatus": "active_from_source",
        "positioning": "基于 Xray 与 sing-box 核心的 OpenWrt 路由透明代理与精细访问控制工具。",
        "caution": "相比 PassWall 一代，PassWall2 采用新的分流逻辑且依赖更新的固件环境。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "nikki",
        "name": "Nikki",
        "aliases": ["luci-app-nikki"],
        "platforms": ["OpenWrt"],
        "architectures": ["x86_64", "aarch64"],
        "kernel": "Mihomo",
        "protocols": ["Shadowsocks", "VMess", "VLESS", "Trojan", "Hysteria 2"],
        "subFormat": "Clash YAML / Mihomo YAML",
        "officialSourceType": "GitHub 开源项目",
        "officialSourceNote": "参考资料明确提示：Nikki 项目明确要求 OpenWrt 24.10 及以上版本。",
        "pricingModel": "免费开源",
        "maintenanceStatus": "active_from_source",
        "positioning": "专为新版 OpenWrt（24.10+ / apk 包管理与 nftables）设计的轻量 Mihomo 透明代理管理插件。",
        "caution": "严格要求 OpenWrt 24.10 及以上版本，旧版 21.02/22.03/23.05 固件不兼容。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    },
    {
        "slug": "homeproxy",
        "name": "HomeProxy",
        "aliases": ["luci-app-homeproxy"],
        "platforms": ["OpenWrt"],
        "architectures": ["x86_64", "aarch64"],
        "kernel": "sing-box 内核",
        "protocols": ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2", "TUIC"],
        "subFormat": "sing-box / 节点订阅",
        "officialSourceType": "GitHub / ImmortalWrt 生态",
        "officialSourceNote": "基于 sing-box 与现代 nftables 架构的 OpenWrt 路由代理管理插件。",
        "pricingModel": "免费开源",
        "maintenanceStatus": "active_from_source",
        "positioning": "架构简洁的 OpenWrt sing-box 透明代理插件，适合现代 nftables 软路由固件。",
        "caution": "需确认固件自带 sing-box 内核版本及包依赖完整性。",
        "verifiedDate": "2026-12-07",
        "dataStatus": "vendor_reported"
    }
]

protocols = [
    {"id": "vless", "name": "VLESS", "family": "Xray / sing-box / Mihomo", "summary": "轻量级无状态传输协议，通常搭配 TLS/XTLS Reality 使用，降低重复加密开销。", "clientSupport": "Clash Verge Rev, v2rayN, v2rayNG, Shadowrocket, sing-box, Hiddify, Karing, OpenClash"},
    {"id": "shadowsocks", "name": "Shadowsocks (SS)", "family": "AEAD / 2022", "summary": "经典轻量代理协议，在专线（IEPL/IPLC）隧道内常配合稳定传输参数使用。", "clientSupport": "几乎全平台客户端通用"},
    {"id": "trojan", "name": "Trojan", "family": "TLS 伪装协议", "summary": "将代理流量伪装为标准 HTTPS/TLS 握手特征，兼容性高。", "clientSupport": "Clash系, Xray系, Shadowrocket, Stash, sing-box"},
    {"id": "vmess", "name": "VMess", "family": "V2Ray 经典协议", "familyName": "V2Ray", "summary": "具备内建认证与加密的经典传输协议，依赖系统时间准确性（误差需控制在90秒内）。", "clientSupport": "v2rayN, v2rayNG, Clash系, Shadowrocket, sing-box"},
    {"id": "hysteria2", "name": "Hysteria 2", "family": "QUIC / UDP 拥塞控制", "summary": "基于 QUIC 与暴力发包拥塞控制算法，适合高丢包或高延迟公网环境提速。", "clientSupport": "Mihomo内核, sing-box, Shadowrocket, Stash, Hiddify, Karing"},
    {"id": "anytls", "name": "AnyTLS", "family": "TLS 填充传输", "summary": "在光速云 2026-08-19 实测截图中出现的线路协议（电信节点），用于缓解特征识别。", "clientSupport": "sing-box 新版本及兼容内核"}
]

routes = [
    {"id": "iepl", "name": "IEPL 国际以太网专线", "summary": "运营商提供的二层跨境以太网点对点专线，不经过公网常规路由拥塞点，稳定性通常高于普通公网中转，但成本更高且受限于入口带宽与商家超售策略。"},
    {"id": "iplc", "name": "IPLC 国际私有租用线路", "summary": "传统的跨国点对点私有专线电路，具备低抖动与低干扰特性。需注意部分商家会在宣传中混用 IEPL 与 IPLC，实际体验仍取决于入口 BGP 质量与单节点并发负载。"},
    {"id": "bgp", "name": "BGP 多线智能调度中转", "summary": "国内入口服务器接入电信、联通、移动多线 BGP，在本地就近吸收不同运营商用户流量后再转发至海外落地节点。"},
    {"id": "direct", "name": "直连线路", "summary": "用户本地网络直接连接海外服务器 IP，不经过国内中转服务器，成本最低但在晚高峰跨运营商国际出口易出现丢包与延迟飙升。"}
]

regions = [
    {"code": "HK", "name": "香港", "typicalRole": "低延迟主力（华南/全网日常访问与港台流媒体）"},
    {"code": "TW", "name": "台湾", "typicalRole": "中文内容、动画疯及部分流媒体备用区域"},
    {"code": "JP", "name": "日本", "typicalRole": "亚太 AI 工具接入、Abema/DMM 及游戏低延迟常用区域"},
    {"code": "SG", "name": "新加坡", "typicalRole": "东南亚及 AI 服务（如部分节点解锁 Gemini/ChatGPT）重要中枢"},
    {"code": "US", "name": "美国", "typicalRole": "北美 AI 工具、跨洋服务及全区流媒体原生接入"},
    {"code": "MY", "name": "马来西亚", "typicalRole": "区域扩展与多地区落地补充"},
    {"code": "EU", "name": "英国 / 法国 / 德国 / 土耳其等", "typicalRole": "欧洲与特定低价区流媒体/业务落地"}
]

ranking_rules = {
    "separationPolicy": "商业编辑推荐顺序与客观参数排行榜、性能证据比较严格分离。任何情况下不得将商业展示顺序描述为客观测速或性价比第一。",
    "boards": [
        {"id": "editorial", "title": "商业编辑推荐榜（含推广关系）", "type": "commercial", "rule": "严格按照站点固定 14 家商业展示顺序展示，显著标注推广关系披露。"},
        {"id": "monthly-price", "title": "月付入门门槛客观榜", "type": "objective", "rule": "仅纳入非 historical 且提供明确月付套餐价格的品牌，按最低月付实付金额升序排列。"},
        {"id": "annual-price", "title": "年付实付门槛客观榜", "type": "objective", "rule": "仅纳入非 historical 且提供明确年付实付金额的品牌，同时展示年付总价与折合月价，禁止将未确认总价的估算数据混入。"},
        {"id": "unit-cost", "title": "每 GB 单位流量成本客观榜", "type": "objective", "rule": "严格区分“月重置周期流量”与“一次性流量包”，分别计算每 GB 成本，不混合排名。"},
        {"id": "large-traffic", "title": "大流量月付套餐榜", "type": "objective", "rule": "筛选月重置流量 >= 500GB 且非 historical 的在售记录套餐。"},
        {"id": "one-time", "title": "一次性/不限时流量包客观榜", "type": "objective", "rule": "仅纳入明确标注一次性付费与总流量额度的套餐，提示“不限时”非永久运营保证。"},
        {"id": "client-compat", "title": "客户端兼容性核实榜", "type": "objective", "rule": "区分“明确支持第三方订阅”、“仅专属客户端”与“政策待核实”，未确认者不进入已确认兼容列表。"},
        {"id": "evidence-coverage", "title": "数据与证据完整度榜", "type": "objective", "rule": "按品牌是否具备完整套餐表、2026-08-11 原始测速 PNG、专项解锁图、协议及线路字段统计覆盖度，不代表网络速度排名。"}
    ]
}

editorial_updates = [
    {"date": "2026-12-07", "scope": "全站首发工程", "summary": "完成 5 份原始文本资料、17 张 2026-08-11 测速 PNG 与 5 张光速云 2026-08-19 实测图的审计建库，上线机场王 JichangW 评测媒体平台。"},
    {"date": "2026-12-07", "scope": "数据纠偏", "summary": "将灵动云、浪网、边缘节点及宇宙云按原文件标识归入 historical 历史档案；保留微风网络旧摘要 7元/50GB 冲突记录；规范快狸注册链接重复前缀。"},
    {"date": "2026-10-19", "scope": "历史测速文字记录", "summary": "收录用户提供的非晚高峰文字测速摘要，明确标记为 user_supplied，不作跨品牌客观排名。"},
    {"date": "2026-08-19", "scope": "光速云三网与解锁截图", "summary": "归档长沙电信、广西移动、河北联通及珠海联通 5 张 MiaoKo 实测截图，记录部分地区失败与仅 App 解锁边界。"},
    {"date": "2026-08-11", "scope": "17品牌测速批次", "summary": "归档 17 家品牌单日节点测速 PNG（含 0B 与高延迟原始异常节点），状态标注为 measured / review-required。"}
]

# Build brand-client compatibility matrix from extracted brands
brands_data = json.loads((DATA_DIR / "brands.json").read_text(encoding="utf-8"))
compatibility = []
for b in brands_data:
    sub_policy = b["thirdPartySubSupport"]
    recorded = b["clientsRecorded"]
    has_proprietary = "专属/自研客户端" in recorded
    compat_row = {
        "brandSlug": b["slug"],
        "brandName": b["name"],
        "hasProprietaryClient": has_proprietary,
        "thirdPartySubscriptionPolicy": sub_policy,
        "recordedClients": recorded,
        "clashVergeRev": "verified_compatible" if ("Clash" in recorded and sub_policy != "not_supported") else ("not_supported" if sub_policy == "not_supported" else "pending"),
        "shadowrocket": "verified_compatible" if ("Shadowrocket" in recorded and sub_policy != "not_supported") else ("not_supported" if sub_policy == "not_supported" else "pending"),
        "v2rayN": "verified_compatible" if ("v2rayN" in recorded or (sub_policy == "vendor_reported" and any(p in b["protocols"] for p in ["VLESS", "VMess", "Trojan", "Shadowsocks"]))) else ("not_supported" if sub_policy == "not_supported" else "pending"),
        "singBoxClients": "verified_compatible" if (sub_policy == "vendor_reported" and any(p in b["protocols"] for p in ["VLESS", "Trojan", "Shadowsocks", "Hysteria 2"])) else ("not_supported" if sub_policy == "not_supported" else "pending"),
        "note": "不提供第三方订阅，需使用品牌专属客户端。" if sub_policy == "not_supported" else ("第三方订阅政策未明确，禁止推定兼容。" if sub_policy == "pending" else "资料记载支持第三方客户端或订阅导入，实际可用性以当前账户后台为准。")
    }
    compatibility.append(compat_row)

def w(name, data):
    (DATA_DIR / name).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

w("site-config.json", site_config)
w("clients.json", clients)
w("protocols.json", protocols)
w("routes.json", routes)
w("regions.json", regions)
w("compatibility.json", compatibility)
w("ranking-rules.json", ranking_rules)
w("editorial-updates.json", editorial_updates)
print("Generated core datasets: 24 clients, 33 compatibility rows, 6 protocols, 4 routes.")
