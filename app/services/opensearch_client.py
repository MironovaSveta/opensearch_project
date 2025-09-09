from opensearchpy import OpenSearch

INDEX_NAME = "documents"

# Set OpenSearch client
client = OpenSearch(
    hosts=[{"host": "opensearch", "port": 9200}],
    use_ssl=False,
    verify_certs=False
)


def create_index_if_not_exists():
    """Creates index if doesnt exist"""
    if not client.indices.exists(index=INDEX_NAME):
        mapping = {
            "mappings": {
                "properties": {
                    "title": {"type": "text"},
                    "content": {"type": "text"},
                    "content_type": {"type": "keyword"}  # фильтр
                }
            }
        }
        client.indices.create(index=INDEX_NAME, body=mapping)
        print(f"Index '{INDEX_NAME}' created")
