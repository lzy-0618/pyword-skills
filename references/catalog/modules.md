---
# 辅助模块索引

## 模块功能与调用关系

| 模块文件 | 主要功能 | 被调用场景 |
|---------|---------|-----------|
| `scripts/helpers/docx_bookmarks.py` | 书签插入与管理 | 交叉引用、目录生成 |
| `scripts/helpers/docx_captions.py` | 图题/表题/SEQ题注 | scripts/catalogs/insert_figure_table_catalogs.py, scripts/media/insert_images_with_captions.py, scripts/citations/insert_reference_list.py |
| `scripts/helpers/docx_fields.py` | 目录域/REF/PAGEREF/SEQ | scripts/catalogs/, scripts/citations/ |
| `scripts/helpers/docx_math.py` | OMML公式创建 | scripts/equations/ |
| `scripts/helpers/docx_numbering.py` | 编号定义与多级编号 | scripts/document/insert_basic_headings_with_numbering.py, scripts/headings/, scripts/lists/ |
| `scripts/helpers/docx_styles.py` | 样式创建与管理 | scripts/styles/, scripts/headings/ |
| `scripts/helpers/docx_tables.py` | 表格边框/三线表 | scripts/tables/ |
| `scripts/helpers/docx_textops.py` | 文本遍历与替换 | scripts/text/, scripts/templates/replace_template_placeholders.py |
| `scripts/helpers/format_presets.py` | 字号/字体/对齐预设 | scripts/formatting/, scripts/styles/ |
| `scripts/helpers/style_presets.py` | 论文样式/编号规则 | scripts/styles/, scripts/headings/ |
| `scripts/helpers/docx_enhance_presets.py` | 扩展样式/标点规则 | scripts/text/ |
| `scripts/helpers/docx_format_helpers.py` | 格式设置辅助函数 | scripts/formatting/, scripts/styles/ |
| `scripts/helpers/docx_title_helpers.py` | 标题识别辅助 | scripts/extraction/, scripts/headings/ |
| `scripts/helpers/docx_review_demo.py` | 审阅示例文档生成 | scripts/review/ |
| `scripts/helpers/docx_crypto.py` | 密码加密/解密 | scripts/review/add_restricted_editing_password.py, scripts/review/add_open_password_encryption.py |
| `scripts/helpers/docx_revisions.py` | 修订生成/接受/拒绝 | scripts/review/accept_or_reject_revisions.py, scripts/review/compare_and_merge_documents.py |
| `scripts/helpers/docx_sections.py` | 页面设置、分节、页码起始、栏数 | scripts/layout/page_setup_module_demo.py, scripts/headers_footers/ |
| `scripts/helpers/docx_headers_footers.py` | 页眉页脚、页码域、首页/奇偶页 | scripts/headers_footers/multisection_headers_footers_demo.py |
| `scripts/helpers/docx_comments.py` | 批注 part、关系、内容类型和锚点 | scripts/review/write_review_comments.py, scripts/review/validate_comments_revisions_integrity.py |

---

# 可抽取函数清单

## 通用能力函数（可直接 import 使用）

