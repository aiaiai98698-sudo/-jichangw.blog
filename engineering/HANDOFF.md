# HANDOFF.md — 机场王（jichangw.blog）项目交接手册

## 1. 项目当前状态
- **本地预览地址**：`http://localhost:4173/`（需先运行 `npm run preview`）
- **正式上线状态**：**未上线**（未获得服务器与 DNS 授权，且 `data/site-config.json` 中 `indexable` 保持 `false`）。

## 2. 常用运维与验证命令
（如系统 PATH 未默认包含 `~/.local/bin`，执行前先运行 `export PATH="$HOME/.local/bin:$PATH"`）
```bash
cd "/Users/mac/Desktop/ jichangw.blog"
npm run dev       # 开发热更新预览
npm run build     # 生成生产 dist + robots/sitemap/rss + Pagefind 中文索引
npm run preview   # 本地 4173 端口预览生产产物
npm run verify    # 执行 TypeScript + Vitest + 全站 SEO/死链/内容/防泄露审计
```

## 3. 上线前必须由用户决定的事项
1. 确认是否授权将 `data/site-config.json` 的 `"indexable"` 从 `false` 改为 `true` 并重新运行 `npm run build`。
2. 确认 Apache 目标服务器信息、HTTPS 证书路径及部署时机（参见 `deployment/apache/DEPLOY.md`）。
3. 核定是否将 `review-required` 的 22 张实测证据图片标记为 `approved`，以及是否需要补充 12 家缺失完整套餐表品牌的最新报价。
