---
title: Streisand下载与使用百科：内核、支持协议、平台架构与兼容查询｜机场王
description: Streisand独立软件百科：覆盖支持平台（iOS / iPadOS）、硬件架构、多协议核心内核、VLESS / VMess / Trojan / Shadowsocks / Hysteria 2协议支持及官方来源安全提醒。
schemaType: TechArticle
datePublished: "2026-12-07"
dateModified: "2026-12-07"
---

# Streisand 完整百科：配置格式、平台架构与安全来源核查

> **核心定位（Answer-First）**：支持 VLESS、VMess、Trojan、Hysteria 等主流协议的 iOS 轻量代理客户端。

## 一、软件实体参数档案

| 属性 | 参数详情 |
|---|---|
| 软件名称与别名 | Streisand（Streisand iOS） |
| 官方项目渠道 | App Store（App Store 免费/内购状态以所属地区商店为准。） |
| 支持操作系统 | iOS / iPadOS |
| 支持硬件架构 | arm64 |
| 底层代理内核 | `多协议核心` |
| 支持传输协议 | VLESS / VMess / Trojan / Shadowsocks / Hysteria 2 |
| 订阅与配置格式 | `通用订阅链接 / 节点 URI` |
| 授权与价格模型 | 免费基础功能（以 App Store 实时页面为准） |
| 核实状态与日期 | `vendor_reported` · 核实日期 2026-12-07 |

## 二、使用要点与硬件/系统避坑注意事项

规则系统相较 Shadowrocket / Stash 更简洁，适合常规节点订阅使用。

- **机场订阅兼容核对**：导入订阅前，请先确认目标机场支持 通用订阅链接 / 节点 URI 并已开放第三方订阅。例如光速云明确支持 Clash / Shadowrocket 第三方导入，而隐形人明确不提供第三方订阅。
- **在线排查**：使用下方工具筛选兼容机场，或运行故障向导排查超时与分流问题。

<ClientCompatFinder />

<FaqSection :items='[{"q": "Streisand 在哪里下载最安全？", "a": "请仅从官方项目通道（App Store）获取安装包。App Store 免费/内购状态以所属地区商店为准。，切勿在非官方搬运站或网盘下载未知修改包。", "url": "/academy/software-security-privacy/"}, {"q": "机场订阅一定能直接导入 Streisand 吗？", "a": "不一定。Streisand 主要接受 通用订阅链接 / 节点 URI；若机场仅提供专属自研客户端且不开放第三方订阅，或未提供对应格式，则无法直接导入。", "url": "/tools/#compat"}]' />

## 三、关联通道与延伸知识
- [返回 24 款客户端总库](/clients/)
- [阅读《Mihomo、Xray-core 与 sing-box 内核差异解析》](/academy/client-kernels-explained/)
- [阅读《系统代理与 TUN 虚拟网卡模式怎么选》](/academy/system-proxy-vs-tun/)
