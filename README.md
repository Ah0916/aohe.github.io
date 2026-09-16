# Ao He 个人网站

这是最终维护文件夹。包含五个网页、头像、CV、关键词筛选，以及本地可视化编辑器。后续请修改这一份，不要继续编辑旧的 ah0916 或 ahe619 文件夹。

正式地址配置为 **https://ao-he.github.io/**，适用于 GitHub 用户名 `ao-he`。目前只是交付文件，并没有自动发布。

## 1. 上传 GitHub

1. 用 `ao-he` 账号打开已有仓库 `ao-he/ao-he.github.io`。无需新建仓库。
2. 打开仓库，选择 Add file → Upload files。
3. 把**本文件夹里面的文件和子文件夹**上传到仓库根目录。不要把整个外层文件夹套进去，也不要只上传 ZIP。上传后根目录必须能直接看到 `index.html`。
4. 同意覆盖旧的 `index.html` 和 `README.md`，同时添加其余新文件，再提交到 `main` 分支。旧仓库只有这两个文件；本版有多个页面，不能只覆盖首页。
5. Settings → Pages → Build and deployment → Deploy from a branch → `main` + `/(root)` → Save。
6. 等待 GitHub 部署成功，再打开 https://ao-he.github.io/ 。

`.nojekyll` 已包含在包内。它是隐藏文件，Finder 可用 Command+Shift+. 显示；也可以在 GitHub 创建同名空文件。`.gitignore` 不影响网站显示。

官方说明：https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site

GitHub Pages 的个人网址是“用户名.github.io”，不是“用户名.github.com”。仅把仓库起名为 `aohe.github.io` 不会让 ao-he 账号取得这个网址。如以后更换账号或使用自己的域名，需要同时更新所有 HTML 的 canonical/og:url/JSON-LD，以及 robots.txt 和 sitemap.xml。

## 2. 启动本地编辑器

电脑需要 Python 3（制作这份网站的电脑已有）。编辑器不需要安装第三方 Python 包。

### macOS

双击 `editor/Start.command`，保持打开的终端窗口运行。它会自动打开浏览器。

如果双击没有运行，在终端进入网站文件夹，执行：

```sh
python3 editor/server.py
```

编辑器地址：http://127.0.0.1:8766/editor/

如果提示端口占用，可以使用现有编辑器，或运行 `python3 editor/server.py --port 8767`。

### Windows / Linux

在网站文件夹打开终端，运行 `python editor/server.py` 或 `python3 editor/server.py`。关闭服务终端后，本地编辑器停止。

不要直接双击 `editor/ui.html`；它必须由本地 Python 服务打开。

## 3. 在 UI 里修改

- **切换页面**：左边选择首页、研究、论文、关于我或联系。
- **修改文字**：点击预览文字，在右侧改字并点“应用文字”；也可以双击正文或标题，在页面里直接编辑。
- **含链接的段落**：双击预览直接改，保留其中的链接格式。右侧纯文字输入会禁用，避免误删原链接。
- **修改链接**：点击页面里的链接，右侧输入新的 URL，点“应用链接”。邮件地址用 `mailto:邮箱`，文件可用 `cv.pdf`。
- **增删论文、TA、学历、技能**：选中条目中的文字，使用复制、删除、上移或下移。复制后修改标题、日期、链接等内容。
- **Research 关键词**：选中结果条目，在右侧修改对应的关键词代码。当前支持 vision、ml、sensing、transport、forecasting、seismic、sustainability。
- **头像**：左侧上传 PNG/JPG/WebP，会切换到首页并更新头像预览；然后保存首页。圆形裁剪样式会保留。
- **CV**：上传 PDF 后立即覆盖 `cv.pdf`，并备份旧 PDF，无需再点击页面保存。
- **搜索信息**：右侧修改页面标题和摘要，点应用，再保存。身份标识、网址和 JSON-LD 的详细字段仍需修改源码或请 Codex 调整。
- **查看不同宽度**：电脑、平板、手机按钮可调整预览宽度；外层窗口太小时预览最大不会超过当前空间。
- **保存**：点右上“保存此页”。各页单独保存。修改文件与其他程序冲突时会阻止覆盖，避免丢失内容。
- **恢复**：保存前会自动备份；历史备份可以恢复。备份放在网站文件夹旁边的隐藏文件夹 `.ao-he.github.io-editor-backups`，不在网站内，不要上传它。

编辑器预览禁用了网站脚本，保证编辑状态干净。研究关键词筛选等真实交互请点击“打开本地页面”检查。

Research 和 Publications 是两个独立页面，同一篇论文出现在两处，修改时请同步检查两页。导航与页脚也是各页独立的内容。此编辑器主要用于内容维护，不是自由拖拽排版工具；大范围布局调整仍交给 CSS 或 Codex。

## 4. 修改后如何上线

**本地保存不会自动更新 GitHub。**

简单方式：在 GitHub 仓库的 Upload files 中上传修改后的文件并提交。改了文字上传对应 HTML；换了头像还要上传新增的 assets 图片；换了简历上传 cv.pdf。也可以使用 GitHub Desktop 管理这个文件夹，提交并 Push。

编辑器只在本机运行，GitHub Pages 不执行 Python。即使把 editor 文件夹放在仓库里，它也不会变成公开网站上的管理后台，也不会赋予访客写权限。编辑器无 GitHub 密码或 token，不自动推送。

## 5. 文件对应

| 内容 | 文件 |
|---|---|
| 首页、头像与个人简介 | index.html |
| 项目、关键词与相关论文 | research.html |
| 完整论文列表 | publications.html |
| 教育、两段 TA、技能、奖项 | about.html |
| 联系方式、学术主页链接 | contact.html |
| 简历 | cv.pdf |
| 图片 | assets/ |
| 全站配色 | theme.css |
| 社交按钮与图标 | social-icons.css、assets/icons/ |
| 小字号与标题比例 | typography.css |
| 页面布局 | styles.css、welcome.css、contact.css、experience.css |
| 关键词筛选逻辑 | research-topics.js |
| 搜索抓取 | robots.txt、sitemap.xml |
| 本地编辑器 | editor/ |

## 6. 搜索收录

已配置静态内容、标题、摘要、规范网址、人物结构化数据、robots.txt 和 sitemap.xml。网站公开后，可到 Google Search Console 验证网址所有权并提交 sitemap.xml；然后从 ORCID、Google Scholar、LinkedIn 等个人主页链接到网站。收录与排名由搜索引擎决定，不保证立即出现。

Google 说明：https://developers.google.com/search/docs/fundamentals/seo-starter-guide

## 已检查

网页内部文件链接、五页标题和元数据、编辑器 JS 语法、Python 语法；隔离测试了保存、冲突保护、备份、恢复、上传校验和路径限制；浏览器实测文字选择、修改、撤销、保存。没有对所有布局和上传交互进行穷尽测试。

图标沿用旧版使用的 Font Awesome，以本地 SVG 提供；许可证及署名保存在 assets/icons/LICENSE.txt 和 SVG 文件中。
