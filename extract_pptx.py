#!/usr/bin/env python3
from pptx import Presentation
import sys

def extract_text_from_pptx(pptx_path):
    """Extract all text from a PowerPoint presentation."""
    prs = Presentation(pptx_path)

    text_content = []

    for slide_num, slide in enumerate(prs.slides, start=1):
        text_content.append(f"\n{'='*80}")
        text_content.append(f"SLIDE {slide_num}")
        text_content.append(f"{'='*80}\n")

        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text.strip():
                text_content.append(shape.text)

            # Check for text in tables
            if shape.has_table:
                table = shape.table
                for row in table.rows:
                    row_text = []
                    for cell in row.cells:
                        if cell.text.strip():
                            row_text.append(cell.text.strip())
                    if row_text:
                        text_content.append(" | ".join(row_text))

        text_content.append("")

    return "\n".join(text_content)

if __name__ == "__main__":
    pptx_path = sys.argv[1] if len(sys.argv) > 1 else "/vercel/sandbox/uploads/13_NOV_25-UIS_-_Flagship_event_CU_INNOVFEST_2026[1].pptx"

    try:
        text = extract_text_from_pptx(pptx_path)
        print(text)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
