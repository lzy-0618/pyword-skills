---
# 功能关键词索引（快速查找）

## 按关键字查找

| 关键词 | 对应脚本/模块 | 功能简述 |
|-------|--------------|---------|
| 新建文档 | `scripts/document/create_jiangjinjiu_document.py` | 创建空白文档并写入内容 |
| 复制文档 | `scripts/templates/create_document_copy.py` | 复制生成文档副本 |
| 模板/占位符 | `scripts/templates/create_and_clone_template.py`, `scripts/templates/inject_template_capabilities.py`, `scripts/templates/replace_template_placeholders.py` | 模板创建、克隆、占位符替换 |
| 段落插入 | `scripts/document/insert_paragraphs_with_red_revision.py`, `scripts/document/delete_paragraphs_multiple_ways.py` | 插入、删除段落 |
| 标题 | `scripts/document/insert_basic_headings_with_numbering.py`, `scripts/headings/insert_multilevel_heading_structure.py`, `scripts/headings/auto_number_multilevel_headings.py`, `scripts/headings/normalize_multilevel_heading_format.py` | 插入多级标题、自动编号 |
| 编号/列表 | `scripts/lists/create_bulleted_numbered_lists.py`, `scripts/lists/create_multilevel_list.py`, `scripts/helpers/docx_numbering.py` | 项目符号、数字编号、多级列表 |
| 字体/字号 | `scripts/formatting/font_size_family_demo.py`, `scripts/helpers/docx_styles.py` | 设置字体、字号、字族 |
| 段落格式 | `scripts/formatting/paragraph_formatting_demo.py`, `scripts/formatting/comprehensive_formatting_demo.py` | 对齐、行距、缩进、段前段后 |
| 直接格式 | `scripts/formatting/direct_formatting_and_borders_demo.py`, `scripts/formatting/format_text_fragments.py` | 加粗、斜体、下划线、颜色 |
| 边框 | `scripts/formatting/direct_formatting_and_borders_demo.py`, `scripts/formatting/comprehensive_formatting_demo.py` | 字符边框、段落边框 |
| 样式 | `scripts/styles/create_custom_paragraph_styles.py` through `scripts/styles/style_system_demo.py`, `scripts/helpers/docx_styles.py` | 创建、应用、批量格式化样式 |
| 目录 | `scripts/catalogs/insert_chinese_toc.py` through `scripts/catalogs/insert_figure_table_catalogs.py`, `scripts/helpers/docx_fields.py` | 中文/英文目录、图目录、表目录 |
| 页眉/页脚 | `scripts/headers_footers/set_odd_even_headers_footers.py`, `scripts/headers_footers/format_headers_footers.py`, `scripts/headers_footers/multisection_headers_footers_demo.py`, `scripts/helpers/docx_headers_footers.py` | 奇偶页不同、首页不同、页码域、多节断链 |
| 分页/分节 | `scripts/layout/insert_page_break.py`, `scripts/layout/insert_section_break.py`, `scripts/helpers/docx_sections.py` | 插入分页符、分节符、配置节属性 |
| 页边距 | `scripts/layout/set_page_margins.py`, `scripts/layout/page_setup_module_demo.py`, `scripts/helpers/docx_sections.py` | 设置上下左右页边距和页眉页脚距离 |
| 纸张/方向 | `scripts/layout/set_a4_paper_size.py`, `scripts/layout/set_page_orientation.py`, `scripts/layout/page_setup_module_demo.py`, `scripts/helpers/docx_sections.py` | A4纸张、横向/纵向、统一页面设置 |
| 表格 | `scripts/tables/create_and_insert_table.py`, `scripts/tables/three_line_table_content_control.py`, `scripts/helpers/docx_tables.py` | 创建表格、三线表、边框 |
| 图片/图题 | `scripts/media/insert_images_with_captions.py`, `scripts/helpers/docx_captions.py` | 插入图片、自动编号图题 |
| 公式 | `scripts/equations/insert_word_equations_with_numbers.py`, `scripts/equations/import_compatible_equation_paragraph.py`, `scripts/helpers/docx_math.py` | Word原生OMML公式、公式编号 |
| 书签 | `scripts/helpers/docx_bookmarks.py` | 插入书签、段落级/片段级锚点 |
| 交叉引用 | `scripts/citations/insert_reference_cross_references.py`, `scripts/citations/insert_body_cross_references.py`, `scripts/helpers/docx_fields.py` | 参考文献引用、正文引用、页码引用 |
| 题注 | `scripts/helpers/docx_captions.py` | 图题、表题、SEQ序号域 |
| 查找/替换 | `scripts/text/find_replace_full_document.py`, `scripts/text/normalize_cn_en_punctuation.py`, `scripts/text/auto_fix_by_review_rules.py`, `scripts/helpers/docx_textops.py` | 全文替换、标点规范化、规则修正 |
| 审阅/评论 | `scripts/review/write_review_comments.py`, `scripts/review/extract_all_comments.py`, `scripts/review/validate_comments_revisions_integrity.py`, `scripts/helpers/docx_comments.py` | 写入评论、提取评论、校验批注完整性 |
| 修订 | `scripts/review/accept_or_reject_revisions.py`, `scripts/review/compare_and_merge_documents.py`, `scripts/review/validate_comments_revisions_integrity.py`, `scripts/helpers/docx_revisions.py` | 接受/拒绝修订、文档比较合并、校验修订 |
| 密码保护 | `scripts/review/add_restricted_editing_password.py`, `scripts/review/add_open_password_encryption.py`, `scripts/helpers/docx_crypto.py` | 限制编辑保护、打开密码加密 |
| 验证 | `scripts/validate/validate_docx.py` | 写后统一验证 DOCX 包结构 |
| 修复元素顺序 | `scripts/validate/fix_order.py` | 修复 pPr/rPr/tblPr/tcPr/sectPr 常见顺序问题 |
| 关系检查 | `scripts/validate/check_relationships.py` | 检查图片、页眉页脚、批注等关系断链 |
| 内容类型 | `scripts/validate/check_content_types.py` | 检查 `[Content_Types].xml` 是否完整 |
| 预览 | `scripts/diagnostics/docx_preview.py` | 提取纯文本预览 |
| 结构分析 | `scripts/diagnostics/docx_analyze.py` | 统计段落、表格、图片、节、批注、修订 |
| 差异对比 | `scripts/diagnostics/docx_diff.py` | 比较段落、样式、图片、表格数量 |
| 提取文本 | `scripts/extraction/extract_full_text.py`, `scripts/extraction/parse_document_structure.py`, `scripts/extraction/extract_abstract_with_rules.py` | 提取正文、解析结构、多规则提取 |
| 提取表格 | `scripts/extraction/read_tables_with_captions.py` | 读取表格、绑定表题 |
| 提取图片 | `scripts/extraction/extract_images_and_manifest.py` | 提取文档图片、生成清单 |
| 提取审阅 | `scripts/extraction/extract_review_content.py` | 提取批注、修订内容 |
| 统计 | `scripts/statistics/inspect_document_properties.py` through `scripts/statistics/count_recent_cn_en_references.py` | 文档属性、字数统计、参考文献统计 |
| 标题诊断 | `scripts/extraction/diagnose_and_normalize_headings.py` | 识别标题级别、诊断编号连续性 |

