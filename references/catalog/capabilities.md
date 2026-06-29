---
# 能力对比表（AI 参考边界）

## 功能完整度等级

| 等级 | 标记 | 说明 | 覆盖功能 |
|-----|------|-----|---------|
| 完整实现 | ✅ | 有完整功能脚本和辅助模块，可直接复用 | 文档创建、样式系统、目录、表格、图片、公式 |
| 部分实现 | ⚠️ | 有演示脚本但功能不完整，或依赖特定条件 | 项目符号列表、多级列表、复杂审阅工作流 |
| 仅示例 | 📋 | 只有示例脚本，无通用辅助模块，AI 需自行实现 | 水印、脚注尾注 |
| 未实现 | ❌ | 脚本体系中不存在，AI 需要从零实现 | SmartArt、VBA宏、旧版.doc格式支持 |

---

## 功能覆盖明细

| 功能域 | 完整度 | 说明 |
|-------|-------|------|
| 文档创建与副本 | ✅ | scripts/document/, scripts/templates/ 完整覆盖 |
| 样式系统 | ✅ | scripts/helpers/docx_styles.py + scripts/styles/ 完整覆盖 |
| 标题与编号 | ✅ | scripts/helpers/docx_numbering.py + scripts/headings/ 完整覆盖 |
| 目录（图/表/中英文） | ✅ | scripts/helpers/docx_fields.py + scripts/catalogs/ 完整覆盖 |
| 表格 | ✅ | scripts/helpers/docx_tables.py + scripts/tables/ 完整覆盖 |
| 图片与图题 | ✅ | scripts/helpers/docx_captions.py + scripts/media/ 完整覆盖 |
| 公式 | ✅ | scripts/helpers/docx_math.py + scripts/equations/ 完整覆盖 |
| 书签与交叉引用 | ✅ | scripts/helpers/docx_bookmarks.py + scripts/helpers/docx_fields.py + scripts/citations/ 完整覆盖 |
| 查找替换 | ✅ | scripts/helpers/docx_textops.py + scripts/text/ 完整覆盖 |
| 密码保护 | ✅ | scripts/helpers/docx_crypto.py + scripts/review/add_restricted_editing_password.py, scripts/review/add_open_password_encryption.py 完整覆盖 |
| 审阅与修订 | ⚠️ | scripts/helpers/docx_revisions.py + scripts/helpers/docx_comments.py + scripts/review/ 覆盖基础批注/修订与完整性检查，复杂回复/解决状态仍需按模板扩展 |
| 文档提取与解析 | ✅ | scripts/extraction/ 完整覆盖 |
| 统计分析 | ✅ | scripts/statistics/ 完整覆盖 |
| 页面设置 | ✅ | scripts/helpers/docx_sections.py + scripts/layout/ 覆盖纸张、方向、页边距、分节、栏数、页码起始 |
| 页眉页脚 | ✅ | scripts/helpers/docx_headers_footers.py + scripts/headers_footers/ 覆盖首页/奇偶页、页码域、多节断链 |
| 标点规范 | ✅ | scripts/helpers/docx_enhance_presets.py + scripts/text/ 完整覆盖 |
| 验证流水线 | ✅ | scripts/validate 覆盖 XML、关系、内容类型、批注、修订和元素顺序 |
| 预览/分析/diff | ✅ | scripts/diagnostics/docx_preview.py、scripts/diagnostics/docx_analyze.py、scripts/diagnostics/docx_diff.py |

---

## AI 使用边界判定规则

1. **先查完整实现**：如果功能是 ✅ 标记，优先复用现有模块，参考对应脚本
2. **部分实现需谨慎**：⚠️ 标记功能可参考示例，但需要补充逻辑
3. **示例功能需自实现**：📋 标记功能只有演示，AI 需要基于其他模块自行构建
4. **未实现功能明确告知**：❌ 标记功能应告知用户当前不支持，并提供实现思路

---

## 未支持功能清单

以下功能在当前脚本体系中**未实现**，AI 如遇到相关需求应明确告知用户：

- SmartArt 图形插入与编辑
- VBA 宏的读取、创建、启用/禁用
- 旧版 `.doc` 格式（仅支持 `.docx`）
- 水印（文字水印、图片水印）
- 脚注与尾注
- 页眉页脚中的图片水印
- 文档签名与数字签名
- 文档标签与属性自定义字段
- 自动目录更新（需 Word 手动操作）
- Word Art 艺术字
- 文本框与形状
- 文档大纲视图与导航窗格控制
