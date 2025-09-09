from fastapi import APIRouter, Body, Query
from models.document import Document, ContentType
from services.opensearch_service import add_document, search_documents

router = APIRouter()


@router.post("/add/",
             summary="Add the document to OpenSearch",
             description="Endpoint for document adding to OpenSearch index",
             responses={
              200: {
                  "description": "Document added successfully",
                  "content": {
                      "application/json": {
                          "example": {
                              "_index": "documents",
                              "_id": "abcdef123456",
                              "_version": 1,
                              "result": "created"
                          }
                      }
                  }
              },
              409: {
                  "description": "Document with the id already exists",
                  "content": {
                      "application/json": {
                          "example": {"detail": "Document already exists"}
                      }
                  }
              },
              500: {
                  "description": "OpenSearch ore server error",
                  "content": {
                      "application/json": {
                          "example": {"detail": "<error message>"}
                      }
                  }
              }
             }
          )
async def add(
        doc: Document = Body(
        ...,
            examples={
                "example_1": {
                    "summary": "Document example",
                    "description": "Document",
                    "value": {
                        "title": "Title example",
                        "content": "Content example",
                        "content_type": "letter"
                    }
                }
            })):
    """
    Adds the document to OpenSearch index
    """
    return await add_document(doc)


@router.get("/search/",
            summary="Search documents at OpenSearch",
            description="Searches the documents by keyword in title & content"
                        " with optional filtration by content_type",
            responses={
             200: {
                 "description": "List of found documents",
                 "content": {
                     "application/json": {
                         "example": [
                             {
                                 "title": "Document 1",
                                 "content": "Document content 1",
                                 "content_type": "report"
                             },
                             {
                                 "title": "Document 2",
                                 "content": "Document content 2",
                                 "content_type": "note"
                             }
                         ]
                     }
                 }
             },
             422: {
                 "description": "Validation error of query parameters",
                 "content": {
                     "application/json": {
                         "example": {
                             "detail": [
                                 {
                                     "loc": ["query", "content_type"],
                                     "msg": "value isn't a valid enum member",
                                     "type": "type_error.enum"
                                 }
                             ]
                         }
                     }
                 }
             },
             500: {
                 "description": "Server or OpenSearch error",
                 "content": {
                     "application/json": {
                         "example": {"detail": "<error message>"}
                     }
                 }
             }
            }
         )
async def search(
    query: str = Query(..., description="Keyword for searching"),
        content_type: ContentType | None = Query(
            None,
            description="Filter by document type"
        )
):
    return await search_documents(query, content_type)
