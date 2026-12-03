# -*- coding: utf-8 -*-
"""冒烟测试：应用可导入、OpenAPI 可生成、基础端点可响应。

不依赖任何外部服务（DB/Redis/上游），只验证 FastAPI 应用本身能起。
2026-12-03 审计 P2-11：此前零测试（公开仓 + 对外 API 服务）。
注意：断言走「行为」（端点响应/schema 内容），不遍历 app.routes——
fastapi ≥0.137 的 include_router 返回 _IncludedRouter 包装对象，
无 .path 属性，遍历写法跨版本会碎（2026-12-03 CI 实证）。
"""

from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_health_endpoint_responds():
    resp = client.get("/api/health")
    assert resp.status_code == 200
    body = resp.json()
    assert isinstance(body, dict)


def test_openapi_schema_contains_public_routes():
    resp = client.get("/api/openapi.json")
    assert resp.status_code == 200
    schema = resp.json()
    assert "/api/health" in schema["paths"]
    assert "/api/public/articles" in schema["paths"]


def test_docs_page_served():
    resp = client.get("/api/docs")
    assert resp.status_code == 200
