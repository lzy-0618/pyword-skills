# 📄 PyWord

基于 Python + `python-docx` 的 Word `.docx` 自动化处理技能（Skill），覆盖文档创建、排版、样式、目录、表格、图片、公式、交叉引用、审阅、提取与验证等完整工作流。

## 🚀 快速开始

```bash
pip install -r requirements.txt
```

依赖：
- `python-docx >= 1.1.2`
- `lxml >= 5.2.0`

## ✨ 核心能力

| 领域 | 说明 |
|------|------|
| 📝 文档创建与模板 | 新建文档、模板克隆、占位符替换、模板注入 |
| ✏️ 内容编辑 | 段落/标题插入、删除、分页符、分节符 |
| 🎨 格式与样式 | 字体、段落格式、边框、自定义样式系统、样式预设 |
| 🔢 标题与编号 | 多级标题自动编号（1 / 1.1 / 1.1.1）、列表 |
| 📑 目录 | 中文目录、英文目录、图目录、表目录 |
| 📊 表格 | 表格创建、三线表、内容控件 |
| 🖼️ 图片与公式 | 图片插入与题注、OMML 公式与编号 |
| 🔗 书签与交叉引用 | 书签、SEQ 域、REF 域、PAGEREF 域 |
| 📋 页眉页脚 | 页眉页脚设置、奇偶页不同、多节控制 |
| 📐 页面布局 | 纸张大小、页边距、页面方向、分节 |
| 🔍 文本处理 | 查找替换、中英文标点规范化 |
| 🔒 审阅与保护 | 修订接受/拒绝、批注读写、文档加密、编辑限制 |
| 📤 提取与解析 | 正文提取、结构解析、表格/图片提取、审阅内容提取 |
| 📈 统计与诊断 | 字数统计、引用年份统计、文档属性/统计信息查看 |
| ✅ 验证 | 文档结构验证、批注/修订完整性检查、XML 元素顺序修复 |

## 📁 目录结构

```text
pyword/
├── 📄 SKILL.md                 # Skill 定义与工作流规范
├── 📄 README.md
├── 📦 requirements.txt
├── 🤖 agents/                  # Agent 配置
├── 📚 references/              # 参考文档
│   ├── 📖 guide/               # 使用指南与快速索引
│   ├── 📇 catalog/             # 能力、模块、脚本目录
│   ├── 🔧 openxml/             # OpenXML 命名空间、元素顺序、单位等
│   ├── 🧪 validation/          # 验证流程与故障排除
│   └── 💡 solutions/           # 常见错误与解决方案
└── 🐍 scripts/                 # Python 脚本（按功能分类）
    ├── 📑 catalogs/            # 目录生成
    ├── 🔗 citations/           # 交叉引用与参考文献
    ├── 🔬 diagnostics/         # 诊断与预览
    ├── 📝 document/            # 文档创建
    ├── 🧮 equations/           # 公式
    ├── 📤 extraction/          # 内容提取
    ├── 🎨 formatting/          # 格式设置
    ├── 📋 headers_footers/     # 页眉页脚
    ├── 🔢 headings/            # 标题与编号
    ├── 🛠️ helpers/             # 辅助模块
    ├── 📐 layout/              # 页面布局
    ├── 📃 lists/               # 列表
    ├── 🖼️ media/               # 图片媒体
    ├── 🔒 review/              # 审阅与保护
    ├── 📈 statistics/          # 统计信息
    ├── 🎨 styles/              # 样式系统
    ├── 📊 tables/              # 表格
    ├── 📋 templates/           # 模板
    ├── 🔍 text/                # 文本处理
    └── ✅ validate/            # 文档验证
```

## 🔄 工作流

1. 🔍 **Grill Me** — 澄清需求，理解意图
2. 📋 **To Tasks** — 拆解任务，排序规划
3. 🐍 **Implement With Scripts** — 基于内置脚本实现
4. ✅ **Verify Or Rework** — 验证变更，必要时返工

详见 [SKILL.md](SKILL.md)。

## ⚙️ 自定义

在 `references/Expert.md` 中写入项目规范、模板偏好、格式约束等自定义背景知识，Skill 执行时会优先参考。

## 📜 License

MIT
