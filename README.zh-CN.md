# PDFScribe

[English](README.md) | [繁體中文](README.zh-TW.md) | 简体中文

适用于 [Claude Code](https://claude.com/claude-code) 的 PDF 转结构化 Markdown 代理技能，产出供开发使用的技术文档。

完整流水线 — 提取页面（图片 + 文字）、以系统分析师角色转换为 Markdown、比对原始 PDF 验证、循环自动修正错误。

## 功能特点

- 四阶段流水线：提取 → 转换 → 验证 → 修正-验证循环
- SA（系统分析师）角色：产出结构化的开发参考文档
- 独立 Go 可执行文件负责 PDF 提取 — 无需 Python 或任何运行时依赖
- 跨平台：Windows、Linux、macOS（amd64 + arm64）
- 支持按章节拆分或单文件输出
- 大型文档并行 Agent 处理
- 嵌入图片 metadata 自动分类（内容图 vs. 装饰图）
- AI 视觉审查图片后才决定是否嵌入 Markdown
- 严格修正-验证循环：每次修正后完整重新验证，直到零问题（最多 5 轮）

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
│   ├── images/            # 每页截图（300 DPI）
│   ├── texts/             # 每页提取文字
│   └── embedded/          # 嵌入图片（图表、照片）
│       └── metadata.json  # 图片位置、尺寸、分类
├── 00-Table-of-Contents.md
├── 01-章节名称.md
└── 02-章节名称.md
```

> 文件名称会依据用户的语言自动调整。

## 从源代码构建脚本

从源代码构建 PDF 提取可执行文件。需要 Go 1.21+。

```bash
# Linux / macOS / WSL / Git Bash on Windows
./build.sh

# Windows CMD
build.bat
```

构建 6 个可执行文件到 `skills/pdf-to-md/scripts/`：

```
skills/pdf-to-md/scripts/
├── pdf-extract-windows-amd64.exe
├── pdf-extract-windows-arm64.exe
├── pdf-extract-linux-amd64
├── pdf-extract-linux-arm64
├── pdf-extract-darwin-amd64
└── pdf-extract-darwin-arm64
```

## 系统要求

- [Claude Code](https://claude.com/claude-code)

## 许可证

[MIT](LICENSE)
