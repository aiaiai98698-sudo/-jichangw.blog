# Apache 静态部署与正式上线操作指南

> **上线状态提醒**：当前工程处于本地开发与构建验收阶段，`data/site-config.json` 中 `"indexable": false`。**未经用户明确授权前，不得切换为 `true` 或向生产服务器执行上传上线。**

## 1. 本地构建生产静态产物
```bash
npm install
npm run verify
npm run build
```
最终静态站点产物位于：`docs/.vitepress/dist/`，其中已自动包含：
- 所有静态 HTML 页面（目录型 `index.html` 结构）
- `/pagefind/` 中文全文检索索引与 WASM 片段
- `/sitemap.xml`、`/robots.txt`、`/rss.xml`、`/404.html`
- `/brand/` SVG 资产与 `/evidence/` 只读实测图片

## 2. 切换生产索引开关（仅授权后执行）
1. 修改 `data/site-config.json` 中 `"indexable": true`。
2. 重新执行 `npm run build && npm run verify`，确认 `docs/.vitepress/dist/robots.txt` 已切换为 `Allow: /` 且各页面 `<meta name="robots">` 为 `index, follow`。

## 3. 上传与 Apache 配置要点
1. 备份当前线上目录：
   ```bash
   tar -czf /var/backups/jichangw-dist-$(date +%F-%H%M).tar.gz /var/www/jichangw.blog/public_html
   ```
2. 将 `docs/.vitepress/dist/` 下全部内容同步至 `DocumentRoot`（同时复制 `deployment/apache/.htaccess` 至根目录）。
3. 启用 Apache 必需模块：`a2enmod rewrite ssl headers deflate mime`，加载 `jichangw.blog.conf` 并执行 `apache2ctl configtest && systemctl reload apache2`。
4. 若需旧 URL 301 重定向，仅对历史核实 URL 使用一对一 `Redirect 301 /old-path/ https://jichangw.blog/new-path/`，禁止把全部 404 重定向到首页。

## 4. 回滚方案
如上线后发现路径异常，直接解压第 3 步备份归档覆盖 `public_html` 即可 10 秒恢复原站点。

## 5. 上线后搜索引擎提交
1. 在 Google Search Console 与 Bing Webmaster Tools 中验证 `https://jichangw.blog` 所有权；
2. 提交 `https://jichangw.blog/sitemap.xml`；
3. 按需配置 IndexNow Key 验证文件用于 Bing 快速变更通知。
