from fastapi import APIRouter, Response
from prometheus_client import (CollectorRegistry, CONTENT_TYPE_LATEST, Gauge,
                               generate_latest)
from services.opensearch_client import client, INDEX_NAME

router = APIRouter()


@router.get("/metrics/")
def metrics():
    """
    Collect metrics for Prometheus
    """
    registry = CollectorRegistry()
    g_status = Gauge('opensearch_up', 'OpenSearch reachable (1=up,0=down)',
                     registry=registry)
    g_index = Gauge('opensearch_index_exists',
                    f'Index {INDEX_NAME} exists (1=yes,0=no)',
                    registry=registry)

    try:
        g_status.set(1 if client.ping() else 0)
        g_index.set(1 if client.indices.exists(index=INDEX_NAME) else 0)
    except Exception:
        g_status.set(0)
        g_index.set(0)

    return Response(content=generate_latest(registry),
                    media_type=CONTENT_TYPE_LATEST)
