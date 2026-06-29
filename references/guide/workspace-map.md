# Workspace Map

## Canonical Sources

- Skill root: current `pyword` skill directory
- Capability overview: `./references/guide/overview.md`
- Quick lookup: `./references/guide/quick-index.md`
- Scripts directory: `./scripts`

## Documentation Structure

- `references/guide/quick-index.md` - 功能关键词索引 + 场景入口表
- `references/guide/overview.md` - 功能总体概览
- `references/guide/workspace-map.md` - 当前目录地图
- `references/catalog/capabilities.md` - 能力对比表 + AI边界判定
- `references/catalog/modules.md` - 辅助模块索引 + 可抽取函数 + 组合示例
- `references/catalog/scripts.md` - 功能脚本概览
- `references/catalog/helpers.md` - 辅助模块详细说明
- `references/openxml/element-order.md` - OpenXML 元素顺序规则
- `references/openxml/units.md` - OpenXML 单位换算
- `references/openxml/namespaces.md` - 常用命名空间和关系类型
- `references/openxml/comments-revisions.md` - 批注与修订完整性
- `references/validation/pipeline.md` - 写后验证、修复与回归检查
- `references/validation/troubleshooting.md` - 症状式排障手册

## Script Grouping

- `scripts/helpers/` - shared helper modules and reusable building blocks
- `scripts/document/` - document creation and basic editing examples
- `scripts/extraction/` - text, structure, table, image, and review extraction
- `scripts/statistics/` - document properties, word counts, and reference statistics
- `scripts/templates/` - document copies, templates, and placeholder replacement
- `scripts/formatting/` - direct formatting, font, paragraph, and border demos
- `scripts/styles/` - style system creation and style-driven formatting
- `scripts/headings/` - multilevel heading insertion and normalization
- `scripts/layout/` - page breaks, sections, paper, margins, and orientation
- `scripts/headers_footers/` - headers, footers, page numbers, and section linking
- `scripts/catalogs/` - TOC, figure catalog, and table catalog workflows
- `scripts/lists/` - bullet, numbered, and multilevel list workflows
- `scripts/tables/` - table creation and three-line table formatting
- `scripts/media/` - image insertion and captions
- `scripts/equations/` - Word OMML equations and equation numbering
- `scripts/text/` - find/replace, punctuation normalization, and review-rule fixes
- `scripts/citations/` - reference lists and cross-references
- `scripts/review/` - comments, revisions, protection, encryption, compare/merge
- `scripts/diagnostics/` - environment check, preview, analysis, and diff tools
- `scripts/validate/` - DOCX package, XML, relationship, content type, comments, and revisions validation

## Recommended Lookup Order

1. Read `references/guide/quick-index.md` to find keywords and scenario mapping
2. Check `references/catalog/capabilities.md` to confirm capability completeness level
3. Reference `references/catalog/modules.md` for reusable functions and examples
4. Search `scripts/` for matching keywords or functional folder names
5. Open the helper modules first if needed
6. Open the concrete task script that demonstrates the workflow
7. After writes, run `scripts/validate/validate_docx.py` and the diagnostics scripts

## High-Value Areas

- `scripts/document/`, `scripts/templates/`, `scripts/extraction/`, `scripts/statistics/`: document creation, templates, extraction, stats
- `scripts/formatting/`, `scripts/styles/`, `scripts/headings/`: formatting, styles, headings, numbering
- `scripts/layout/`, `scripts/headers_footers/`, `scripts/catalogs/`: page layout, headers/footers, TOC/LOT/LOF
- `scripts/lists/`, `scripts/tables/`, `scripts/media/`, `scripts/equations/`: lists, tables, images, captions, formulas
- `scripts/text/`, `scripts/citations/`: text cleanup, replace, references, cross-references
- `scripts/review/`: comments, review, protection, open-password encryption, compare/merge
- `scripts/validate`: package-level quality gates and repair helpers
