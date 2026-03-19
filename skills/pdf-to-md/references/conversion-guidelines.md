# PDF-to-Markdown Conversion Guidelines

## Markdown Writing Standards

### Structure Requirements
- Each Markdown file must begin with the corresponding PDF page range: `> Corresponding PDF pages: P{start}-P{end}`
- Use standard Markdown syntax (headings, tables, lists, code blocks)
- Preserve the original document's heading hierarchy (main heading → subheading → content)

### Content Accuracy
- **Numbers**: Amounts, percentages, and ratios must exactly match the PDF
- **Terminology**: Preserve original terminology without translation or substitution (even if it appears to be a typo)
- **Tables**: Column count, row count, and data must match the PDF
- **Charts/Figures**: Describe using text or ASCII art; use a language-appropriate marker (e.g., `[Chart: description]` for English users). If a corresponding embedded image exists in `extracts/embedded/`, include it in the Markdown using a relative path: `![Description](./extracts/embedded/page_XX_img_YY.png)`
- **Embedded images**: For any page that has corresponding images in `extracts/embedded/`, reference them in the Markdown at the appropriate location using relative paths. Check the embedded directory for files matching `page_{page_number}_img_*.{png,jpg,...}`.
- **Handwritten/Whiteboard content**: Transcribe as best as possible; for unreadable portions, use a language-appropriate marker (e.g., `[Unclear in Original]` for English users)

### Chapter Detection Rules
- Identify major heading patterns in the PDF (standalone page titles, lines with noticeably larger fonts)
- Each chapter produces a separate Markdown file
- File naming format: `{number}-{chapter-name}.md` (e.g., `01-Platform-Introduction.md`)
- The table of contents file is always named `00-Table-of-Contents.md` (fixed, does not change with user's language)

> **Note:** File names adapt to the user's language, except `00-Table-of-Contents.md` which is always fixed.

### Table of Contents Format

```markdown
# {Document Title}

> **Document Description**

## Document Structure

| No. | File | Pages | Description |
|-----|------|-------|-------------|
| 01 | [Chapter Name](./01-Chapter-Name.md) | P1-P5 | Brief description |
| 02 | [Chapter Name](./02-Chapter-Name.md) | P6-P10 | Brief description |
```

> **Note:** The table of contents format adapts to the user's language.

## Verification Standards

### Severity Levels

| Level | Definition | Examples |
|-------|-----------|----------|
| **High** | Data errors, conceptual errors, missing content | Wrong amounts, wrong percentages, entire paragraphs missing |
| **Medium** | Inconsistent terminology, inaccurate descriptions, structural errors | Incorrect proper nouns, misattributed fields |
| **Low** | Punctuation, formatting, minor wording differences | Exclamation mark count, spacing differences |

### Verification Report Format

```markdown
## Verification Report: {file name}

### Issues
| # | Location | Type | Markdown Content | Correct PDF Content | Severity |
|---|----------|------|-----------|-------------------|----------|
| 1 | Line X | Typo | "Markdown text" | "PDF text" | High/Medium/Low |

### Confirmed Correct
- [List confirmed correct sections]
```

## Agent Distribution Strategy

### Convert Stage
- Group by page range, with no more than 15 pages per group
- Each agent handles one group, running in parallel
- Documents exceeding 40 pages must be split into at least 3 groups

### Verify Stage
- Grouping follows the same approach as the convert stage
- Each agent must cross-reference three sources simultaneously: Markdown + screenshots + extracted text
- Only report items with issues

### Fix-Verify Loop
- Group by file, with each agent responsible for 1-3 Markdown files
- Re-verify immediately after each fix
- Loop continues until zero issues remain or the limit is reached
- **Maximum of 5 rounds** of fix-verify cycles per file
- If issues remain after reaching the limit, report them to the user
