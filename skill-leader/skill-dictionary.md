# Skill Leader 技能词典 (Enhanced v5.0)

> 增强版技能词典，融合 GitHub 精华设计。19 大分类，72+ Skills。
> 支持语义匹配、优先级标注、互斥关系表。
> 供 Skill Leader 匹配时参考。

---

## 🎯 意图类型索引

| 意图类型 | 说明 | 对应 Skills |
|---------|------|-------------|
| **生成** | 创建新内容（图片/文章/PPT）| image-gen, blog-post-writer, slide-deck |
| **处理** | 转换/编辑现有内容 | pdf, docx, xlsx, pptx, deepl |
| **分析** | 数据/内容/竞品/股票分析 | data-analysis, pm-analytics, competitor-deconstructor, stock-analysis |
| **搜索** | 信息检索与抓取 | web-access, url-to-markdown, feishu-doc-reader |
| **设计** | UI/视觉设计 | frontend-design, canvas-design, cover-image |
| **开发** | 代码编写与测试 | codebase-analysis, webapp-testing, security-audit |
| **翻译** | 文本翻译 | deepl |
| **集成** | 对接外部平台 | feishu-bitable, google-ads, google-analytics |
| **投资** | 股票/金融分析 | stock-analysis |

---

## 📁 分类技能词典

### 1. 🎨 图像与视觉 (Image & Visual)
| Skill | 触发词 | 适用场景 | 优先级 |
|-------|--------|---------|:------:|
| **baoyu-image-gen** | 画图, 生成图片, AI作画, 帮我画, 画一个, 生成一张图, 画张图 | 通用多模型图像生成 | ⭐⭐⭐ |
| **baoyu-cover-image** | 封面图, cover, 文章封面, 公众号封面, 博客封面 | 16:9/1:1 文章封面 | ⭐⭐⭐ |
| **baoyu-infographic** | 信息图, 可视化 | 专业数据信息图表 | ⭐⭐ |
| **baoyu-xhs-images** | 小红书, 种草图, 发小红书, 发XHS, 种草文案配图 | XHS 风格系列图文 | ⭐⭐ |
| **baoyu-comic** | 漫画, 条漫 | 多格教育/知识漫画 | ⭐⭐ |
| **baoyu-article-illustrator** | 文章配图, 插图 | 为长文自动插入配图 | ⭐ |
| **canvas-design** | 海报设计, 视觉设计 | UI/海报视觉设计稿 | ⭐⭐ |
| **gemini-image** | Gemini画图 | Gemini 文生图/图生图 | ⭐⭐ |