---

# 场景入口表（我想做 X → 用 Y）

| 场景需求 | 推荐脚本 | 说明 |
|---------|---------|------|
| 我要创建一个新文档 | `scripts/document/create_jiangjinjiu_document.py` | 基础文档创建示例 |
| 我要复制一个现有文档 | `scripts/templates/create_document_copy.py` | 文档副本创建 |
| 我要用模板生成文档 | `scripts/templates/replace_template_placeholders.py` | 占位符替换生成 |
| 我要插入标题并自动编号 | `scripts/headings/auto_number_multilevel_headings.py` | 多级标题自动编号 |
| 我要做论文格式 | `scripts/styles/create_thesis_heading_body_styles.py`, `scripts/styles/bind_heading_numbering_to_styles.py` | 论文样式与编号绑定 |
| 我要插入目录 | `scripts/catalogs/insert_chinese_toc.py` | 中文目录 |
| 我要插入图片和图题 | `scripts/media/insert_images_with_captions.py` | 图片+自动编号图题 |
| 我要做三线表 | `scripts/tables/three_line_table_content_control.py` | 三线表格式设置 |
| 我要插入公式 | `scripts/equations/insert_word_equations_with_numbers.py` | Word原生公式+编号 |
| 我要做参考文献引用 | `scripts/citations/insert_reference_list.py`, `scripts/citations/insert_reference_cross_references.py` | 参考文献列表+交叉引用 |
| 我要进行全文查找替换 | `scripts/text/find_replace_full_document.py` | 跨区域文本替换 |
| 我要规范化标点 | `scripts/text/normalize_cn_en_punctuation.py` | 中英文标点转换 |
| 我要添加密码保护 | `scripts/review/add_open_password_encryption.py` | 打开文档密码加密 |
| 我要添加评论 | `scripts/review/write_review_comments.py` | 写入审阅评论 |
| 我要比较两个文档差异 | `scripts/review/compare_and_merge_documents.py` | 文档比较与合并 |
| 我要校验生成的 DOCX 是否健康 | `scripts/validate/validate_docx.py` | 聚合 XML、关系、内容类型、批注、修订检查 |
| 我要修复 Word 打开修复提示 | `scripts/validate/fix_order.py` | 先修常见元素顺序，再重新验证 |
| 我要预览 DOCX 纯文本 | `scripts/diagnostics/docx_preview.py` | 可包含页眉页脚和批注 |
| 我要分析文档结构 | `scripts/diagnostics/docx_analyze.py` | 查看段落、表格、图片、节、关系数量 |
| 我要对比修改前后 | `scripts/diagnostics/docx_diff.py` | 检查段落、样式、图片、表格数量变化 |
| 我要提取文档内容 | `scripts/extraction/extract_full_text.py` through `scripts/extraction/extract_review_content.py` | 文本/表格/图片/审阅提取 |
| 我要统计文档信息 | `scripts/statistics/inspect_document_properties.py` through `scripts/statistics/count_recent_cn_en_references.py` | 属性/字数/参考文献统计 |
