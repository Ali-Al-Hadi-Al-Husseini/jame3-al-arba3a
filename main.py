import pdfplumber
import json
import os
import pdfplumber
import json
import arabic_reshaper
from bidi.algorithm import get_display
# Define the folder containing your books

def fix_arabic(text):
    if not text:
        return ""
    # 1. Reshape the characters so they connect correctly
    reshaped_text = arabic_reshaper.reshape(text)
    # 2. Fix the direction (Right-to-Left)
    bidi_text = get_display(reshaped_text)
    return bidi_text

folder_path = './'
all_books_data = ["2.pdf"]

# Loop through every file in the folder
for filename in os.listdir(folder_path):
    if filename.endswith(".pdf"):
        book_path = os.path.join(folder_path, filename)
        
        book_entry = {
            "book_title": filename,
            "metadata_header": "",
            "pages": []
        }

        with pdfplumber.open(book_path) as pdf:
            # 1. Extract Metadata from first two pages (index 0 and 1)
            metadata_pages = pdf.pages[:2]
            for page in metadata_pages:
                text = page.extract_text()
                text = fix_arabic(text)
                if text:
                    book_entry["metadata_header"] += text + "\n"

            # 2. Extract remaining pages (starting from index 2 / page 3)
            content_pages = pdf.pages[2:]
            for i, page in enumerate(content_pages):
                text = page.extract_text()
                text = fix_arabic(text)
                # Page number is index + 3 (since we started at the 3rd page)
                book_entry["pages"].append({
                    "page_number": i + 3,
                    "content": text if text else ""
                })

        all_books_data.append(book_entry)

# 3. Save the final list to a JSON file
with open("library_data.json", "w", encoding="utf-8") as f:
    json.dump(all_books_data, f,ensure_ascii=False, indent=4)

print("JSON file created successfully!")