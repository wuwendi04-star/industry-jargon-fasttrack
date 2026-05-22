# industry-jargon-fasttrack

行业黑话速通法（Industry Jargon Fast-Track）—— 一个 [OpenCode](https://github.com/opencode-ai/opencode) / Claude Code Skill。

通过精选行业黑话作为搜索线索，逐词深挖后串点成面，让外行快速获得一个行业的全局认知。适合求职跨行、面试新行业、投资调研、商务拓展等场景。

## 效果预览

以「国内新能源汽车行业」为例：

### 可视化简要版 HTML（选项 A）

<p align="center">
<img src="examples/screenshot_hero.png" width="700" alt="可视化版 Hero 区域">
<br><em>Hero 区域：行业核心数据一览</em>
</p>

<p align="center">
<img src="examples/screenshot_panorama.png" width="700" alt="可视化版 产业链全景">
<br><em>串点成面：产业链全景 + 关系网</em>
</p>

### 完整版 HTML / PDF（选项 B）

<p align="center">
<img src="examples/screenshot_pdf_cover.png" width="500" alt="完整版封面">
<br><em>杂志编辑风封面</em>
</p>

<p align="center">
<img src="examples/screenshot_pdf_20words.png" width="500" alt="完整版 20词地图">
<br><em>20 词速查地图</em>
</p>

<p align="center">
<img src="examples/screenshot_pdf_deepdive.png" width="500" alt="完整版 逐词深挖">
<br><em>逐词深挖：故事型 / 对比辨析型 / 场景走读型等不同写法</em>
</p>

> 完整示例文件见 [examples/](./examples/) 目录。

## 核心机制

1. 联网搜索，选出该行业最核心的 **20 个黑话**（专业术语），覆盖基础概念、核心流程、商业模式、利益格局、前沿信号五个维度
2. 根据每个词的特点选择不同写法（故事型 / 场景走读型 / 对比辨析型 / 一剑封喉型）逐词深挖
3. 把 20 个词串成行业全景图——产业链、赚钱逻辑、利益格局、入行指南
4. 输出 10,000-20,000 字的 Markdown 报告，可选生成可视化 HTML 或 PDF

## 报告结构

| 章节 | 内容 |
|------|------|
| 行业一句话 | 一句话说清行业本质 |
| 20 词地图 | 速查总览表 |
| 关键玩家 | 8-12 个核心公司/角色的快速定位 |
| 行业大事记 | 5-8 个里程碑事件的时间轴 |
| 逐词深挖 | 20 个词的弹性篇幅深度解读 |
| 串点成面 | 产业链全景图 + 赚钱逻辑 + 利益格局 + 学习路径 |
| 常见坑/陷阱 | 5-8 个新手最易踩的陷阱 |
| 入行指南 | 启动门槛 + 行动清单 + 判断标准 |
| 速通卡 | 随身版知识卡片 |

## 安装

将 `industry-jargon-fasttrack` 目录复制到你的 OpenCode skills 目录：

```bash
# 方式一：复制到用户级 skills 目录
cp -r industry-jargon-fasttrack ~/.agents/skills/

# 方式二：复制到项目级 skills 目录
cp -r industry-jargon-fasttrack .opencode/skills/
```

## 使用

在 OpenCode / Claude Code 中触发：

```
帮我了解一下半导体行业
快速了解直播电商
帮我搞懂宠物经济行业
```

触发词包括：`帮我了解一下XX行业`、`XX行业速通`、`快速了解XX行业`、`带我看懂XX行业`、`XX行业黑话` 等。

### 输出格式

默认生成 Markdown。完成后会询问是否需要其他格式：

- **选项 A：可视化简要版 HTML** — 手写精美版，内置 Chart.js 图表 + SVG 关系网
- **选项 B：完整版 HTML + PDF** — 脚本自动转换，保留 100% 原文内容

## 目录结构

```
industry-jargon-fasttrack/
├── SKILL.md                  # Skill 主文件（方法论 + 写作规范 + 输出格式）
├── scripts/
│   ├── pdf_generator.py      # Markdown → PDF/HTML 转换脚本（WeasyPrint）
│   └── requirements.txt      # Python 依赖
├── references/
│   └── schema.json           # 数据结构定义
├── examples/                 # 输出示例（新能源汽车行业）
│   ├── *.md / *.html / *.pdf
│   └── screenshot_*.png      # README 用截图
├── README.md
├── LICENSE
└── .gitignore
```

## 依赖

仅 PDF 生成需要：

```bash
pip install -r scripts/requirements.txt
```

## License

MIT License. 详见 [LICENSE](./LICENSE)。
