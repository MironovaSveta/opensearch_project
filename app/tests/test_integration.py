from fastapi.testclient import TestClient
import pytest

from app.main import app
from app.services.opensearch_client import INDEX_NAME
from app.services.opensearch_client import client


@pytest.fixture(scope="module")
def test_client():
    """Fixture for TestClient"""
    with TestClient(app) as c:
        yield c


@pytest.fixture(autouse=True)
def cleanup_index():
    """Remove all the documents before each test"""
    yield
    if client.indices.exists(index=INDEX_NAME):
        client.delete_by_query(index=INDEX_NAME,
                               body={"query": {"match_all": {}}})


def test_add_and_search_document(test_client):
    doc = {
        "title": "Integration Test",
        "content": "Some content",
        "content_type": "report"
    }

    response = test_client.post("/add/", json=doc)
    assert response.status_code == 200
    data = response.json()
    assert data["result"] in ("created", "updated")

    # Index explicitely
    client.indices.refresh(index=INDEX_NAME)

    # Second attempt to add the same document → 409
    response2 = test_client.post("/add/", json=doc)
    assert response2.status_code == 409

    # Search
    search_resp = test_client.get("/search/", params={"query": "Integration"})
    assert search_resp.status_code == 200
    results = search_resp.json()
    assert any(d["title"] == "Integration Test" for d in results)
