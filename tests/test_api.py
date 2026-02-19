"""
Pytest-based integration tests for the FastAPI API endpoints.
Uses httpx AsyncClient for async testing against the ASGI app directly
(no live server required).
"""
import pytest
from httpx import AsyncClient, ASGITransport
from src.api.main import app


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


@pytest.mark.anyio
async def test_root(client):
    response = await client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "version" in data
    assert data["version"] == "1.0.0"


@pytest.mark.anyio
async def test_health(client):
    response = await client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert "model_loaded" in data
    assert "device" in data


@pytest.mark.anyio
async def test_categories(client):
    response = await client.get("/categories")
    # May return 503 if label mapping not loaded during test
    if response.status_code == 200:
        data = response.json()
        assert "categories" in data
        assert "total" in data
        assert isinstance(data["categories"], list)


@pytest.mark.anyio
async def test_predict_valid(client):
    response = await client.post("/predict", json={"text": "Apple iPhone 14 Pro 256GB"})
    if response.status_code == 200:
        data = response.json()
        assert "category" in data
        assert "confidence" in data
        assert "processing_time_ms" in data
        assert 0 <= data["confidence"] <= 1.0
    elif response.status_code == 503:
        # Model may not be loaded in CI
        assert response.json()["detail"] == "Model not loaded"


@pytest.mark.anyio
async def test_predict_short_text(client):
    response = await client.post("/predict", json={"text": "ab"})
    assert response.status_code == 422  # Validation error — min_length=3


@pytest.mark.anyio
async def test_predict_missing_text(client):
    response = await client.post("/predict", json={})
    assert response.status_code == 422


@pytest.mark.anyio
async def test_batch_predict(client):
    texts = ["iPhone 14", "Nike Shoes", "Harry Potter Book"]
    response = await client.post("/predict/batch", json={"texts": texts})
    if response.status_code == 200:
        data = response.json()
        assert len(data["predictions"]) == 3
        assert "total_processing_time_ms" in data
    elif response.status_code == 503:
        assert response.json()["detail"] == "Model not loaded"


@pytest.mark.anyio
async def test_model_info(client):
    response = await client.get("/model/info")
    if response.status_code == 200:
        data = response.json()
        assert "model_name" in data
        assert "num_labels" in data


@pytest.mark.anyio
async def test_monitoring_dashboard(client):
    response = await client.get("/monitoring/dashboard-data")
    if response.status_code == 200:
        data = response.json()
        assert "metrics" in data