
from pathlib import Path
from langchain_core.documents import Document

def load_documents(data_dir="data"):
    documents = []
    data_path = Path(data_dir)

    # check
    if not data_path.exists():
        raise FileNotFoundError("Data not found!")

    # Load text data
    for file_path in data_path.glob("*.txt"):
        
        text = file_path.read_text(encoding="utf-8")

        # check
        if text.strip():
            docs = Document(
                page_content=text,
                metadata={
                    "source": file_path.name,
                    "file_type": "txt",
                    "author": "RT",
                    "created_at": "2026-12-30"
                }
            )

            documents.append(docs)

    return documents
