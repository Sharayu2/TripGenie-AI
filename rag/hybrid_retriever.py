
from rag.retriever import retrieve_travel_info


def get_travel_context(query, destination):

    # Search local travel guides
    result = retrieve_travel_info(
        query=query,
        destination=destination
    )

    # Check whether guide information was found
    if result == "No relevant travel information found.":

        return {
            "source": "LLM Knowledge",
            "context": "",
            "message": (
                f"No local guide found for {destination}. "
                "Use general LLM knowledge to prepare "
                "travel recommendations."
            )
        }

    # Return retrieved guide information
    return {
        "source": "ChromaDB",
        "context": result,
        "message": "Travel information retrieved from local guides."
    }


# Test
if __name__ == "__main__":

    destination = input("Enter destination: ")
    query = input("Enter your travel question: ")

    result = get_travel_context(query, destination)

    print("\nSource:", result["source"])
    print("Message:", result["message"])
    print("\nContext:", result["context"])
