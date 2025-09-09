import asyncio
from hashlib import sha256
from fastapi import HTTPException
from opensearchpy import ConflictError
from services.opensearch_client import client, INDEX_NAME
from models.document import Document, ContentType


def add_document_sync(doc: Document):
    doc_id = sha256(f"{doc.title}-{doc.content}".encode()).hexdigest()

    try:
        response = client.index(
            index=INDEX_NAME,
            id=doc_id,
            body=doc.model_dump(),
            op_type="create"
        )
        return response
    except ConflictError:
        raise HTTPException(
            status_code=409,
            detail="Document already exists"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"OpenSearch error: {str(e)}"
        )


async def add_document(doc: Document):
    return await asyncio.to_thread(add_document_sync, doc)


def search_documents_sync(query: str, content_type: ContentType | None):
    must = [
        {"multi_match": {"query": query, "fields": ["title", "content"]}}
    ]
    if content_type:
        must.append({"term": {"content_type": content_type}})

    search_body = {"query": {"bool": {"must": must}}}
    result = client.search(index=INDEX_NAME, body=search_body)

    return [
        {
            "title": hit["_source"]["title"],
            "content": hit["_source"]["content"],
            "content_type": hit["_source"]["content_type"],
        }
        for hit in result["hits"]["hits"]
    ]


async def search_documents(query: str, content_type: ContentType | None):
    return await asyncio.to_thread(search_documents_sync, query, content_type)
