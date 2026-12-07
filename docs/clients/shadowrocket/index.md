---
title: Shadowrocket下载与使用百科：内核、支持协议、平台架构与兼容查询｜机场王
description: Shadowrocket独立软件百科：覆盖支持平台（iOS / iPadOS / macOS (Apple Silicon)）、硬件架构、自研混合代理核心内核、Shadowsocks / VMess / VLESS / Trojan / Hysteria 2 / TUIC / WireGuard协议支持及官方来源安全提醒。
schemaType: TechArticle
datePublished: "2026-12-07"
dateModified: "2026-12-07"
---

# Shadowrocket 完整百科：配置格式、平台架构与安全来源核查

> **核心定位（Answer-First）**：iOS/iPadOS 最普及的规则代理客户端，支持订阅管理、流量与请求查看及绝大多数机场订阅格式。

## 一、软件实体参数档案

| 属性 | 参数详情 |
|---|---|
| 软件名称与别名 | Shadowrocket（小火箭） |
| 官方项目渠道 | App Store（非国区付费应用）（参考资料提示：在美国 App Store 显示为付费应用，实际售价与上架情况以用户所属地区为准。） |
| 支持操作系统 | iOS / iPadOS / macOS (Apple Silicon) |
| 支持硬件架构 | arm64 |
| 底层代理内核 | `自研混合代理核心` |
| 支持传输协议 | Shadowsocks / VMess / VLESS / Trojan / Hysteria 2 / TUIC / WireGuard |
| 订阅与配置格式 | `Base64 / 通用订阅 / Clash 部分转换 / 模块配置` |
| 授权与价格模型 | 一次性买断付费（以 App Store 实时标价为准） |
| 核实状态与日期 | `vendor_reported` · 核实日期 2026-12-07 |

## 二、使用要点与硬件/系统避坑注意事项

中国大陆区 App Store 未上架，切勿使用来源不明的共享 Apple ID 登录 iCloud，仅可在 App Store 商店内切换安全账号下载。

- **机场订阅兼容核对**：导入订阅前，请先确认目标机场支持 Base64 / 通用订阅 / Clash 部分转换 / 模块配置 并已开放第三方订阅。例如光速云明确支持 Clash / Shadowrocket 第三方导入，而隐形人明确不提供第三方订阅。
- **在线排查**：使用下方工具筛选兼容机场，或运行故障向导排查超时与分流问题。

<ClientCompatFinder />

<FaqSection :items='[{"q": "Shadowrocket 在哪里下载最安全？", "a": "请仅从官方项目通道（App Store（非国区付费应用））获取安装包。参考资料提示：在美国 App Store 显示为付费应用，实际售价与上架情况以用户所属地区为准。，切勿在非官方搬运站或网盘下载未知修改包。", "url": "/academy/software-security-privacy/"}, {"q": "机场订阅一定能直接导入 Shadowrocket 吗？", "a": "不一定。Shadowrocket 主要接受 Base64 / 通用订阅 / Clash 部分转换 / 模块配置；若机场仅提供专属自研客户端且不开放第三方订阅，或未提供对应格式，则无法直接导入。", "url": "/tools/#compat"}]' />

## 三、关联通道与延伸知识
- [返回 24 款客户端总库](/clients/)
- [阅读《Mihomo、Xray-core 与 sing-box 内核差异解析》](/academy/client-kernels-explained/)
- [阅读《系统代理与 TUN 虚拟网卡模式怎么选》](/academy/system-proxy-vs-tun/)
