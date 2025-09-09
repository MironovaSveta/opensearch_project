from app.routes.documents import add_document
from app.models.document import Document
from app.routes.metrics import metrics
from app.services.opensearch_client import client
import pytest
from unittest.mock import MagicMock


def test_metrics_up(monkeypatch):
    monkeypatch.setattr(client, "ping", lambda: True)
    monkeypatch.setattr(client.indices, "exists", lambda index: True)

    response = metrics()
    content = response.body.decode()
    assert "opensearch_up 1.0" in content
    assert "opensearch_index_exists 1.0" in content


@pytest.mark.asyncio
async def test_add_document(monkeypatch):
    mock_index = MagicMock(return_value={"result": "created"})
    monkeypatch.setattr(client, "index", mock_index)

    doc = Document(title="Test", content="Content", content_type="report")
    await add_document(doc)
    mock_index.assert_called_once()
