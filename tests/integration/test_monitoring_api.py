from __future__ import annotations

import asyncio
from pathlib import Path
from unittest.mock import Mock

import pytest
from httpx import ASGITransport, AsyncClient
from starlette.routing import Route

from vora_adip.app.core.config import Settings
from vora_adip.app.main import app, create_app
from vora_adip.pipelines.models.favorita_bundle_inference import FavoritaBundlePredictor

EXPECTED_METRIC_FAMILIES = (
    "edip_http_requests_total",
    "edip_http_request_duration_seconds",
    "edip_http_requests_in_progress",
    "edip_workflow_runs_total",
    "edip_rag_requests_total",
    "edip_forecast_requests_total",
)


def test_app_main_imports_successfully() -> None:
    assert app is not None


@pytest.fixture
def inline_route_dispatch(monkeypatch: pytest.MonkeyPatch) -> None:
    async def run_inline(function, *args, **kwargs):
        return function(*args, **kwargs)

    # Exercise ASGI routing and lifespan without a cross-thread test transport.
    monkeypatch.setattr("fastapi.routing.run_in_threadpool", run_inline)


@pytest.mark.usefixtures("inline_route_dispatch")
def test_forecast_entry_point_with_stub_predictor(tmp_path: Path) -> None:
    bundle_path = tmp_path / "stub-bundle"
    predictor = Mock(spec=FavoritaBundlePredictor)
    predictor.predict.return_value = [3.0, 1.0]
    loader = Mock(return_value=predictor)
    settings = Settings(app_env="test", favorita_model_bundle_path=bundle_path)
    application = create_app(settings, predictor_loader=loader)

    async def check_forecast() -> None:
        async with (
            application.router.lifespan_context(application),
            AsyncClient(
                transport=ASGITransport(app=application), base_url="http://testserver"
            ) as api,
        ):
            assert (await api.get("/health")).status_code == 200
            ready = await api.get("/ready")
            assert ready.json()["favorita_predictor_loaded"] is True
            response = await api.post(
                "/api/v1/forecast", json={"rows": [{"x": 3}, {"x": 1}]}
            )
            assert response.status_code == 200
            assert response.json() == {"predictions": [3.0, 1.0]}

    asyncio.run(check_forecast())
    loader.assert_called_once_with(bundle_path)


def test_exactly_one_metrics_route_is_registered() -> None:
    metrics_routes = [
        route
        for route in app.routes
        if isinstance(route, Route) and route.path == "/metrics"
    ]

    assert len(metrics_routes) == 1


@pytest.mark.usefixtures("inline_route_dispatch")
def test_metrics_endpoint_exposes_active_prometheus_families() -> None:
    async def get_metrics():
        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://testserver"
        ) as api:
            return await api.get("/metrics")

    response = asyncio.run(get_metrics())

    assert response.status_code == 200

    content_type = response.headers["content-type"].lower()
    assert content_type.startswith("text/plain")

    for metric_family in EXPECTED_METRIC_FAMILIES:
        assert metric_family in response.text
