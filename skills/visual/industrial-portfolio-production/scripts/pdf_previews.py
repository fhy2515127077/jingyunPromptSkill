"""Render a portfolio PDF to a contact sheet, a vertical strip, or both."""
import argparse
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image
from pypdf import PdfReader


def render_pages(pdf, directory, width):
    count = len(PdfReader(pdf).pages)
    if not count:
        raise ValueError("PDF has no pages")
    prefix = directory / "page"
    subprocess.run(
        ["pdftoppm", "-cropbox", "-scale-to-x", str(width), "-scale-to-y", "-1",
         "-png", str(pdf), str(prefix)],
        check=True,
    )
    pages = sorted(directory.glob("page-*.png"), key=lambda p: int(p.stem.split("-")[-1]))
    numbers = [int(p.stem.split("-")[-1]) for p in pages]
    if numbers != list(range(1, count + 1)):
        raise ValueError(f"Expected {count} pages, found page numbers {numbers}")
    return pages


def compose(pages, destination, width, columns, gap):
    columns = min(columns, len(pages))
    sizes = []
    for path in pages:
        with Image.open(path) as page:
            sizes.append((width, max(1, round(page.height * width / page.width))))
    rows = [sizes[i:i + columns] for i in range(0, len(sizes), columns)]
    row_heights = [max(h for _, h in row) for row in rows]
    canvas_width = columns * width + (columns + 1) * gap
    canvas_height = sum(row_heights) + (len(rows) + 1) * gap
    jpeg = destination.suffix.lower() in {".jpg", ".jpeg"}
    if jpeg and max(canvas_width, canvas_height) > 65500:
        raise ValueError("Image exceeds JPEG dimensions. Choose PNG or a smaller width.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with Image.new("RGB", (canvas_width, canvas_height), "#ebeae7") as canvas:
        y = gap
        for i, path in enumerate(pages):
            column = i % columns
            x = gap + column * (width + gap)
            with Image.open(path) as page:
                if page.size == sizes[i]:
                    canvas.paste(page, (x, y))
                else:
                    with page.resize(sizes[i], Image.Resampling.LANCZOS) as scaled:
                        canvas.paste(scaled, (x, y))
            if column == columns - 1:
                y += row_heights[i // columns] + gap
        with tempfile.NamedTemporaryFile(dir=destination.parent, delete=False,
                                         suffix=destination.suffix) as handle:
            temporary = Path(handle.name)
        try:
            if jpeg:
                canvas.save(temporary, format="JPEG", quality=93, subsampling=0)
            else:
                canvas.save(temporary, format="PNG")
            os.replace(temporary, destination)
        finally:
            temporary.unlink(missing_ok=True)
    print(f"{destination} ({canvas_width} x {canvas_height}, {len(pages)} pages)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--sheet", type=Path, help="contact-sheet output (JPEG or PNG)")
    parser.add_argument("--long", type=Path, help="vertical-strip output (JPEG or PNG)")
    parser.add_argument("--width", type=int, default=1200, help="vertical-strip width in pixels")
    parser.add_argument("--columns", type=int, default=3, help="contact-sheet columns")
    parser.add_argument("--thumb-width", type=int, default=400, help="contact-sheet tile width")
    args = parser.parse_args()
    outputs = [path.resolve() for path in (args.sheet, args.long) if path]
    if not outputs or len(set(outputs)) != len(outputs):
        parser.error("Choose --sheet, --long, or two different output paths")
    if any(path.suffix.lower() not in {".png", ".jpg", ".jpeg"} for path in outputs):
        parser.error("Output paths must end with .png, .jpg, or .jpeg")
    if not args.pdf.is_file() or args.pdf.resolve() in outputs:
        parser.error("Provide an existing PDF distinct from the output paths")
    if min(args.width, args.columns, args.thumb_width) < 1:
        parser.error("Widths and column count must be positive")
    if not shutil.which("pdftoppm"):
        parser.error("Install Poppler and add pdftoppm to PATH")
    render_width = max(args.width if args.long else 0, args.thumb_width if args.sheet else 0)
    with tempfile.TemporaryDirectory() as directory:
        pages = render_pages(args.pdf.resolve(), Path(directory), render_width)
        if args.sheet:
            compose(pages, args.sheet, args.thumb_width, args.columns, gap=12)
        if args.long:
            compose(pages, args.long, args.width, columns=1, gap=0)


if __name__ == "__main__":
    main()
