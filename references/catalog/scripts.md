---
# 功能脚本概览

## 文档创建与基础编辑

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/document/create_jiangjinjiu_document.py` | 创建空白文档，写入《将进酒》全文，设置默认字体格式 |
| `scripts/document/generate_3d_reconstruction_report.py` | 创建结构化报告，按节点递归写入标题和正文 |
| `scripts/document/insert_paragraphs_with_red_revision.py` | 追加段落、在指定位置插入段落、段落内追加文本，并设置红色修订格式 |
| `scripts/document/insert_basic_headings_with_numbering.py` | 插入一级/二级/三级标题，创建编号规则，绑定样式与编号体系 |
| `scripts/document/delete_paragraphs_multiple_ways.py` | 按 id、文本、路径、索引删除段落，输出删除报告 |

---

## 文档内容提取与解析

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/extraction/extract_full_text.py` | 提取正文纯文本，识别段落样式和标题路径，输出 JSON |
| `scripts/extraction/parse_document_structure.py` | 识别标题层级，构建文档结构树，输出结构树和扁平清单 |
| `scripts/extraction/extract_abstract_with_rules.py` | 按关键字、正则、标题路径提取摘要等多种规则 |
| `scripts/extraction/diagnose_and_normalize_headings.py` | 诊断标题级别、编号连续性、格式符合性，输出诊断报告 |
| `scripts/extraction/read_tables_with_captions.py` | 读取表格内容，绑定表题，输出 JSON/CSV |
| `scripts/extraction/extract_images_and_manifest.py` | 提取 media 图片，统计格式和引用位置，输出清单 |
| `scripts/extraction/extract_review_content.py` | 提取批注、修订等审阅内容，输出 JSON/CSV |

---

## 文档统计分析

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/statistics/inspect_document_properties.py` | 读取核心属性、扩展属性、自定义属性和文件系统属性 |
| `scripts/statistics/inspect_document_statistics.py` | 统计页数、字数、字符数、段落数和各类元素数量 |
| `scripts/statistics/count_words_in_section.py` | 按标题定位章节，统计中英文数字字符数 |
| `scripts/statistics/count_reference_years.py` | 识别参考文献区段，提取年份，统计各年份数量 |
| `scripts/statistics/count_recent_cn_en_references.py` | 过滤近五年文献，识别语言类型，统计中英文数量 |

---

## 模板与副本管理

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/templates/create_document_copy.py` | 复制现有文档生成独立副本 |
| `scripts/templates/create_and_clone_template.py` | 创建带占位符的模板，克隆生成新文档 |
| `scripts/templates/inject_template_capabilities.py` | 向现有文档注入样式体系、页面设置等模板能力 |
| `scripts/templates/normalize_content_with_template.py` | 识别标题和正文，按模板样式批量规范化格式 |
| `scripts/templates/replace_template_placeholders.py` | 批量替换正文、表格、页眉页脚中的占位符 |

---

## 格式与样式基础

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/formatting/paragraph_formatting_demo.py` | 演示对齐方式、行距模式、缩进、段前段后等 |
| `scripts/formatting/font_size_family_demo.py` | 演示中英文字体组合、各类字号效果 |
| `scripts/formatting/direct_formatting_and_borders_demo.py` | 演示加粗/斜体/下划线、字符边框、段落边框 |
| `scripts/formatting/format_text_fragments.py` | 对目标文本片段单独设置格式，保持其他部分不变 |
| `scripts/formatting/comprehensive_formatting_demo.py` | 综合展示字体、段落、边框和片段格式化能力 |

---

## 样式系统构建

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/styles/create_custom_paragraph_styles.py` | 创建正文样式和多种自定义段落样式 |
| `scripts/styles/create_thesis_heading_body_styles.py` | 创建论文常用样式体系，设置大纲级别等 |
| `scripts/styles/insert_paragraphs_by_style.py` | 按样式名称直接插入各类段落 |
| `scripts/styles/auto_format_existing_paragraphs.py` | 按正则规则识别标题和正文，批量应用样式 |
| `scripts/styles/bind_heading_numbering_to_styles.py` | 将编号规则绑定到标题样式，实现自动编号 |
| `scripts/styles/style_system_demo.py` | 综合展示样式体系、编号绑定和多级标题 |

---

## 标题与多级编号

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/headings/insert_multilevel_heading_structure.py` | 插入一级到六级标题及其正文内容 |
| `scripts/headings/auto_number_multilevel_headings.py` | 创建多级编号规则，插入带自动编号的标题 |
| `scripts/headings/normalize_multilevel_heading_format.py` | 识别并规范化各级标题格式 |

---

## 页面设置

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/layout/insert_page_break.py` | 在指定位置插入分页符 |
| `scripts/layout/insert_section_break.py` | 插入连续分节符和下一页分节符 |
| `scripts/layout/set_page_margins.py` | 设置上下左右页边距 |
| `scripts/layout/set_a4_paper_size.py` | 设置 A4 纸张尺寸 |
| `scripts/layout/set_page_orientation.py` | 设置横向或纵向页面 |
| `scripts/layout/page_setup_module_demo.py` | 复用 `scripts/helpers/docx_sections.py` 统一设置纸张、方向、页边距、栏数和页码起始 |