| 模块 | 函数名 | 功能描述 | 典型调用场景 |
|-----|-------|---------|-------------|
| `scripts/helpers/format_presets.py` | `resolve_font_size_pt()` | 字号名称转 pt 值 | scripts/formatting/, scripts/styles/ |
| `scripts/helpers/format_presets.py` | `resolve_font_family()` | 字体名称转规范格式 | scripts/formatting/, scripts/styles/ |
| `scripts/helpers/format_presets.py` | `resolve_alignment()` | 对齐方式名称转枚举 | scripts/formatting/, scripts/styles/ |
| `scripts/helpers/docx_bookmarks.py` | `sanitize_bookmark_name()` | 清洗书签名称 | scripts/citations/, scripts/catalogs/ |
| `scripts/helpers/docx_bookmarks.py` | `add_bookmark_to_paragraph()` | 段落级书签插入 | scripts/citations/insert_body_cross_references.py |
| `scripts/helpers/docx_bookmarks.py` | `add_bookmark_around_run()` | 片段级书签插入 | scripts/citations/insert_reference_cross_references.py |
| `scripts/helpers/docx_fields.py` | `add_complex_field()` | 通用域插入 | scripts/catalogs/, scripts/equations/insert_word_equations_with_numbers.py |
| `scripts/helpers/docx_fields.py` | `add_toc_field()` | 插入目录域 | scripts/catalogs/insert_chinese_toc.py, scripts/catalogs/insert_english_toc.py |
| `scripts/helpers/docx_fields.py` | `add_seq_field()` | 插入 SEQ 序号域 | scripts/citations/insert_reference_list.py, scripts/media/insert_images_with_captions.py |
| `scripts/helpers/docx_fields.py` | `add_ref_field()` | 插入 REF 交叉引用域 | scripts/citations/insert_reference_cross_references.py, scripts/citations/insert_body_cross_references.py |
| `scripts/helpers/docx_textops.py` | `iter_all_paragraphs()` | 遍历正文+表格+页眉页脚 | scripts/text/find_replace_full_document.py, scripts/extraction/ |
| `scripts/helpers/docx_textops.py` | `replace_text_in_paragraph()` | 段落内文本替换 | scripts/text/find_replace_full_document.py, scripts/templates/replace_template_placeholders.py |
| `scripts/helpers/docx_textops.py` | `replace_text_everywhere()` | 全文档文本替换 | scripts/text/find_replace_full_document.py |
| `scripts/helpers/docx_format_helpers.py` | `set_run_font()` | 设置字体字号 | scripts/formatting/ |
| `scripts/helpers/docx_format_helpers.py` | `apply_direct_format()` | 应用直接格式（加粗/斜体等） | scripts/formatting/direct_formatting_and_borders_demo.py, scripts/formatting/format_text_fragments.py |
| `scripts/helpers/docx_format_helpers.py` | `apply_line_spacing()` | 设置行距 | scripts/formatting/paragraph_formatting_demo.py |
| `scripts/helpers/docx_format_helpers.py` | `apply_indentation()` | 设置缩进 | scripts/formatting/paragraph_formatting_demo.py |
| `scripts/helpers/docx_format_helpers.py` | `format_text_fragment()` | 片段级格式化 | scripts/formatting/format_text_fragments.py, scripts/text/auto_fix_by_review_rules.py |
| `scripts/helpers/docx_styles.py` | `get_style()` | 获取样式对象 | scripts/styles/ |
| `scripts/helpers/docx_styles.py` | `get_or_add_paragraph_style()` | 获取或创建段落样式 | scripts/styles/ |
| `scripts/helpers/docx_styles.py` | `set_default_style()` | 设置默认正文样式 | scripts/styles/ |
| `scripts/helpers/docx_styles.py` | `prepare_common_styles()` | 批量创建论文常用样式 | scripts/styles/create_thesis_heading_body_styles.py, scripts/styles/style_system_demo.py |
| `scripts/helpers/docx_sections.py` | `apply_page_setup()` | 批量设置纸张、方向和页边距 | scripts/layout/ |
| `scripts/helpers/docx_sections.py` | `set_columns()` | 设置节栏数和栏间距 | scripts/layout/page_setup_module_demo.py |
| `scripts/helpers/docx_sections.py` | `set_page_numbering()` | 设置节页码起始值和格式 | scripts/headers_footers/ |
| `scripts/helpers/docx_headers_footers.py` | `configure_headers_footers()` | 统一配置首页、奇偶页页眉页脚和页码域 | scripts/headers_footers/ |
| `scripts/helpers/docx_headers_footers.py` | `unlink_section_headers_footers()` | 断开多节页眉页脚继承 | scripts/headers_footers/ |
| `scripts/helpers/docx_comments.py` | `ensure_modern_comment_parts()` | 确保现代批注扩展部件和关系 | scripts/review/ |
| `scripts/helpers/docx_comments.py` | `add_comment_to_exact_paragraph()` | 向精确匹配段落写入批注 | scripts/review/write_review_comments.py |

