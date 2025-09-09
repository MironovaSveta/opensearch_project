# OpenSearch and backend running

docker compose up -d --build

Swagger
http://localhost:8000/docs

# Monitoring

Example:

curl -X 'GET' \
  'http://localhost:8000/metrics/' \
  -H 'accept: application/json'

Code 200
Response body
Download
# HELP opensearch_up OpenSearch reachable (1=up,0=down)
# TYPE opensearch_up gauge
opensearch_up 1.0
# HELP opensearch_index_exists Index documents exists (1=yes,0=no)
# TYPE opensearch_index_exists gauge
opensearch_index_exists 1.0

# Linter, unit and integration testing

docker compose -f docker-compose.test.yml up --build -d
docker compose -f docker-compose.test.yml logs -f web

Results:

web  | ============================= test session starts ==============================
web  | platform linux -- Python 3.11.13, pytest-8.4.2, pluggy-1.6.0 -- /usr/local/bin/python3.11
web  | cachedir: .pytest_cache
web  | rootdir: /app
web  | plugins: anyio-4.10.0, asyncio-1.1.0
web  | asyncio: mode=Mode.STRICT, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
web  | collecting ... collected 3 items
web  | 
web  | tests/test_integration.py::test_add_and_search_document PASSED           [ 33%]
web  | tests/test_unit.py::test_metrics_up PASSED                               [ 66%]
web  | tests/test_unit.py::test_add_document PASSED                             [100%]
web  | 
web  | ============================== 3 passed in 1.35s ===============================

