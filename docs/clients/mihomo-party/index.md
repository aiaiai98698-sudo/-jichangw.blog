---
title: Mihomo Party下载与使用百科：内核、支持协议、平台架构与兼容查询｜机场王
description: Mihomo Party独立软件百科：覆盖支持平台（Windows / macOS / Linux）、硬件架构、Mihomo (Clash Meta)内核、Shadowsocks / VMess / VLESS / Trojan / Hysteria 2协议支持及官方来源安全提醒。
schemaType: TechArticle
datePublished: "2026-12-07"
dateModified: "2026-12-07"
---

# Mihomo Party 完整百科：配置格式、平台架构与安全来源核查

> **核心定位（Answer-First）**：提供 Mihomo 内核图形界面与配置覆写能力，适合历史教程和迁移参考场景。

> **维护与安全特别警示**：参考资料提示：应单独关注项目维护状态，不宜未经核实就标为持续更新的首选客户端。 — 维护活跃度需单独核实，新装用户可优先对比 Clash Verge Rev 或 FlClash。

## 一、软件实体参数档案

| 属性 | 参数详情 |
|---|---|
| 软件名称与别名 | Mihomo Party（Party） |
| 官方项目渠道 | GitHub 开源项目（参考资料提示：应单独关注项目维护状态，不宜未经核实就标为持续更新的首选客户端。） |
| 支持操作系统 | Windows / macOS / Linux |
| 支持硬件架构 | x64 / arm64 |
| 底层代理内核 | `Mihomo (Clash Meta)` |
| 支持传输协议 | Shadowsocks / VMess / VLESS / Trojan / Hysteria 2 |
| 订阅与配置格式 | `Clash YAML / Mihomo YAML` |
| 授权与价格模型 | 免费开源 |
| 核实状态与日期 | `vendor_reported` · 核实日期 2026-12-07 |

## 二、使用要点与硬件/系统避坑注意事项

维护活跃度需单独核实，新装用户可优先对比 Clash Verge Rev 或 FlClash。

- **机场订阅兼容核对**：导入订阅前，请先确认目标机场支持 Clash YAML / Mihomo YAML 并已开放第三方订阅。例如光速云明确支持 Clash / Shadowrocket 第三方导入，而隐形人明确不提供第三方订阅。
- **在线排查**：使用下方工具筛选兼容机场，或运行故障向导排查超时与分流问题。

<ClientCompatFinder />

<FaqSection :items='[{"q": "Mihomo Party 在哪里下载最安全？", "a": "请仅从官方项目通道（GitHub 开源项目）获取安装包。参考资料提示：应单独关注项目维护状态，不宜未经核实就标为持续更新的首选客户端。，切勿在非官方搬运站或网盘下载未知修改包。", "url": "/academy/software-security-privacy/"}, {"q": "机场订阅一定能直接导入 Mihomo Party 吗？", "a": "不一定。Mihomo Party 主要接受 Clash YAML / Mihomo YAML；若机场仅提供专属自研客户端且不开放第三方订阅，或未提供对应格式，则无法直接导入。", "url": "/tools/#compat"}]' />

## 三、关联通道与延伸知识
- [返回 24 款客户端总库](/clients/)
- [阅读《Mihomo、Xray-core 与 sing-box 内核差异解析》](/academy/client-kernels-explained/)
- [阅读《系统代理与 TUN 虚拟网卡模式怎么选》](/academy/system-proxy-vs-tun/)
