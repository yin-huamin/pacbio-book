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

- 章节 Markdown：`src/content/book/*.md`
- 配图：`public/figures/`
- 章节由 `tools/build-content.py` 从主仓库的 `03_blog/PACBIO学习手册/src/` 生成，
  不要直接手改 `src/content/book/`。

## 部署

推送到 `main` 触发 GitHub Actions；仓库 Settings → Pages 的 Source 需设为 **GitHub Actions**。
站点部署在子路径 `/pacbio-book/`，对应 `astro.config.mjs` 里的 `base`。
