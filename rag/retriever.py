
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma


# Load environment variables
load_dotenv()


# ChromaDB folder
DB_PATH = Path("chroma_db")


# Create embeddings
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


# Connect to existing ChromaDB
vector_store = Chroma(
    collection_name="travel_guides",
    embedding_function=embeddings,
    persist_directory=str(DB_PATH)
)


# Retrieve relevant travel information
def retrieve_travel_info(query, destination):

    results = vector_store.similarity_search(
        query=query,
        k=4,
        filter={
            "destination": destination.strip().title()
        }
    )

    if not results:
        return "No relevant travel information found."

    context = "\n\n".join(
        doc.page_content for doc in results
    )

    return context


# Test the retriever
if __name__ == "__main__":

    result = retrieve_travel_info(
        query="Best beaches and local food",
        destination="Goa"
    )

    print("\nRetrieved Travel Information:\n")
    print(result)
