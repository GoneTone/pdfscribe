"""
PDF Extract — Extract page images and text from a PDF file.

Usage:
    python pdf-extract.py <pdf_path> [--output <output_dir>] [--dpi <dpi>]

Output structure:
    <output_dir>/
    ├── images/
    │   ├── page_01.png
    │   └── page_02.png
    ├── texts/
    │   ├── page_01.txt
    │   └── page_02.txt
    └── embedded/
        ├── page_03_img_01.png
        └── page_15_img_01.jpg

Dependencies (auto-installed, no system tools needed):
    - pypdf (text extraction + embedded images)
    - pypdfium2 (page rendering, bundles pdfium engine)
    - Pillow (image handling)
"""

import argparse
import subprocess
import sys
from pathlib import Path


def ensure_dependencies():
    """Check and install Python dependencies if missing."""
    missing = []
    try:
        import pypdf  # noqa: F401
    except ImportError:
        missing.append("pypdf")
    try:
        import pypdfium2  # noqa: F401
    except ImportError:
        missing.append("pypdfium2")
    try:
        from PIL import Image  # noqa: F401
    except ImportError:
        missing.append("Pillow")

    if missing:
        print(f"Installing missing dependencies: {', '.join(missing)}")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", *missing, "-q"],
        )


def extract_text(pdf_path: Path, texts_dir: Path):
    """Extract text from each page using pypdf."""
    from pypdf import PdfReader

    reader = PdfReader(str(pdf_path))
    total = len(reader.pages)
    print(f"Extracting text from {total} pages...")

    for i, page in enumerate(reader.pages):
        page_num = i + 1
        text = page.extract_text() or ""
        output_file = texts_dir / f"page_{page_num:02d}.txt"
        output_file.write_text(text, encoding="utf-8")

    print(f"Text extraction complete: {total} pages → {texts_dir}")


def extract_embedded_images(pdf_path: Path, embedded_dir: Path):
    """Extract embedded images (logos, charts, photos) from PDF pages using pypdf."""
    from pypdf import PdfReader

    reader = PdfReader(str(pdf_path))
    total_images = 0
    print("Extracting embedded images from PDF...")

    for i, page in enumerate(reader.pages):
        page_num = i + 1
        try:
            if not hasattr(page, "images") or not page.images:
                continue
            for j, image in enumerate(page.images):
                img_num = j + 1
                # Determine file extension from image name or default to png
                ext = Path(image.name).suffix.lower() if image.name else ".png"
                if ext not in (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tiff"):
                    ext = ".png"
                output_file = embedded_dir / f"page_{page_num:02d}_img_{img_num:02d}{ext}"
                output_file.write_bytes(image.data)
                total_images += 1
        except Exception as e:
            print(f"  Warning: Could not extract images from page {page_num}: {e}")

    print(f"Embedded image extraction complete: {total_images} images → {embedded_dir}")


def extract_page_images(pdf_path: Path, images_dir: Path, dpi: int = 200):
    """Render each PDF page to PNG using pypdfium2 (no system dependencies)."""
    import pypdfium2 as pdfium

    print(f"Rendering PDF pages to images (DPI={dpi})...")

    pdf = pdfium.PdfDocument(str(pdf_path))
    total = len(pdf)

    for i in range(total):
        page_num = i + 1
        page = pdf[i]
        # Scale factor: 72 DPI is default, so scale = dpi / 72
        scale = dpi / 72
        bitmap = page.render(scale=scale)
        pil_image = bitmap.to_pil()
        output_file = images_dir / f"page_{page_num:02d}.png"
        pil_image.save(str(output_file), "PNG")

    pdf.close()
    print(f"Page image rendering complete: {total} pages → {images_dir}")


def main():
    parser = argparse.ArgumentParser(
        description="Extract page images and text from a PDF file.",
    )
    parser.add_argument("pdf_path", help="Path to the PDF file")
    parser.add_argument(
        "--output",
        help="Output directory (default: docs/pdfscribe/<pdf-name>/extracts)",
    )
    parser.add_argument(
        "--dpi",
        type=int,
        default=200,
        help="DPI for page images (default: 200)",
    )
    args = parser.parse_args()

    pdf_path = Path(args.pdf_path).resolve()
    if not pdf_path.exists():
        print(f"Error: PDF file not found: {pdf_path}")
        sys.exit(1)

    if not pdf_path.suffix.lower() == ".pdf":
        print(f"Error: Not a PDF file: {pdf_path}")
        sys.exit(1)

    # Determine output directory
    pdf_name = pdf_path.stem
    if args.output:
        output_dir = Path(args.output).resolve()
    else:
        output_dir = Path.cwd() / "docs" / "pdfscribe" / pdf_name / "extracts"

    images_dir = output_dir / "images"
    texts_dir = output_dir / "texts"
    embedded_dir = output_dir / "embedded"

    # Create directories
    images_dir.mkdir(parents=True, exist_ok=True)
    texts_dir.mkdir(parents=True, exist_ok=True)
    embedded_dir.mkdir(parents=True, exist_ok=True)

    # Check and install dependencies (pure pip, no system tools needed)
    ensure_dependencies()

    # Extract
    extract_text(pdf_path, texts_dir)
    extract_page_images(pdf_path, images_dir, args.dpi)
    extract_embedded_images(pdf_path, embedded_dir)

    embedded_count = len(list(embedded_dir.glob("*")))
    print(f"\nDone! Output: {output_dir}")
    print(f"  Images:   {images_dir} ({len(list(images_dir.glob('*.png')))} files)")
    print(f"  Texts:    {texts_dir} ({len(list(texts_dir.glob('*.txt')))} files)")
    print(f"  Embedded: {embedded_dir} ({embedded_count} files)")


if __name__ == "__main__":
    main()
