import os
import json
from docx import Document

def extract_text_from_docx(docx_path):
    doc = Document(docx_path)
    full_text = []
    for para in doc.paragraphs:
        if para.text.strip():
            full_text.append(para.text.strip())
    return '\n'.join(full_text)

def extract_from_folder(folder_path):
    extracted = {}
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.docx'):
            path = os.path.join(folder_path, filename)
            text = extract_text_from_docx(path)
            extracted[filename] = text
            # Save each extracted text to a .json file
            out_path = os.path.splitext(path)[0] + '.json'
            with open(out_path, 'w') as f:
                json.dump({'filename': filename, 'text': text}, f, indent=2)
    return extracted

if __name__ == "__main__":
    # Extract all .docx files in the 'Docs' folder and save as .json
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Docs')
    results = extract_from_folder(folder)
    for fname, text in results.items():
        print(f"\n--- {fname} ---\n{text[:500]}\n...")
    print("\nExtraction complete. JSON files saved alongside each .docx file.")
