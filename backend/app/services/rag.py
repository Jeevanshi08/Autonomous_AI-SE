from pathlib import Path

from llama_index.core import Document, Settings, StorageContext, VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.vector_stores import MetadataFilter, MetadataFilters
from llama_index.vector_stores.qdrant import QdrantVectorStore
from qdrant_client import QdrantClient

from app.services.embeddings import get_embedding_model
from app.services.vector_store import COLLECTION_NAME, initialize_qdrant


Settings.node_parser = SentenceSplitter(chunk_size=512, chunk_overlap=50)


def ingest_text(
    text: str,
    user_id: str,
    document_type: str = "text",
    filename: str = "input.txt",
) -> int:
    if not text.strip():
        raise ValueError("Document text cannot be empty")

    client: QdrantClient = initialize_qdrant()

    vector_store = QdrantVectorStore(
        client=client,
        collection_name=COLLECTION_NAME,
    )

    document = Document(
        text=text,
        metadata={
            "user_id": user_id,
            "document_type": document_type,
            "filename": filename,
        },
    )

    storage_context = StorageContext.from_defaults(
        vector_store=vector_store
    )

    nodes = Settings.node_parser.get_nodes_from_documents([document])

    VectorStoreIndex(
        nodes,
        storage_context=storage_context,
        embed_model=get_embedding_model(),
    )

    return len(nodes)


def retrieve_context(
    query: str,
    user_id: str,
    top_k: int = 3,
) -> list[str]:
    if not query.strip():
        raise ValueError("Search query cannot be empty")

    client = initialize_qdrant()

    vector_store = QdrantVectorStore(
        client=client,
        collection_name=COLLECTION_NAME,
    )

    index = VectorStoreIndex.from_vector_store(
        vector_store=vector_store,
        embed_model=get_embedding_model(),
    )

    retriever = index.as_retriever(
        similarity_top_k=top_k,
        filters=MetadataFilters(
            filters=[MetadataFilter(key="user_id", value=user_id)]
        ),
    )

    results = retriever.retrieve(query)

    return [result.node.get_content() for result in results]