### 2. 📝 内容与文档 (Content & Docs)
| Skill | 触发词 | 适用场景 | 优先级 |
|-------|--------|---------|:------:|
| **blog-post-writer** | 写文章, 博客, 写作, 帮我写, 写一篇, 写个文章 | 零散想法转文章 | ⭐⭐⭐ |
| **baoyu-slide-deck** | PPT, 幻灯片, 演示, 做个PPT, 做演示, 做幻灯片 | 从零生成 PPT | ⭐⭐⭐ |
| **baoyu-format-markdown** | 排版, 美化文章 | MD/纯文本格式化 | ⭐⭐ |
| **baoyu-markdown-to-html** | 转HTML, 公众号排版 | MD 转微信公众号 | ⭐⭐ |
| **pdf** | PDF, 提取文本, 翻译PDF | PDF 读取/合并/提取/**保留格式翻译** | ⭐⭐⭐ |
| **docx** | Word, 写报告 | Word 文档创建/编辑 | ⭐⭐ |
| **xlsx** | Excel, 表格, 数据表 | Excel/CSV 数据处理 | ⭐⭐ |
| **pptx** | PPT deck | 读取/编辑现有 .pptx | ⭐⭐ |
| **feishu-doc-reader** | 飞书云文档 | 读取飞书文档 | ⭐⭐ |

### 3. 🎬 多媒体与工具 (Media & Tools)
| Skill | 触发词 | 适用场景 | 优先级 |
|-------|--------|---------|:------:|
| **deepl** | 翻译, 多语言翻译, 翻译一下, 帮我翻译, 英译中, 中译英, 日译中, 德译中 | **多语言/文件翻译** | ⭐⭐⭐ |
| **ffmpeg-usage** | FFmpeg, 视频转换, 音频提取 | 音视频剪辑/转换 | ⭐⭐ |
| **ppocrv5** | OCR, 提取文字, 图片转文字 | 图片/PDF 文字提取 | ⭐⭐ |
| **baoyu-compress-image** | 压缩图片, 转WebP | 智能压缩图片 | ⭐ |
| **remotion-video** | 代码写视频 | React 代码生成视频 | ⭐ |
| **slack-gif-creator** | GIF, 表情包 | Slack 动图制作 | ⭐ |

### 4. 🌐 网页与社交 (Web & Social)
| Skill | 触发词 | 适用场景 | 优先级 |
|-------|--------|---------|:------:|
| **web-access** | 网页访问, 抓取, 搜索 | 通用网页访问与搜索 | ⭐⭐⭐ |
| **baoyu-url-to-markdown** | 保存网页, 转MD | 任意网页转 Markdown | ⭐⭐ |
| **baoyu-post-to-x** | 发推, Twitter, X | 发布内容到 X | ⭐⭐ |
| **baoyu-post-to-wechat** | 发公众号 | 发布到微信公众号 | ⭐⭐ |
| **baoyu-danger-x-to-markdown** | 抓取推文 | X 帖子转 Markdown | ⭐ |

### 5. 📊 数据与产品 (Data & PM)
| Skill | 触发词 | 适用场景 | 优先级 |
|-------|--------|---------|:------:|
| **data-analysis** | 数据分析, 画图表, 分析一下, 分析这个数据, 做个图表, 数据可视化 | 全链路数据分析/可视化 | ⭐⭐⭐ |
| **pm-analytics** | 产品分析, PM数据 | PM 数据分析 | ⭐⭐ |
| **pm-prd-writer** | PRD, 需求文档 | 撰写产品需求文档 | ⭐⭐ |
| **pm-competitor-deconstructor** | 竞品分析 | 深度竞品解构 | ⭐⭐ |
| **pm-postmortem-writer** | 项目复盘 | 撰写复盘报告 | ⭐⭐ |

### 6. 💻 开发与测试 (Dev & Test)
| Skill | 触发词 | 适用场景 | 优先级 |
|-------|--------|---------|:------:|
| **frontend-design** | 前端开发, UI组件 | 生产级前端 UI | ⭐⭐⭐ |
| **web-artifacts-builder** | 复杂组件 | React/Tailwind 交互组件 | ⭐⭐ |
| **webapp-testing** | E2E测试, Playwright | Web 自动化测试 | ⭐⭐ |
| **codebase-analysis** | 代码分析, 架构 | 代码库结构审查 | ⭐⭐ |
| **security-audit** | 安全审计, 漏洞 | 代码漏洞扫描 | ⭐⭐ |
| **dependency-sync** | 依赖同步, 安装 | 自动安装缺失依赖 | ⭐ |
| **test-scaffolding** | 测试脚手架 | 自动生成测试代码 | ⭐ |

### 7. 🤖 Agent 与自动化 (Agent & Automation)
| Skill | 触发词 | 适用场景 | 优先级 |
|-------|--------|---------|:------:|
| **skill-creator** | 创建技能, 新skill | 创建/更新 Agent Skill | ⭐⭐⭐ |
| **darwin-skill** | 优化skill | 评估并优化现有 Skill | ⭐⭐ |
| **mcp-builder** | MCP服务器 | 构建 MCP 协议服务 | ⭐⭐ |
| **workflow-automator** | 工作流, CI/CD | 自动化编排与 Git Hooks | ⭐⭐ |
| **self-improving-agent** | 自我进化, 学习 | Agent 经验学习与记忆 | ⭐⭐ |
| **agent-browser** | 浏览器操作, 自动化 | AI 浏览器代理 | ⭐⭐ |

### 8. 🏢 企业与广告 (Enterprise & Ads)
| Skill | 触发词 | 适用场景 | 优先级 |
|-------|--------|---------|:------:|
| **feishu-bitable** | 飞书表格, 多维表格 | 飞书多维表格操作 | ⭐⭐ |
| **feishu-doc-reader** | 飞书文档 | 读取飞书云文档 | ⭐⭐ |
| **google-ads-open-cli** | Google广告 | Google Ads 管理 | ⭐⭐ |
| **google-analytics-cli** | GA分析 | GA4 流量分析 | ⭐⭐ |
| **google-search-console-cli** | 搜索控制台, SEO | GSC SEO 数据分析 | ⭐⭐ |

### 9. 📅 规划与助手 (Planning & Assistant)
| Skill | 触发词 | 适用场景 | 优先级 |
|-------|--------|---------|:------:|
| **daily-review** | 每日复盘, 日回顾 | 每日工作回顾 | ⭐⭐⭐ |
| **deep-review** | 深度复盘, 周复盘 | 长线工作分析 | ⭐⭐ |
| **long-term-plan** | 长期计划, 项目规划 | 项目规划与里程碑 | ⭐⭐ |
| **project-init** | 建新项目, 初始化 | 项目初始化引导 | ⭐⭐ |
| **internal-comms** | 内部通知, 周报 | 内部通讯撰写 | ⭐⭐ |
| **meeting-insights-analyzer** | 会议分析 | 会议记录洞察 | ⭐⭐ |
| **nuwa-skill** | 人物蒸馏, 思维框架 | 人物思维框架提取 | ⭐⭐ |
| **theme-factory** | 主题配色, 配色方案 | 为工件生成主题方案 | ⭐ |

### 10. 🔍 检索与发现 (Discovery)
| Skill | 触发词 | 适用场景 | 优先级 |
|-------|--------|---------|:------:|
| **find-skills** | 找skill, 搜索skill | 全局搜索本地 Skills | ⭐⭐⭐ |
| **model-discovery** | 模型发现, AI模型 | 探索可用 AI 模型 | ⭐⭐ |
| **spec-discovery** | 规范发现 | 查找技术规范/SOP | ⭐⭐ |

### 11. 🌐 浏览器操作 (Browser)
| Skill | 触发词 | 适用场景 | 优先级 |
|-------|--------|---------|:------:|
| **agent-browser** | 浏览器控制, 操作网页 | AI 代理控制浏览器 | ⭐⭐⭐ |
| **use-my-browser** | 使用我的浏览器 | 调用本地浏览器 | ⭐⭐ |
| **chrome-devtools-debugging** | Chrome调试 | DevTools 调试 | ⭐⭐ |
| **browser-discovery** | 浏览器发现 | 查找浏览器信息 | ⭐⭐ |

### 12. 💰 股票与金融 (Stock & Finance) **[NEW]**
| Skill | 触发词 | 适用场景 | 优先级 |
|-------|--------|---------|:------:|
| **stock-analysis** | 股票分析, 分析股票, 选股, 帮我看看股票, 这股票怎么样, 股票推荐 | **多智能体股票分析**（技术/基本面/情绪/估值）| ⭐⭐⭐ |

### 13. 🎭 女娲系列 (Nuwa Series)
| Skill | 触发词 | 适用场景 | 优先级 |
|-------|--------|---------|:------:|
| **nuwa-skill** | 女娲, 人物蒸馏 | 提取人物思维框架 | ⭐⭐⭐ |
| **huashu-nuwa** | 花舒女娲 | 女娲系列扩展 | ⭐⭐ |

---

## 🔄 互斥关系表

当以下场景有多个候选时，优先选择标注为 ⭐⭐⭐ 的：

| 场景 | 首选 | 备选 | 说明 |
|------|------|------|------|
| 生成图片 | baoyu-image-gen | baoyu-cover-image | 通用图选前者，封面选后者 |
| PPT制作 | baoyu-slide-deck | pptx | 从零生成选前者，编辑现有选后者 |
| 翻译 | deepl | claude-skills-zh-cn | 通用翻译选前者 |
| 创建skill | skill-creator | darwin-skill | 新建选前者，优化选后者 |
| 股票分析 | stock-analysis | data-analysis | 专业分析选前者，通用数据分析选后者 |

---

## 📈 特殊功能标记

| 功能 | Skill | 说明 |
|------|-------|------|
| **保留格式翻译** | pdf | PDFMathTranslate 技术，完整保留排版 |
| **文件翻译** | deepl | 支持 PDF/DOCX/PPTX 直接翻译 |
| **多语言支持** | deepl | 中/英/日/德/法/韩/俄互译 |
| **多智能体分析** | stock-analysis | 13个专业 subagent 协同 |
| **渐进式加载** | skill-leader | Search-First 搜索优先 |

---

## 📝 使用说明

Skill Leader 在匹配时会：
1. 识别用户意图类型（生成/处理/分析/搜索等）
2. 在对应分类中查找触发词
3. 综合优先级和互斥关系给出推荐
4. 精准匹配（60%）+ 模糊匹配（40%）加权融合
5. 用户确认后执行

如遇未覆盖场景，请反馈给 Skill Leader 进行词典更新。

---

## 🕐 更新日志

| 版本 | 日期 | 更新内容 |
|------|------|---------|
| v1.0 | 2026-05-17 | 初始版本，12分类40+Skills |
| v2.0 | 2026-05-17 | 补充遗漏 Skills |
| v3.0 | 2026-05-17 | 融合 GitHub 精华设计 |
| v4.0 | 2026-05-17 | 增加优先级标注和互斥关系表 |
| v5.0 | 2026-05-17 | 增加股票分析技能，新增3大分类，总计19分类72+Skills |
| v5.1 | 2026-05-23 | Week 1 扩展触发词覆盖，新增"帮我做"、"做个xxx"等常见场景 |
