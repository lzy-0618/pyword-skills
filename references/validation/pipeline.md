# DOCX 验证流水线

PyWord 对 `.docx` 的写操作完成后，优先运行统一验证流水线。目标不是替代 Word 打开检查，而是在交付前尽早发现包结构、关系、内容类型、批注、修订和常见 OpenXML 顺序问题。

## 推荐顺序

```powershell
python scripts\diagnostics\env_check.py
python scripts\validate\validate_docx.py output.docx
python scripts\diagnostics\docx_preview.py output.docx --include-headers --include-comments
python scripts\diagnostics\docx_analyze.py output.docx
```

如果原始输出已通过验证，但需要减少相邻纯文本 run 碎片，再按需生成规范化副本并重新验证：

```powershell
python scripts\validate\merge_runs.py output.docx --output merged.docx
python scripts\validate\validate_docx.py merged.docx
```

如果验证提示元素顺序问题：

```powershell
python scripts\validate\fix_order.py input.docx --output fixed.docx
python scripts\validate\validate_docx.py fixed.docx
```

如果是编辑已有文档，最后对比修改前后：

```powershell
python scripts\diagnostics\docx_diff.py before.docx after.docx
```

## scripts/validate 目录

| 文件 | 作用 |
|------|------|
| `validate_docx.py` | 总入口，聚合 XML、内容类型、关系、元素顺序、批注、修订检查 |
| `merge_runs.py` | 合并相邻且格式完全一致的纯文本 run，减少碎片化 |
| `fix_order.py` | 修复常见元素顺序问题，如 `pPr/rPr/tblPr/tcPr/sectPr` 位置 |
| `check_relationships.py` | 检查内部关系指向的 part 是否存在，发现图片、页眉、批注断链 |
| `check_content_types.py` | 检查 `[Content_Types].xml` 是否覆盖包内 part |
| `check_comments.py` | 检查批注锚点、`comments.xml`、扩展批注 part 和关系 |
| `check_revisions.py` | 检查修订 id、作者、日期，以及 `w:del` 必须使用 `w:delText` |

## 硬性规则

- 生成或修改 `.docx` 后，至少运行 `validate_docx.py`。
- 默认先验证原始输出文件；`merge_runs.py` 只作为可选规范化步骤，不作为首轮验证前置步骤。
- 涉及图片、页眉页脚、批注、超链接、脚注、尾注时，必须关注关系检查。
- 涉及修订时，必须运行 `check_revisions.py` 或总验证。
- 涉及批注时，必须运行 `check_comments.py` 或总验证。
- 涉及模板套用或跨文档复制时，必须运行 `scripts/diagnostics/docx_diff.py` 检查段落、表格、图片数量是否异常。
