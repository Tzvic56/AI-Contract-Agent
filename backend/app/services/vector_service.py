from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# Local Chroma DB path
CHROMA_PATH = "chroma_db"

# Embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)


def store_document(text: str, metadata: dict):

    """
    Split text into chunks
    and store in ChromaDB
    """

    chunks = text_splitter.split_text(text)

    documents = []
    metadatas = []

    for i, chunk in enumerate(chunks):

        documents.append(chunk)

        metadatas.append({
            "source": metadata.get("source"),
            "chunk_id": i
        })

    vectorstore = Chroma.from_texts(
        texts=documents,
        embedding=embedding_model,
        metadatas=metadatas,
        persist_directory=CHROMA_PATH
    )

    return {
        "chunks_created": len(chunks)
    }