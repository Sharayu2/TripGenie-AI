
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

from rag.document_loader import (
    load_travel_documents,
    split_travel_documents
)


# Load API key from .env
load_dotenv()

# Check API key
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OpenAI API key not found in .env file")


# ChromaDB storage location
DB_PATH = Path(__file__).resolve().parent.parent / "chroma_db"


# OpenAI embedding model
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


def create_vector_database():

    # Load travel guide documents
    documents = load_travel_documents()

    # Split documents into chunks
    chunks = split_travel_documents(documents)

    print("Total chunks:", len(chunks))

    # Create ChromaDB database
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name="travel_guides",
        persist_directory=str(DB_PATH)
    )

    print("Travel guide vectors stored successfully!")

    return vector_store


if __name__ == "__main__":

    create_vector_database()
