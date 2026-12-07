---
title: Clash Verge Rev下载与使用百科：内核、支持协议、平台架构与兼容查询｜机场王
description: Clash Verge Rev独立软件百科：覆盖支持平台（Windows / macOS / Linux）、硬件架构、Mihomo (Clash Meta)内核、Shadowsocks / VMess / VLESS / Trojan / Hysteria 2 / TUIC协议支持及官方来源安全提醒。
schemaType: TechArticle
datePublished: "2026-12-07"
dateModified: "2026-12-07"
---

# Clash Verge Rev 完整百科：配置格式、平台架构与安全来源核查

> **核心定位（Answer-First）**：桌面端主流 Mihomo GUI 客户端，支持订阅管理、规则分流与 TUN 模式，兼顾新手与进阶用户。

## 一、软件实体参数档案

| 属性 | 参数详情 |
|---|---|
| 软件名称与别名 | Clash Verge Rev（Clash Verge / CVR） |
| 官方项目渠道 | GitHub 开源项目（GitHub 官方仓库发布（离线构建未联网校验最新 Release 版本号）） |
| 支持操作系统 | Windows / macOS / Linux |
| 支持硬件架构 | x64 (amd64) / arm64 (Apple Silicon / Linux arm64) |
| 底层代理内核 | `Mihomo (Clash Meta)` |
| 支持传输协议 | Shadowsocks / VMess / VLESS / Trojan / Hysteria 2 / TUIC |
| 订阅与配置格式 | `Clash YAML / Mihomo YAML` |
| 授权与价格模型 | 免费开源 |
| 核实状态与日期 | `vendor_reported` · 核实日期 2026-12-07 |

## 二、使用要点与硬件/系统避坑注意事项

安装前需区分 Windows x64/arm64、macOS Intel/Apple Silicon 与 Linux DEB/RPM/AppImage。

- **机场订阅兼容核对**：导入订阅前，请先确认目标机场支持 Clash YAML / Mihomo YAML 并已开放第三方订阅。例如光速云明确支持 Clash / Shadowrocket 第三方导入，而隐形人明确不提供第三方订阅。
- **在线排查**：使用下方工具筛选兼容机场，或运行故障向导排查超时与分流问题。

<ClientCompatFinder />

<FaqSection :items='[{"q": "Clash Verge Rev 在哪里下载最安全？", "a": "请仅从官方项目通道（GitHub 开源项目）获取安装包。GitHub 官方仓库发布（离线构建未联网校验最新 Release 版本号），切勿在非官方搬运站或网盘下载未知修改包。", "url": "/academy/software-security-privacy/"}, {"q": "机场订阅一定能直接导入 Clash Verge Rev 吗？", "a": "不一定。Clash Verge Rev 主要接受 Clash YAML / Mihomo YAML；若机场仅提供专属自研客户端且不开放第三方订阅，或未提供对应格式，则无法直接导入。", "url": "/tools/#compat"}]' />

## 三、关联通道与延伸知识
- [返回 24 款客户端总库](/clients/)
- [阅读《Mihomo、Xray-core 与 sing-box 内核差异解析》](/academy/client-kernels-explained/)
- [阅读《系统代理与 TUN 虚拟网卡模式怎么选》](/academy/system-proxy-vs-tun/)
