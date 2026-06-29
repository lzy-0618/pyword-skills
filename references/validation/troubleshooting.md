# DOCX 排障手册

按症状定位问题，而不是先猜技术原因。

## Word 提示“发现不可读取内容”

可能原因：

- 元素顺序错误，如 `pPr` 不在段落首位、`sectPr` 不在 body 末尾。
- 内容类型缺失。
- 关系指向不存在的 part。

处理：

```powershell
python scripts\validate\validate_docx.py broken.docx
python scripts\validate\fix_order.py broken.docx --output fixed.docx
python scripts\validate\validate_docx.py fixed.docx
```

## 图片不显示或显示断裂图标

可能原因：

- `a:blip r:embed` 引用的 rId 不存在。
- `word/media/*` 没有复制到输出包。
- `[Content_Types].xml` 缺少图片扩展名默认类型。

处理：

```powershell
python scripts\diagnostics\docx_analyze.py output.docx
python scripts\validate\check_relationships.py output.docx
```

## 页眉页脚丢失

可能原因：

- 复制正文时没有复制 header/footer part。
- `sectPr` 中的 `headerReference` / `footerReference` 指向断链 rId。
- 多节文档错误复用了上一节的链接状态。

处理：

- 使用 `scripts/helpers/docx_headers_footers.py` 的 `unlink_section_headers_footers()`。
- 用 `check_relationships.py` 查断链。
- 用 `scripts/diagnostics/docx_analyze.py` 检查 header/footer part 数量。

## 批注不显示

可能原因：

- 正文有锚点，但缺少 `comments.xml`。
- `comments.xml` 有批注，但正文缺少 `commentReference`。
- `commentRangeStart` / `commentRangeEnd` 不成对。

处理：

```powershell
python scripts\validate\check_comments.py output.docx
```

## 修订显示异常

可能原因：

- `w:del` 内错误使用 `w:t`。
- 修订 id 重复或缺失。
- 模板里开启了 `trackRevisions`。

处理：

```powershell
python scripts\validate\check_revisions.py output.docx
```

## 套模板后字体污染

可能原因：

- 源文档 run 中的 `rPr/rFonts/sz/color` 覆盖了模板样式。

处理：

- 跨文档复制正文时只保留必要的 `pStyle`、`rStyle` 和文本。
- CJK 文本保留或重新设置 `w:eastAsia`，避免中文字体丢失。

## 表格数量变少

可能原因：

- 复制正文时只遍历 `w:p`，忽略了 body 顶层 `w:tbl`。

处理：

- 复制 body 时用 `list(body)` 处理所有顶层块。
- 用 `scripts/diagnostics/docx_diff.py` 对比修改前后的表格数量。
