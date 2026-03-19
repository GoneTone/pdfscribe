# PDFScribe

[English](README.md) | 繁體中文 | [简体中文](README.zh-CN.md)

適用於 [Claude Code](https://claude.com/claude-code) 的 PDF 轉結構化 Markdown 代理技能。

完整流水線 — 提取頁面（圖片 + 文字）、轉換為 Markdown、比對原始 PDF 驗證、自動修正錯誤。

## 功能特色

- 四階段流水線：提取 → 轉換 → 驗證 → 修正-驗證循環
- 支援按章節拆分或單檔輸出
- 大型文件平行 Agent 處理
- 自動安裝 Python 相依套件（無需系統工具）
- 嚴格比對原始 PDF 的精確度驗證

## 安裝

新增 Marketplace：

```bash
/plugin marketplace add GoneTone/pdfscribe
```

安裝 Plugin：

```bash
/plugin install pdfscribe@pdfscribe
```

## 使用方式

在 Claude Code 中：

```
/pdf-to-md <pdf_path> [--single] [--lang <language>]
```

- `<pdf_path>` — PDF 檔案路徑（必填）
- `--single` — 輸出單一 Markdown 檔案，不按章節拆分（選填）
- `--lang <language>` — Markdown 輸出語言，如 `zh-TW`、`en`（選填，預設自動偵測）

## 輸出結構

```
docs/pdfscribe/{pdf-filename}/
├── extracts/
│   ├── images/         # 每頁截圖
│   ├── texts/          # 每頁提取文字
│   └── embedded/       # PDF 內嵌圖片（logo、圖表、照片）
├── 00-Table-of-Contents.md  # 章節索引（拆分模式）
├── 01-章節名稱.md
└── 02-章節名稱.md
```

> 檔案名稱會依據使用者的語言自動調整。

## 系統需求

- [Claude Code](https://claude.com/claude-code)
- Python 3.8+

## 授權

[MIT](LICENSE)
