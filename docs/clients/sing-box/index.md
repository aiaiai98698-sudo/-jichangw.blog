---
title: sing-box (SFA / SFI / SFM / Desktop)下载与使用百科：内核、支持协议、平台架构与兼容查询｜机场王
description: sing-box (SFA / SFI / SFM / Desktop)独立软件百科：覆盖支持平台（Windows / macOS / Android / iOS / Linux）、硬件架构、sing-box 原生内核内核、VLESS / VMess / Trojan / Shadowsocks / Hysteria 2 / TUIC / AnyTLS / WireGuard协议支持及官方来源安全提醒。
schemaType: TechArticle
datePublished: "2026-12-07"
dateModified: "2026-12-07"
---

# sing-box (SFA / SFI / SFM / Desktop) 完整百科：配置格式、平台架构与安全来源核查

> **核心定位（Answer-First）**：新一代通用代理平台官方图形端（SFA/SFI/SFM），性能开销低且支持协议前沿。

## 一、软件实体参数档案

| 属性 | 参数详情 |
|---|---|
| 软件名称与别名 | sing-box (SFA / SFI / SFM / Desktop)（SFA / SFI / SFM / sing-box 官方客户端） |
| 官方项目渠道 | 官方文档 / App Store / Google Play / GitHub（官方原版跨平台图形客户端，适合直接下发原生 sing-box JSON 的服务商。） |
| 支持操作系统 | Windows / macOS / Android / iOS / Linux |
| 支持硬件架构 | x64 / arm64 / arm64-v8a |
| 底层代理内核 | `sing-box 原生内核` |
| 支持传输协议 | VLESS / VMess / Trojan / Shadowsocks / Hysteria 2 / TUIC / AnyTLS / WireGuard |
| 订阅与配置格式 | `sing-box JSON 配置` |
| 授权与价格模型 | 免费开源 |
| 核实状态与日期 | `vendor_reported` · 核实日期 2026-12-07 |

## 二、使用要点与硬件/系统避坑注意事项

原生仅接受 sing-box JSON 格式，若机场只提供 Clash YAML 需改用 Karing、Hiddify 或 Mihomo 系软件。

- **机场订阅兼容核对**：导入订阅前，请先确认目标机场支持 sing-box JSON 配置 并已开放第三方订阅。例如光速云明确支持 Clash / Shadowrocket 第三方导入，而隐形人明确不提供第三方订阅。
- **在线排查**：使用下方工具筛选兼容机场，或运行故障向导排查超时与分流问题。

<ClientCompatFinder />

<FaqSection :items='[{"q": "sing-box (SFA / SFI / SFM / Desktop) 在哪里下载最安全？", "a": "请仅从官方项目通道（官方文档 / App Store / Google Play / GitHub）获取安装包。官方原版跨平台图形客户端，适合直接下发原生 sing-box JSON 的服务商。，切勿在非官方搬运站或网盘下载未知修改包。", "url": "/academy/software-security-privacy/"}, {"q": "机场订阅一定能直接导入 sing-box (SFA / SFI / SFM / Desktop) 吗？", "a": "不一定。sing-box (SFA / SFI / SFM / Desktop) 主要接受 sing-box JSON 配置；若机场仅提供专属自研客户端且不开放第三方订阅，或未提供对应格式，则无法直接导入。", "url": "/tools/#compat"}]' />

## 三、关联通道与延伸知识
- [返回 24 款客户端总库](/clients/)
- [阅读《Mihomo、Xray-core 与 sing-box 内核差异解析》](/academy/client-kernels-explained/)
- [阅读《系统代理与 TUN 虚拟网卡模式怎么选》](/academy/system-proxy-vs-tun/)
