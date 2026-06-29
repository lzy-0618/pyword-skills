# OpenXML 单位换算

WordprocessingML 很少直接使用厘米或磅。直接写 XML 时需要使用对应底层单位。

## 常用单位

| 单位 | 用途 | 换算 |
|------|------|------|
| DXA / twips | 页边距、缩进、段距、纸张尺寸 | 1 inch = 1440；1 cm ≈ 567；1 pt = 20 |
| EMU | 图片、绘图、形状尺寸 | 1 inch = 914400；1 cm = 360000；1 pt = 12700 |
| half-points | 字号 `w:sz`、`w:szCs` | 10.5 pt -> 21；12 pt -> 24 |
| 240ths of line | 自动行距 | 单倍 240；1.5 倍 360；双倍 480 |

## 常用页面尺寸

| 纸张 | 宽 x 高 cm | 宽 x 高 DXA |
|------|------------|-------------|
| A4 | 21.0 x 29.7 | 11906 x 16838 |
| A3 | 29.7 x 42.0 | 16838 x 23811 |
| A5 | 14.8 x 21.0 | 8391 x 11906 |
| Letter | 21.59 x 27.94 | 12240 x 15840 |

## Python 优先用法

使用 `python-docx` 时优先使用 `docx.shared.Cm`、`Pt`、`Inches`：

```python
section.page_width = Cm(21)
section.page_height = Cm(29.7)
section.left_margin = Cm(3.18)
run.font.size = Pt(10.5)
```

只有直接写 XML 属性时才手动换算。
