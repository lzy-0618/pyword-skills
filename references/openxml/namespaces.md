# OpenXML 命名空间与关系类型

直接操作 `.docx` ZIP 包时，必须区分 XML 命名空间、包关系命名空间和 Office 关系类型。

## 常用命名空间

| 前缀 | URI | 用途 |
|------|-----|------|
| `w` | `http://schemas.openxmlformats.org/wordprocessingml/2006/main` | WordprocessingML 主体 |
| `r` | `http://schemas.openxmlformats.org/officeDocument/2006/relationships` | XML 内部关系引用，如 `r:embed` |
| `pr` | `http://schemas.openxmlformats.org/package/2006/relationships` | `.rels` 文件中的 Relationship 元素 |
| `ct` | `http://schemas.openxmlformats.org/package/2006/content-types` | `[Content_Types].xml` |
| `a` | `http://schemas.openxmlformats.org/drawingml/2006/main` | DrawingML 图片和形状 |
| `wp` | `http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing` | Word 中的 inline/anchor drawing |
| `w15` | `http://schemas.microsoft.com/office/word/2012/wordml` | 现代批注扩展 |
| `w16cid` | `http://schemas.microsoft.com/office/word/2016/wordml/cid` | 批注 durable id |
| `w16cex` | `http://schemas.microsoft.com/office/word/2018/wordml/cex` | 批注 extensible 信息 |

## 常用关系类型

| 类型尾部 | Target 示例 | 说明 |
|----------|-------------|------|
| `/officeDocument` | `word/document.xml` | 主文档 |
| `/styles` | `styles.xml` | 样式 |
| `/numbering` | `numbering.xml` | 编号 |
| `/image` | `media/image1.png` | 图片 |
| `/header` | `header1.xml` | 页眉 |
| `/footer` | `footer1.xml` | 页脚 |
| `/comments` | `comments.xml` | 批注 |
| `/commentsExtended` | `commentsExtended.xml` | 批注扩展 |
| `/commentsIds` | `commentsIds.xml` | 批注 durable id 映射 |
| `/commentsExtensible` | `commentsExtensible.xml` | 批注扩展元数据 |
| `/hyperlink` | 外部 URL | 超链接，通常 `TargetMode="External"` |

## 检查命令

```powershell
python scripts\validate\check_relationships.py input.docx
python scripts\validate\check_content_types.py input.docx
```