---

## 页眉页脚与页码

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/headers_footers/set_odd_even_headers_footers.py` | 设置奇偶页不同的页眉页脚 |
| `scripts/headers_footers/format_headers_footers.py` | 设置首页不同、页眉页脚格式和页码域 |
| `scripts/headers_footers/multisection_headers_footers_demo.py` | 复用 `scripts/helpers/docx_headers_footers.py` 配置首页/奇偶页页眉页脚和页码域 |

---

## 目录

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/catalogs/insert_chinese_toc.py` | 插入中文目录域，按标题级别生成目录 |
| `scripts/catalogs/insert_english_toc.py` | 插入英文目录域 |
| `scripts/catalogs/format_toc_styles.py` | 设置 TOC1/TOC2/TOC3 等目录样式 |
| `scripts/catalogs/insert_figure_table_catalogs.py` | 插入图目录和表目录域 |

---

## 项目符号与编号列表

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/lists/create_bulleted_numbered_lists.py` | 创建项目符号列表和数字编号列表 |
| `scripts/lists/create_multilevel_list.py` | 创建三级多级编号列表 |

---

## 表格

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/tables/create_and_insert_table.py` | 创建表格并写入数据，设置表头格式 |
| `scripts/tables/three_line_table_content_control.py` | 应用三线表边框，设置单元格对齐方式 |

---

## 图片与图题

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/media/insert_images_with_captions.py` | 插入图片并添加自动编号图题，插入图题书签 |

---

## 公式

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/equations/insert_word_equations_with_numbers.py` | 插入 OMML 公式，设置公式居中和编号右对齐 |
| `scripts/equations/import_compatible_equation_paragraph.py` | 从源文档导入公式段落，模拟外部公式导入 |

---

## 查找替换与标点规范

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/text/find_replace_full_document.py` | 跨区域（正文、表格、页眉页脚）文本替换 |
| `scripts/text/normalize_cn_en_punctuation.py` | 规范化中英文混合标点 |
| `scripts/text/auto_fix_by_review_rules.py` | 按审查规则替换术语并应用样式 |

---

## 参考文献与交叉引用

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/citations/insert_reference_list.py` | 插入参考文献列表，设置编号和悬挂缩进 |
| `scripts/citations/insert_reference_cross_references.py` | 插入 REF 域引用参考文献 |
| `scripts/citations/insert_body_cross_references.py` | 插入章节标题和页码的交叉引用 |

---

## 审阅、保护与安全

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/review/add_restricted_editing_password.py` | 添加限制编辑密码保护 |
| `scripts/review/write_review_comments.py` | 写入审阅评论和批注 |
| `scripts/review/extract_all_comments.py` | 提取文档中的所有评论 |
| `scripts/review/add_open_password_encryption.py` | 添加打开文档密码加密（AES-256） |
| `scripts/review/accept_or_reject_revisions.py` | 接受或拒绝文档修订 |
| `scripts/review/compare_and_merge_documents.py` | 比较两个文档差异，生成合并文档 |
| `scripts/review/validate_comments_revisions_integrity.py` | 调用统一验证流水线检查批注与修订完整性 |

---

## 验证、预览与对比

| 脚本 | 功能描述 |
|-----|---------|
| `scripts/diagnostics/env_check.py` | 检查 Python 版本、`python-docx` 和 `lxml` 依赖 |
| `scripts/diagnostics/docx_preview.py` | 提取 DOCX 纯文本预览，可包含页眉页脚和批注 |
| `scripts/diagnostics/docx_analyze.py` | 分析段落、表格、图片、节、页眉页脚、关系、批注和修订数量 |
| `scripts/diagnostics/docx_diff.py` | 比较两个 DOCX 的段落、样式、图片和表格数量 |
| `scripts/validate/validate_docx.py` | 聚合 XML、内容类型、关系、元素顺序、批注、修订检查 |
| `scripts/validate/merge_runs.py` | 合并相邻且格式一致的纯文本 run |
| `scripts/validate/fix_order.py` | 修复常见 OpenXML 元素顺序问题 |
| `scripts/validate/check_relationships.py` | 检查内部关系是否断链 |
| `scripts/validate/check_content_types.py` | 检查内容类型声明是否完整 |
| `scripts/validate/check_comments.py` | 检查批注 part、锚点和扩展部件 |
| `scripts/validate/check_revisions.py` | 检查修订标记，尤其是 `w:delText` 规则 |
