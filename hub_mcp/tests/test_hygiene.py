# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 POULIDOR Audit & Développement (Valérian Poulidor)

"""Tests hygiène : VIA_HEADER immuable + signature explicite ``headers``.

- ``tools.VIA_HEADER`` doit être en lecture seule (MappingProxyType) : aucune
  mutation accidentelle ne doit pouvoir corrompre le marqueur d'origine.
- ``StandaloneHubClient.call_hub_endpoint`` doit accepter ``headers`` comme
  paramètre explicite (fusion avec les headers de base, le marqueur
  ``X-Hub-Via`` garde la priorité) au lieu de l'avaler dans ``**_kwargs``.
"""

import inspect
import sys
import os

# Ajouter le parent (hub-mcp/) au path, comme test_server.py
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

import pytest

from hub_mcp.tools import VIA_HEADER
from hub_mcp.standalone_client import StandaloneHubClient


def test_via_header_mapping_is_immutable():
    assert VIA_HEADER == {"X-Hub-Via": "hub-mcp"}
    with pytest.raises(TypeError):
        VIA_HEADER["x"] = 1


def test_call_hub_endpoint_has_explicit_headers_param():
    sig = inspect.signature(StandaloneHubClient.call_hub_endpoint)
    assert "headers" in sig.parameters


async def test_call_hub_endpoint_merges_caller_headers(monkeypatch):
    """Headers de l'appelant fusionnés ; le marqueur garde la priorité."""
    import hub_mcp.standalone_client as sc

    captured = {}

    class _Resp:
        status_code = 200

        def json(self):
            return {"ok": True}

    def fake_request(method, url, json=None, params=None, data=None,
                     headers=None, timeout=None, follow_redirects=False):
        captured["headers"] = headers
        return _Resp()

    monkeypatch.setattr(sc.httpx, "request", fake_request)
    monkeypatch.setenv("HUB_BASE_URL", "http://192.0.2.10:8000")
    monkeypatch.setenv("HUB_ADMIN_USERNAME", "admin")
    monkeypatch.setenv("HUB_ADMIN_PASSWORD", "pw")

    client = StandaloneHubClient()
    client._token = "tok"  # skip login
    await client.call_hub_endpoint(
        "/api/health", method="GET",
        headers={"X-Extra": "1", "X-Hub-Via": "fake"},
    )

    assert captured["headers"]["X-Extra"] == "1"
    assert captured["headers"]["Authorization"] == "Bearer tok"
    # Le marqueur d'origine écrase toute valeur fournie par l'appelant.
    assert captured["headers"]["X-Hub-Via"] == "hub-mcp"
