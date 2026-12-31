from functools import lru_cache
from pathlib import Path
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

BASE_DIR = Path(__file__).resolve().parent.parent
DB_DIR = BASE_DIR / "vectorstore"


@lru_cache(maxsize=1)
def get_vectorstore():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    return Chroma(persist_directory=str(DB_DIR),
                  embedding_function=embeddings)


def retrieve_documents(question):
    if not DB_DIR.exists():
        raise FileNotFoundError(
            "Vector database not found! Run Ingestion.py first."
        )
    return get_vectorstore().similarity_search(question, k=3)


def get_context(question):
    results = retrieve_documents(question)
    context = "\n\n".join(doc.page_content for doc in results)
    sources = list({doc.metadata.get("source", "Unknown") for doc in results})
    return context, sources


if __name__ == "__main__":
    context, sources = get_context(input("Ask a college question: "))
    print("\nRetrieved Information:")
    print(context)
    print("\nSources:", ", ".join(sources))
