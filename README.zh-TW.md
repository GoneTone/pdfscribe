# PDFScribe

[English](README.md) | 繁體中文 | [简体中文](README.zh-CN.md)

適用於 [Claude Code](https://claude.com/claude-code) 的 PDF 轉結構化 Markdown Agent 技能，產出供開發使用的技術文件。

完整處理流程 — 擷取頁面（圖片 + 文字）、以系統分析師角色轉換為 Markdown、比對原始 PDF 驗證、循環自動修正錯誤。

## 功能特色

- 四階段處理流程：擷取 → 轉換 → 驗證 → 修正-驗證循環
- SA（系統分析師）角色：產出結構化的開發參考文件
- 獨立 Go 執行檔負責 PDF 擷取 — 無需 Python 或任何執行環境
- 跨平台：Windows、Linux、macOS（amd64 + arm64）
- 支援按章節拆分或單檔輸出
- 大型文件平行代理處理
- 嵌入圖片 metadata 自動分類（內容圖 vs. 裝飾圖）
- AI 視覺審查圖片後才決定是否嵌入 Markdown
- 嚴格修正-驗證循環：每次修正後完整重新驗證，直到零問題（最多 5 輪）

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
│   ├── images/            # 每頁截圖（300 DPI）
│   ├── texts/             # 每頁擷取文字
│   └── embedded/          # 嵌入圖片（圖表、照片）
│       └── metadata.json  # 圖片位置、尺寸、分類
├── 00-Table-of-Contents.md
├── 01-章節名稱.md
└── 02-章節名稱.md
```

> 檔案名稱會依據使用者的語言自動調整。

## 從原始碼建置腳本

從原始碼建置 PDF 擷取執行檔。需要 Go 1.21+。

```bash
# Linux / macOS / WSL / Git Bash on Windows
./build.sh

# Windows CMD
build.bat
```

建置 6 個執行檔到 `skills/pdf-to-md/scripts/`：

```
skills/pdf-to-md/scripts/
├── pdf-extract-windows-amd64.exe
├── pdf-extract-windows-arm64.exe
├── pdf-extract-linux-amd64
├── pdf-extract-linux-arm64
├── pdf-extract-darwin-amd64
└── pdf-extract-darwin-arm64
```

## 系統需求

- [Claude Code](https://claude.com/claude-code)

## 授權

[MIT](LICENSE)
