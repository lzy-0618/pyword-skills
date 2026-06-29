# 批注与修订完整性

批注和修订是最容易造成 Word 修复提示的区域。PyWord 现在提供 `scripts/helpers/docx_comments.py`、`scripts/helpers/docx_revisions.py` 和 `scripts/validate/` 下的检查脚本。

## 批注组成

最小批注需要：

- `word/comments.xml`
- `[Content_Types].xml` 中 `/word/comments.xml` 的 Override
- `word/_rels/document.xml.rels` 中指向 `comments.xml` 的 relationship
- `document.xml` 中成对的 `commentRangeStart`、`commentRangeEnd` 和 `commentReference`

现代 Word 常见扩展批注还会包含：

- `word/commentsExtended.xml`
- `word/commentsIds.xml`
- `word/commentsExtensible.xml`

## 批注锚点规则

`commentRangeStart` 和 `commentRangeEnd` 应作为 `w:p` 的直接子节点，与 run 同级，不要放进 `w:r` 里面。

```xml
<w:commentRangeStart w:id="0"/>
<w:r><w:t>被批注文本</w:t></w:r>
<w:commentRangeEnd w:id="0"/>
<w:r>
  <w:rPr><w:rStyle w:val="CommentReference"/></w:rPr>
  <w:commentReference w:id="0"/>
</w:r>
```

## 修订规则

- `w:ins` 内使用普通 `w:t`。
- `w:del` 内必须使用 `w:delText`，不能使用 `w:t`。
- 修订节点应有数字型 `w:id`，建议全局唯一并递增。
- 自动生成修订时应写入 `w:author` 和 ISO 8601 时间。
- 接受修订：保留 `w:ins` 内容并移除 `w:del` 内容。
- 拒绝修订：移除 `w:ins` 内容并把 `w:delText` 转回 `w:t`。

## 检查命令

```powershell
python scripts\validate\check_comments.py input.docx
python scripts\validate\check_revisions.py input.docx
python scripts\validate\validate_docx.py input.docx
```