---

# 组合示例

以下示例默认放在 `scripts/<domain>/` 下运行。新脚本复用 helper 前，沿用现有脚本的导入样板：

```python
from pathlib import Path
import sys

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
HELPERS_DIR = SCRIPTS_DIR / "helpers"
for _path in (SCRIPTS_DIR, HELPERS_DIR):
    _path_text = str(_path)
    if _path_text not in sys.path:
        sys.path.insert(0, _path_text)
```

## 示例 1：创建带标题编号的论文文档

**需求**：创建一篇完整的论文文档，包含多级标题、自动编号、目录

**可复用模块**：
```
scripts/helpers/docx_styles.py    → prepare_common_styles() 创建样式体系
scripts/helpers/docx_numbering.py → 创建多级编号定义
scripts/helpers/docx_fields.py    → add_toc_field() 插入目录域
```

**调用顺序**：
```python
from docx import Document
from docx_styles import prepare_common_styles
from docx_fields import add_toc_field

# 1. 创建文档并准备样式
doc = Document()
prepare_common_styles(doc)

# 2. 插入带编号的标题（编号由 Word 样式系统自动处理）

# 3. 插入目录
add_toc_field(doc.add_paragraph())
```

## 示例 2：批量替换文档中的占位符

**需求**：根据模板批量替换文档中的占位符（如 `{{title}}`、`{{author}}`）

**可复用模块**：
```
scripts/helpers/docx_textops.py   → replace_text_everywhere() 全文替换
scripts/helpers/docx_format_helpers.py → set_default_style() 设置默认样式
```

**调用顺序**：
```python
from docx import Document
from docx_textops import replace_text_everywhere
from docx_format_helpers import set_default_style

doc = Document("template.docx")
set_default_style(doc)

replacements = [
    ("{{title}}", "我的论文标题"),
    ("{{author}}", "张三"),
]
replace_text_everywhere(doc, replacements)
doc.save("output.docx")
```

## 示例 3：为图片插入自动编号图题

**需求**：插入图片并添加 "图 1" 这样的自动编号图题

**可复用模块**：
```
scripts/helpers/docx_captions.py  → add_caption_paragraph() 创建图题、插入 SEQ 域并按需添加段落书签
```

**调用顺序**：
```python
from docx import Document
from docx.shared import Inches
from docx_captions import add_caption_paragraph

doc = Document()

# 插入图片
paragraph = doc.add_paragraph()
run = paragraph.add_run()
run.add_picture("image.png", width=Inches(4))

# 创建图题、插入 SEQ 域，并为图题添加书签供交叉引用
caption = add_caption_paragraph(doc, "图", "Figure", "图片说明", "FigureCaption", "fig_1")
```

## 示例 4：提取文档指定章节内容

**需求**：从文档中提取"摘要"章节的文本内容

**可复用模块**：
```
scripts/helpers/docx_title_helpers.py → detect_heading_level() 判断标题级别
scripts/helpers/docx_textops.py       → iter_all_paragraphs() 遍历段落
```

**调用顺序**：
```python
from docx import Document
from docx_textops import iter_all_paragraphs
from docx_title_helpers import detect_heading_level, normalize_text

def extract_section(doc, section_name):
    in_section = False
    content = []
    for p in iter_all_paragraphs(doc):
        text = normalize_text(p.text)
        is_heading = detect_heading_level(text) is not None
        if is_heading and section_name in text:
            in_section = True
            continue
        if in_section and is_heading:
            break
        if in_section:
            content.append(p.text)
    return "\n".join(content)

doc = Document("input.docx")
text = extract_section(doc, "摘要")
```
