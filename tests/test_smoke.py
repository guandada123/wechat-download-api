# -*- coding: utf-8 -*-
"""冒烟测试：应用可导入、OpenAPI 可生成、基础端点可响应。

不依赖任何外部服务（DB/Redis/上游），只验证 FastAPI 应用本身能起。
2026-12-03 审计 P2-11：此前零测试（公开仓 + 对外 API 服务）。
"""

from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_app_imports_and_routes_registered():
    paths = {r.path for r in app.routes if hasattr(r, "path")}
    assert "/api/health" in paths
    assert "/api/public/articles" in paths


def test_openapi_schema_generates():
    resp = client.get("/api/openapi.json")
    assert resp.status_code == 200
    schema = resp.json()
    assert "/api/health" in schema["paths"]


def test_health_endpoint_responds():
    resp = client.get("/api/health")
    assert resp.status_code == 200
    body = resp.json()
    assert isinstance(body, dict)
