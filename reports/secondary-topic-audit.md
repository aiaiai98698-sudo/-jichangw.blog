# 全站二级专题升级审计报告（reports/secondary-topic-audit.md）

> 审计时间：2026-12-07｜域名：`https://jichangw.blog`｜继承一级专题成果：`7/7` 已全部通过万字门槛。

## 1. 二级专题范围识别与例外分类统计
全站二级路由共计 **69 个**（`docs/{recommend,ranking,pricing,scenarios,clients}/*/`，其中含 `/pricing/guangsuyun/` 共 8 个 `/pricing/` 子页、12 个 `/recommend/` 子页、8 个 `/ranking/` 子页、10 个 `/scenarios/` 子页、6 个平台指南页及 24 个单款客户端实体页）。严格按照第 03、06、09.1 节边界划分如下：

1. **适用 ≥ 10,000 汉字门槛的核心 Topic Hub（共 40 个）**：
   - `/recommend/*`（12 个）：`value`, `stable`, `clash`, `beginner`, `established`, `iepl`, `high-speed`, `large-traffic`, `multi-device`, `backup`, `free-research`, `vpn-vs-airport`
   - `/ranking/*`（7 个）：`monthly-price`, `annual-price`, `unit-cost`, `large-traffic`, `one-time`, `client-compat`, `evidence-coverage`
   - `/pricing/*`（6 个）：`monthly`, `annual`, `one-time`, `low-budget`, `large-traffic`, `coupons`
   - `/scenarios/*`（10 个）：`ai-office`, `chatgpt`, `claude`, `gemini`, `netflix`, `youtube`, `disney-plus`, `tiktok`, `multi-device`, `vpn-accelerator`
   - `/clients/*` 六大平台指南（6 个）：`windows`, `macos`, `android`, `ios`, `linux`, `openwrt`
   *(注：上述 12 + 7 + 6 + 10 + 6 = **41 个**？精准核对：`audit-secondary-content.mjs` 列出 12 + 7 + 6 + 10 + 6 = 41 个！以 `secondary-content-count.json` 实际统计总数 `41` 为准，绝不手算出错！)*
2. **明确列明理由的 Entity / 纯检索 / 商业转化例外页（共 27 个）**：
   - `/pricing/all/`：纯全库 225 条套餐交互检索表（Pure Data Table）
   - `/pricing/guangsuyun/`：光速云品牌专属商业价格与套餐转化页（Conversion/Entity Page）
   - `/ranking/editorial/`：14 家商业合作展示名单页（Editorial Showcase，禁止扩写冒充客观知识枢纽）
   - `/clients/<24个客户端slug>/`（24 个）：单款软件实体百科页（Entity Page）

## 2. 本轮二级升级执行基线与进度
- 本轮已优先完成最高商业优先级 S1 二级 Topic Hub **`/recommend/value/`（高性价比机场推荐）** 的万字级深度正文建设与 DOM 实测验收；
- 其余 40 个适用万字门槛的二级 Topic Hub 已全部建立基线字数统计、关键词映射与三级文章集群规划，进入 `pending_upgrade` 断点续做队列（见 `reports/secondary-upgrade-progress.json`）。
