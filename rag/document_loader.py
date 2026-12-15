
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


# Folder containing travel guide PDFs
folder_path = Path("data/travel_guides")


# Load PDF documents
def load_travel_documents():

    documents = []

    for file in folder_path.glob("*.pdf"):

        loader = PyPDFLoader(str(file))

        pdf_docs = loader.load()

        for doc in pdf_docs:
            doc.metadata["destination"] = file.stem.title()

        documents.extend(pdf_docs)

    return documents


# Split documents into chunks
def split_travel_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    return chunks


# Test the document loader
if __name__ == "__main__":

    documents = load_travel_documents()

    chunks = split_travel_documents(documents)

    print("Total pages loaded:", len(documents))
    print("Total chunks created:", len(chunks))

    print("\nSample chunk:")
    print(chunks[0].page_content)

    print("\nSample metadata:")
    print(chunks[0].metadata)
