# 开源神器库 · 任推邦夸克网盘 SEO 全自动推广系统（方案 A）

一套**零服务器成本、全合规、每天自动更新**的垂直开源软件资源站系统：
- 每天北京时间 09:00 由 **GitHub Actions** 自动触发；
- 自动从精选种子库 / GitHub 高星桌面开源工具采集最新版本与安装包信息；
- 调用任意 OpenAI 兼容大模型（DeepSeek / 火山方舟豆包 / 硅基流动 / OpenAI 等）撰写高质量中文 SEO 教程；
- 自动挂载你的**夸克网盘单品链接或分类合集兜底链接**（统一在 `data/quark_links.yaml` 管理，改一处全站 20 秒生效）；
- 自动生成带 **JSON-LD 结构化数据、Sitemap、RSS、站内实时搜索** 的静态站，部署到 GitHub Pages 或 Cloudflare Pages，并自动推送 Bing/IndexNow 与百度收录。

---

## 目录结构

```text
quark-oss-hub/
├── config.yaml                    # 站点名称、域名、分类、公众号承接、每日篇数
├── data/
│   ├── quark_links.yaml           # ★ 核心变现表：夸克分类总包兜底 + 单品专属链接/口令
│   ├── seed_repos.yaml            # 精选开源软件种子库 + GitHub 自动发现关键词
│   ├── registry.json              # 已发布记录去重表（程序自动维护）
│   └── pending_pack.md            # 待上传夸克单品链接清单（程序自动生成）
├── content/tools/*.md             # 所有软件教程文章（Markdown + YAML Frontmatter）
├── scripts/
│   ├── fetch_tools.py             # GitHub 开源工具与 Release 安装包采集
│   ├── generate_article.py        # LLM SEO 教程写作（含离线模板兜底）
│   ├── build_site.py              # 静态站构建 + Sitemap/RSS/搜索索引/待打包清单
│   ├── submit_seo.py              # IndexNow (Bing) & 百度收录自动推送
│   └── run_daily.py               # 每日流水线总控入口
├── templates/ & static/           # SEO 响应式前端模板（含夸克一键复制转化卡片）
└── .github/workflows/
    ├── daily-publish.yml          # 每天定时全自动采集 -> 写作 -> 提交 -> 部署
    └── deploy-only.yml            # 每次修改 quark_links.yaml 后自动秒级重部署
```

---

## 10 分钟上线全流程

### 第 1 步：把任推邦的夸克链接填入 `data/quark_links.yaml`
1. 在任推邦申请通过「夸克网盘拉新」推广权限。
2. 先在你的夸克网盘建好 **4 个分类合集文件夹**（效率办公 / 影音图像 / 系统与下载 / AI与极客），各自生成任推邦推广链接与口令，填入 `data/quark_links.yaml` 的 `category_packs` 下。
   > 只要填好这 4 个分类总包，以后每天全自动新写的任何开源工具文章，都会**自动带上对应分类的夸克合集链接**，实现真正的零断层自动变现！
3. 再把首批 4 款热门软件（LocalSend / Umi-OCR / RustDesk / LosslessCut）的官方原版安装包上传到夸克网盘，填入 `tools` 下替换 `REPLACE_*`。

### 第 2 步：修改站点域名配置 `config.yaml`
将 `site.base_url` 修改为你的实际访问地址：
- 用 GitHub Pages：`https://<你的GitHub用户名>.github.io/<仓库名>`
- 用 Cloudflare Pages 绑定自定义域名（**强烈推荐，国内访问速度和百度/Bing 收录友好度远高于 github.io**）：`https://你的域名.com`

### 第 3 步：推送到 GitHub 并配置 Secrets
1. 在 GitHub 新建一个公开仓库（如 `quark-oss-hub`），将本项目推送上去。
2. 在 GitHub 仓库 → **Settings → Pages → Source** 选择 **`GitHub Actions`**。
3. 在 GitHub 仓库 → **Settings → Secrets and variables → Actions** 添加以下密钥：
   - `LLM_BASE_URL`：大模型 API 地址（例如 DeepSeek 填 `https://api.deepseek.com/v1`）
   - `LLM_API_KEY`：你的 API Key
   - `LLM_MODEL`：模型名称（例如 `deepseek-chat`）
   - `INDEXNOW_KEY`（可选）：任意 32 位随机字母数字，用于秒推 Bing 收录
   - `BAIDU_PUSH_URL`（可选）：百度搜索资源平台的普通收录推送地址
4. 进入仓库 **Actions → Daily Auto Publish & Deploy → Run workflow**，点击即可立即测试一次完整全自动发布！

### 第 4 步：强烈建议接入 Cloudflare Pages（免费加速 + 独立域名）
1. 注册 Cloudflare 免费账号，购买一个便宜的独立域名（约 30~60 元/年）。
2. 在 Cloudflare Pages 中直接关联你的 GitHub 仓库：
   - Build command：`pip install -r requirements.txt && python scripts/run_daily.py --build-only --skip-seo`
   - Build output directory：`dist`
3. 以后每天 GitHub Actions 自动写入新文章并 push 后，Cloudflare Pages 会自动在 30 秒内完成全球 CDN 同步部署。

---

## 本地开发与调试命令

```bash
# 1. 创建虚拟环境并安装依赖
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

# 2. 仅重新构建静态站（修改 quark_links.yaml 或模板后用）
.venv/bin/python scripts/run_daily.py --build-only --skip-seo

# 3. 本地离线演练生成 1 篇新文章（不消耗 LLM Token）
.venv/bin/python scripts/run_daily.py --limit 1 --offline --skip-seo

# 4. 本地预览生成的站点
.venv/bin/python -m http.server 8000 -d dist
# 浏览器打开 http://localhost:8000
```

## 日常极简运营建议（每周仅需 15 分钟）
1. **看数据与待办**：每周打开 `data/pending_pack.md`，看看本周自动新增了哪些高星开源工具。
2. **高转化单品升级**：把搜索流量高、下载需求大的工具，从清单里的官方 Release 直链下载原版安装包传到夸克网盘，把单品推广链接填进 `data/quark_links.yaml` 并推送，转化率通常会比分类总包提升 2~3 倍。
3. **绝对守住底线**：只收开源免费软件和官方原版安装包，不碰破解/盗版软件，站点的 SEO 权重才会像滚雪球一样越做越值钱。
