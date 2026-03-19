# PDFScribe

English | [繁體中文](README.zh-TW.md) | [简体中文](README.zh-CN.md)

Agent skill for [Claude Code](https://claude.com/claude-code) that converts PDF to structured Markdown.

Full pipeline — extract pages (images + text), convert to Markdown, verify against source, auto-fix errors.

## Features

- 4-stage pipeline: Extract → Convert → Verify → Fix-Verify Loop
- Split by chapters or single-file output
- Parallel agent processing for large documents
- Auto-installs Python dependencies (no system tools needed)
- Strict accuracy verification against source PDF

## Install

Add the marketplace:

```bash
/plugin marketplace add GoneTone/pdfscribe
```

Install the plugin:

```bash
/plugin install pdfscribe@pdfscribe
```

## Usage

In Claude Code:

```
/pdf-to-md <pdf_path> [--single] [--lang <language>]
```

- `<pdf_path>` — Path to PDF file (required)
- `--single` — Output single Markdown file instead of splitting by chapters
- `--lang <language>` — Output language, e.g. `zh-TW`, `en` (auto-detect by default)

## Output

```
docs/pdfscribe/{pdf-filename}/
├── extracts/
│   ├── images/         # Page screenshots
│   ├── texts/          # Extracted text per page
│   └── embedded/       # Embedded images (logos, charts)
├── 00-Table-of-Contents.md  # Table of contents (split mode)
├── 01-Chapter-Name.md
└── 02-Chapter-Name.md
```

> File names adapt to the user's language.

## Requirements

- [Claude Code](https://claude.com/claude-code)
- Python 3.8+

## License

[MIT](LICENSE)
