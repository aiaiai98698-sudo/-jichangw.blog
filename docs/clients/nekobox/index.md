---
title: NekoBox for Android下载与使用百科：内核、支持协议、平台架构与兼容查询｜机场王
description: NekoBox for Android独立软件百科：覆盖支持平台（Android）、硬件架构、sing-box 内核内核、VLESS / VMess / Trojan / Shadowsocks / Hysteria 2 / TUIC协议支持及官方来源安全提醒。
schemaType: TechArticle
datePublished: "2026-12-07"
dateModified: "2026-12-07"
---

# NekoBox for Android 完整百科：配置格式、平台架构与安全来源核查

> **核心定位（Answer-First）**：适合有一定基础的 Android 用户的 sing-box 系客户端，支持链式代理与多格式导入。

> **维护与安全特别警示**：参考资料安全警告：NekoBox 官方项目已提示维护资源有限，且特别警告不要使用其名称下已被第三方控制的 Google Play 版本。 — 严禁下载 Google Play 上被第三方控制的同名假冒/接管版本，仅核验官方 GitHub 发布源，或改选 Karing / FlClash / v2rayNG。

## 一、软件实体参数档案

| 属性 | 参数详情 |
|---|---|
| 软件名称与别名 | NekoBox for Android（NekoBox / NB4A） |
| 官方项目渠道 | GitHub 开源项目（参考资料安全警告：NekoBox 官方项目已提示维护资源有限，且特别警告不要使用其名称下已被第三方控制的 Google Play 版本。） |
| 支持操作系统 | Android |
| 支持硬件架构 | arm64-v8a / armeabi-v7a |
| 底层代理内核 | `sing-box 内核` |
| 支持传输协议 | VLESS / VMess / Trojan / Shadowsocks / Hysteria 2 / TUIC |
| 订阅与配置格式 | `通用 URI / sing-box / 订阅链接` |
| 授权与价格模型 | 免费开源 |
| 核实状态与日期 | `vendor_reported` · 核实日期 2026-12-07 |

## 二、使用要点与硬件/系统避坑注意事项

严禁下载 Google Play 上被第三方控制的同名假冒/接管版本，仅核验官方 GitHub 发布源，或改选 Karing / FlClash / v2rayNG。

- **机场订阅兼容核对**：导入订阅前，请先确认目标机场支持 通用 URI / sing-box / 订阅链接 并已开放第三方订阅。例如光速云明确支持 Clash / Shadowrocket 第三方导入，而隐形人明确不提供第三方订阅。
- **在线排查**：使用下方工具筛选兼容机场，或运行故障向导排查超时与分流问题。

<ClientCompatFinder />

<FaqSection :items='[{"q": "NekoBox for Android 在哪里下载最安全？", "a": "请仅从官方项目通道（GitHub 开源项目）获取安装包。参考资料安全警告：NekoBox 官方项目已提示维护资源有限，且特别警告不要使用其名称下已被第三方控制的 Google Play 版本。，切勿在非官方搬运站或网盘下载未知修改包。", "url": "/academy/software-security-privacy/"}, {"q": "机场订阅一定能直接导入 NekoBox for Android 吗？", "a": "不一定。NekoBox for Android 主要接受 通用 URI / sing-box / 订阅链接；若机场仅提供专属自研客户端且不开放第三方订阅，或未提供对应格式，则无法直接导入。", "url": "/tools/#compat"}]' />

## 三、关联通道与延伸知识
- [返回 24 款客户端总库](/clients/)
- [阅读《Mihomo、Xray-core 与 sing-box 内核差异解析》](/academy/client-kernels-explained/)
- [阅读《系统代理与 TUN 虚拟网卡模式怎么选》](/academy/system-proxy-vs-tun/)
