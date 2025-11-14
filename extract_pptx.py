from pptx import Presentation
import json

# Load the presentation
prs = Presentation('/vercel/sandbox/uploads/13_NOV_25-UIS_-_Flagship_event_CU_INNOVFEST_2026[1].pptx')

# Extract all text from slides
slides_content = []

for slide_num, slide in enumerate(prs.slides, 1):
    slide_text = []
    
    # Extract text from shapes
    for shape in slide.shapes:
        if hasattr(shape, "text"):
            if shape.text.strip():
                slide_text.append(shape.text.strip())
        
        # Extract text from tables
        if shape.has_table:
            for row in shape.table.rows:
                row_text = []
                for cell in row.cells:
                    if cell.text.strip():
                        row_text.append(cell.text.strip())
                if row_text:
                    slide_text.append(" | ".join(row_text))
    
    if slide_text:
        slides_content.append({
            'slide_number': slide_num,
            'content': slide_text
        })

# Print the extracted content
for slide in slides_content:
    print(f"\n{'='*80}")
    print(f"SLIDE {slide['slide_number']}")
    print('='*80)
    for text in slide['content']:
        print(text)

# Save to JSON for further processing
with open('/vercel/sandbox/pptx_content.json', 'w', encoding='utf-8') as f:
    json.dump(slides_content, f, indent=2, ensure_ascii=False)

print(f"\n\nTotal slides extracted: {len(slides_content)}")
print("Content saved to pptx_content.json")
