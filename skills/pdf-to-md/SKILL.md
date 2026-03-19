---
name: pdf-to-md
description: Convert PDF documents to structured Markdown files. Full pipeline - extract pages (images + text), convert to Markdown, verify against source, auto-fix errors. Use when user wants to digitize PDF documents into Markdown technical docs.
allowed-tools:
  - Bash
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Agent
---

# PDF to Markdown Converter

Convert PDF documents into structured, verified Markdown technical documentation.

## Usage

```
/pdf-to-md <pdf_path> [--single] [--lang <language>]
```

- `<pdf_path>` — Path to PDF file (required)
- `--single` — Output single Markdown file instead of splitting by chapters (optional)
- `--lang <language>` — Markdown output language, e.g. `zh-TW`, `en` (optional, auto-detect by default)

## Output Structure

Fixed output path: `docs/pdfscribe/{pdf-filename}/`

```
docs/pdfscribe/{pdf-filename}/
├── extracts/
│   ├── images/              # Page screenshots
│   │   ├── page_01.png
│   │   └── page_02.png
│   ├── texts/               # Extracted text per page
│   │   ├── page_01.txt
│   │   └── page_02.txt
│   └── embedded/            # Embedded images from PDF (logos, charts, photos)
│       ├── page_03_img_01.png
│       └── page_15_img_01.jpg
├── 00-Table-of-Contents.md   # Chapter index (split mode)
├── 01-Chapter-Name.md
└── 02-Chapter-Name.md
```

> File names adapt to the user's language, except `00-Table-of-Contents.md` which is always fixed.

## Pipeline

Execute all 4 stages in order. No stage may be skipped.

### Stage 1: Extract

Run the extraction script to obtain page screenshots and text.

**Locate the script**: Use the Glob tool to search for `**/pdfscribe/scripts/pdf-extract.py` and obtain the actual path (supports both plugin installation and local installation).

```bash
python <actual_script_path> <pdf_path>
```

Output goes to `docs/pdfscribe/{pdf-name}/extracts/images/` and `texts/`.

The script automatically installs required Python packages (`pypdf`, `pypdfium2`, `Pillow`). **No system tools are needed.**

After extraction, verify that the file count matches the expected number of pages.

### Stage 2: Convert

First, read the conversion guidelines: use Glob to search for `**/pdfscribe/references/conversion-guidelines.md`, obtain the actual path, and read it.

**Split mode (default):**

1. Read all text files to understand the complete document structure
2. Identify chapter boundaries (major headings, topic transitions, title pages)
3. Create a chapter plan: `{number}-{chapter-name}.md` with page ranges
4. Dispatch parallel agent workers, each responsible for one chapter (max 15 pages per agent):
   - Read the corresponding page screenshots (Read tool) and text files
   - Write the Markdown file according to the conversion guidelines
   - Strictly preserve numbers, percentages, and terminology from the PDF
   - If a page contains images/charts, check `extracts/embedded/` for corresponding embedded images and reference them in the Markdown using relative paths: `![Image description](./extracts/embedded/page_XX_img_YY.png)`
5. Generate a `00-Table-of-Contents.md` index file linking all chapters (this file name is fixed and does not change with the user's language)

> Other file names adapt to the user's language.

**Single-file mode (`--single`):**

1. Dispatch parallel agent workers by page range (max 15 pages per group)
2. Each worker produces one section of the Markdown
3. Merge all sections into a single Markdown file

### Stage 3: Verify

Dispatch parallel agent workers to verify the accuracy of Markdown content against the original PDF data:

1. Each worker handles 1–3 Markdown files
2. For each Markdown file, read:
   - The Markdown content
   - The corresponding page screenshots (`extracts/images/`)
   - The corresponding text files (`extracts/texts/`)
3. Compare line by line, checking:
   - Numbers, percentages, monetary amounts — must match exactly
   - Terminology — must be identical to the PDF
   - Tables — column count, row count, cell values
   - Missing content — paragraphs, sections, bullet points
   - Extraneous content — content present in the Markdown but not in the PDF
4. Output a verification report with severity levels (high / medium / low)

### Stage 4: Fix-Verify Loop

For each Markdown file, execute a "fix then verify" loop until all issues are resolved or the limit is reached:

1. Collect the verification reports from Stage 3
2. **All issues must be fixed regardless of severity level** (high, medium, and low — none may be skipped)
3. Dispatch parallel agent workers to apply fixes:
   - Each worker handles 1–3 Markdown files
   - Read the Markdown file + related PDF screenshots/text
   - Apply fixes using the Edit tool
   - **Explicitly instruct each agent: fix every issue listed in the verification report, including low-severity ones**
4. Immediately re-verify after fixes (run the Stage 3 process again)
5. If issues remain, continue the fix-verify loop
6. **Stop conditions** (stop when any one is met):
   - Verification passes (zero issues)
   - The same file has undergone 5 rounds of the fix-verify loop
7. If the 5-round limit is reached with remaining issues, report the outstanding issue list to the user

## Key Rules

- **Accuracy over prose**: Do not rewrite or "improve" PDF content — transcribe strictly verbatim
- **Mark unclear content**: Mark unidentifiable content (e.g., illegible handwriting or blurry OCR) with a language-appropriate marker (e.g., `[Unclear in Original]` for English users)
- **Preserve original errors**: Keep errors from the PDF as-is, annotating obvious mistakes with a language-appropriate marker (e.g., `[Sic]` for English users)
- **Zero external dependencies**: This skill uses only Claude tools + system CLI — no MCP or other skills
- **No manual package installation**: Do not run `pip install` or `python -m pip install` directly in Bash. All Python dependencies are handled automatically by the script's internal `ensure_dependencies()`. If the script reports a missing package, re-run the script — do not install manually.
- **Agent context budget**: Each agent handles at most 15 pages to avoid context overflow

## Completion

When all stages are finished, report the output directory path to the user:

> Conversion complete. Output: `docs/pdfscribe/{pdf-filename}/`
