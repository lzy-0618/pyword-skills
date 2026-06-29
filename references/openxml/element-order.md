# OpenXML 元素顺序规则

OpenXML 对子元素顺序很敏感。顺序错误时，Word 可能提示修复，也可能静默丢弃内容。

## 关键原则

- 属性节点通常在内容节点之前：`pPr`、`rPr`、`tblPr`、`trPr`、`tcPr` 都应靠前。
- `w:body` 下最终节属性 `w:sectPr` 必须是最后一个子节点。
- 表格至少应满足 `tblPr -> tblGrid -> tr` 的顺序。
- 表格单元格 `w:tc` 至少需要一个段落或块级内容。

## 常见父子顺序

| 父元素 | 推荐顺序 |
|--------|----------|
| `w:p` | `w:pPr` -> run、hyperlink、bookmark、comment marker、field |
| `w:r` | `w:rPr` -> `w:t` / `w:br` / `w:tab` / `w:drawing` / `w:fldChar` |
| `w:tbl` | `w:tblPr` -> `w:tblGrid` -> `w:tr` |
| `w:tr` | `w:trPr` -> `w:tc` |
| `w:tc` | `w:tcPr` -> `w:p` / `w:tbl` / `w:sdt` |
| `w:body` | 正文块级内容 -> 最后的 `w:sectPr` |
| `w:sectPr` | header/footer reference -> type -> page size -> margins -> columns -> titlePg |

## PyWord 对应工具

```powershell
python scripts\validate\validate_docx.py input.docx
python scripts\validate\fix_order.py input.docx --output fixed.docx
```

`fix_order.py` 只修复高频结构问题。复杂对象如脚注、尾注、绘图、SDT、兼容性扩展仍应人工确认 XML 语义。
