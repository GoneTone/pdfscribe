# PDFScribe

[English](README.md) | [繁體中文](README.zh-TW.md) | 简体中文

适用于 [Claude Code](https://claude.com/claude-code) 的 PDF 转结构化 Markdown 代理技能。

完整流水线 — 提取页面（图片 + 文字）、转换为 Markdown、比对原始 PDF 验证、自动修正错误。

## 功能特点

- 四阶段流水线：提取 → 转换 → 验证 → 修正-验证循环
- 支持按章节拆分或单文件输出
- 大型文档并行 Agent 处理
- 自动安装 Python 依赖包（无需系统工具）
- 严格比对原始 PDF 的精确度验证

## 安装

添加 Marketplace：

```bash
/plugin marketplace add GoneTone/pdfscribe
```

安装 Plugin：

```bash
/plugin install pdfscribe@pdfscribe
```

## 使用方法

在 Claude Code 中：

```
/pdf-to-md <pdf_path> [--single] [--lang <language>]
```

- `<pdf_path>` — PDF 文件路径（必填）
- `--single` — 输出单一 Markdown 文件，不按章节拆分（可选）
- `--lang <language>` — Markdown 输出语言，如 `zh-TW`、`en`（可选，默认自动检测）

## 输出结构

```
docs/pdfscribe/{pdf-filename}/
├── extracts/
│   ├── images/         # 每页截图
│   ├── texts/          # 每页提取文字
│   └── embedded/       # PDF 内嵌图片（logo、图表、照片）
├── 00-Table-of-Contents.md  # 章节索引（拆分模式）
├── 01-章节名称.md
└── 02-章节名称.md
```

> 文件名称会依据用户的语言自动调整。

## 系统要求

- [Claude Code](https://claude.com/claude-code)
- Python 3.8+

## 许可证

[MIT](LICENSE)
