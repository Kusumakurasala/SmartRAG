import os
import fitz  # PyMuPDF
from bs4 import BeautifulSoup

SUPPORTED_EXTENSIONS = [".pdf", ".html", ".htm", ".md"]


def read_pdf(file_path):
    text = ""
    pdf = fitz.open(file_path)

    for page in pdf:
        text += page.get_text()

    pdf.close()
    return text


def read_html(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        soup = BeautifulSoup(file, "html.parser")
        return soup.get_text(separator=" ")


def read_markdown(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def load_documents(folder_path):
    documents = []

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()

            if ext not in SUPPORTED_EXTENSIONS:
                continue

            full_path = os.path.join(root, file)

            try:
                if ext == ".pdf":
                    text = read_pdf(full_path)
                elif ext in [".html", ".htm"]:
                    text = read_html(full_path)
                elif ext == ".md":
                    text = read_markdown(full_path)

                documents.append({
                    "file_name": file,
                    "path": full_path,
                    "text": text
                })

                print(f"Loaded: {file}")

            except Exception as e:
                print(f"Error reading {file}: {e}")

    return documents


if __name__ == "__main__":
    docs = load_documents("data/raw_documents")

    print(f"\nTotal Documents: {len(docs)}")

    for doc in docs:
        print("-" * 40)
        print(doc["file_name"])
        print(doc["text"][:300])