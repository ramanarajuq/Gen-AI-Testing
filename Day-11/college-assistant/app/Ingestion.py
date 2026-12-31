from pathlib import Path
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_DIR = BASE_DIR / "vectorstore"


def load_documents():
    if not DATA_DIR.exists():
        raise FileNotFoundError("Data folder not found!")

    documents = []
    for file_path in DATA_DIR.glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")
        if text.strip():
            documents.append(Document(
                page_content=text,
                metadata={"source": file_path.name, "file_type": "txt"},
            ))
    return documents


def create_vectorstore():
    documents = load_documents()
    if not documents:
        raise ValueError("No documents found in data folder!")

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # remove old chunks so re-running doesn't duplicate them
    Chroma(persist_directory=str(DB_DIR),
           embedding_function=embeddings).delete_collection()

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(DB_DIR),
    )

    print("Vector database created successfully!")
    print("Total documents:", len(documents))
    print("Total chunks:", len(chunks))
    return vectorstore


if __name__ == "__main__":
    create_vectorstore()
