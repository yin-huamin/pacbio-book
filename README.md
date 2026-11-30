# PacBio 学习手册

从测序原理写到甲基化分析的中文技术手册，共 12 章，附术语表与常见问题。

- 框架：Astro 5（静态输出），搜索：Pagefind
- 线上地址：https://yin-huamin.github.io/pacbio-book/
- 个人主页：https://yin-huamin.github.io/

## 开发

```bash
npm install
npm run dev      # http://127.0.0.1:4321/pacbio-book/
npm run build    # 生成 dist/ 并建立 Pagefind 索引
npm run preview  # 预览构建产物（搜索可用）
```

## 内容

**内容源就是这个仓库的 `src/content/book/`，直接改。**

- 章节 Markdown：`src/content/book/*.md`（`intro.md`、`ch01.md`…`ch12.md`、`appendix.md`）
- 配图：`public/figures/`，正文里写 `/pacbio-book/figures/<文件名>`（注意带 `/pacbio-book/` 前缀）
- 每篇 front matter 四个字段：`order`（侧栏顺序，也决定上一页/下一页）、`label`（如「第 1 章」）、`name`（章名）、`updated`（章节页显示的「最后修改」日期）
- 正文从 `##` 开始，**不要写 `#` 一级标题**（大标题来自 front matter，重复会出现两个标题）
- 新增章节：复制一份改文件名，给一个不重复的 `order`（导读 0、第 1–12 章 1–12、附录 13），会自动出现在侧栏和上下章里
- 改完 `git add -A && git commit -m "..." && git push origin main`，GitHub Actions 自动部署

`tools/build-content.py` 是**一次性迁移脚本**（2026-11-29 把主站 `03_blog/` 的旧稿转成初版章节用的），保留作历史记录，**不要再运行**——它会整体覆盖 `src/content/book/` 和 `public/figures/`，手改的内容会丢。

## 部署

推送到 `main` 触发 GitHub Actions；仓库 Settings → Pages 的 Source 需设为 **GitHub Actions**。
站点部署在子路径 `/pacbio-book/`，对应 `astro.config.mjs` 里的 `base`。
