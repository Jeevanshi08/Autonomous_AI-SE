from qdrant_client import QdrantClient, models

COLLECTION_NAME = "software_engineering_knowledge"
VECTOR_SIZE = 3072


def initialize_qdrant() -> QdrantClient:
    client = QdrantClient(url="http://localhost:6333")

    if not client.collection_exists(COLLECTION_NAME):
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=VECTOR_SIZE,
                distance=models.Distance.COSINE,
            ),
        )

    return client


def create_payload_indexes(client: QdrantClient) -> None:
    indexes = {
        "user_id": models.PayloadSchemaType.KEYWORD,
        "document_type": models.PayloadSchemaType.KEYWORD,
        "created_at": models.PayloadSchemaType.DATETIME,
    }

    for field_name, field_schema in indexes.items():
        client.create_payload_index(
            collection_name=COLLECTION_NAME,
            field_name=field_name,
            field_schema=field_schema,
            wait=True,
        )
