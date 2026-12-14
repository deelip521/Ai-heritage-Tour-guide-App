"""End-to-end API integration tests for Heritage Guide backend."""

import os
import tempfile
from pathlib import Path

# Point tests to an isolated temporary SQLite database before importing app
_tmp_dir = tempfile.mkdtemp(prefix="heritage_test_")
os.environ["DATABASE_URL"] = f"sqlite:///{Path(_tmp_dir, 'test.db').as_posix()}"
os.environ["GEMINI_API_KEY"] = ""

from fastapi.testclient import TestClient  # noqa: E402
from main import app  # noqa: E402
from app.database.init_db import init_database  # noqa: E402

init_database(seed_if_empty=True)
client = TestClient(app)


def _auth_header(email: str, password: str) -> dict[str, str]:
    res = client.post("/api/auth/login", json={"email": email, "password": password})
    assert res.status_code == 200, res.text
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_health_and_ai_status():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"

    info_res = client.get("/api/info")
    assert info_res.status_code == 200
    assert info_res.json()["status"] == "operational"

    spa_res = client.get("/explore")
    assert spa_res.status_code == 200
    assert "Heritage Guide" in spa_res.text

    ai_res = client.get("/api/ai/status")
    assert ai_res.status_code == 200
    data = ai_res.json()
    assert data["gemini_configured"] is False
    assert "Kannada" in data["supported_languages"]
    assert "Hindi" in data["supported_languages"]


def test_register_login_and_profile():
    reg = client.post(
        "/api/auth/register",
        json={
            "name": "Priya Kulkarni",
            "email": "priya@example.com",
            "password": "Password123",
            "preferred_language": "Kannada",
            "interests": ["History", "Temples"],
        },
    )
    assert reg.status_code == 201, reg.text
    token = reg.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    me = client.get("/api/auth/me", headers=headers)
    assert me.status_code == 200
    assert me.json()["name"] == "Priya Kulkarni"
    assert me.json()["role"] == "user"

    # Duplicate email returns 409
    dup = client.post(
        "/api/auth/register",
        json={
            "name": "Priya 2",
            "email": "priya@example.com",
            "password": "Password123",
        },
    )
    assert dup.status_code == 409


def test_destinations_search_filters_and_detail():
    res = client.get("/api/destinations?page_size=25")
    assert res.status_code == 200
    data = res.json()
    assert data["total"] >= 20

    search_res = client.get("/api/destinations?search=Hampi")
    assert search_res.status_code == 200
    assert any("Hampi" in d["name"] for d in search_res.json()["items"])

    state_res = client.get("/api/destinations?state=Karnataka")
    assert state_res.status_code == 200
    assert len(state_res.json()["items"]) >= 7

    detail = client.get("/api/destinations/hampi")
    assert detail.status_code == 200
    hampi = detail.json()
    assert hampi["name"].startswith("Hampi")
    assert len(hampi["historical_timeline"]) >= 3
    assert len(hampi["sources"]) >= 1


def test_favourites_and_dashboard():
    headers = _auth_header("explorer@heritageguide.in", "Heritage@123")
    # View detail first so recently explored gets recorded
    client.get("/api/destinations/taj-mahal", headers=headers)

    fav_add = client.post("/api/favourites/1", headers=headers)
    assert fav_add.status_code == 200
    assert fav_add.json()["is_favourite"] is True

    dash = client.get("/api/users/dashboard", headers=headers)
    assert dash.status_code == 200
    d_data = dash.json()
    assert len(d_data["favourites"]) >= 1
    assert len(d_data["recently_explored"]) >= 1

    fav_del = client.delete("/api/favourites/1", headers=headers)
    assert fav_del.status_code == 200
    assert fav_del.json()["is_favourite"] is False


def test_ai_chat_followup_and_language():
    headers = _auth_header("explorer@heritageguide.in", "Heritage@123")
    turn1 = client.post(
        "/api/ai/chat",
        headers=headers,
        json={
            "message": "Who built Hampi and why is it important?",
            "destination_id": 1,
            "language": "English",
        },
    )
    assert turn1.status_code == 200, turn1.text
    t1_data = turn1.json()
    assert t1_data["mode"] == "demo"
    assert len(t1_data["references"]) >= 1
    session_id = t1_data["session_id"]

    turn2 = client.post(
        "/api/ai/chat",
        headers=headers,
        json={
            "message": "Explain this in Kannada",
            "session_id": session_id,
            "language": "Kannada",
        },
    )
    assert turn2.status_code == 200
    assert "Demo Mode" in turn2.json()["reply"]["content"]


def test_ai_itinerary_and_maps():
    headers = _auth_header("explorer@heritageguide.in", "Heritage@123")
    it_res = client.post(
        "/api/ai/itinerary",
        headers=headers,
        json={
            "destination": "Hampi",
            "num_days": 2,
            "available_hours": 7,
            "budget": "Moderate",
            "num_travellers": 2,
            "interests": ["History", "Architecture"],
            "travel_pace": "Balanced",
            "save_itinerary": True,
        },
    )
    assert it_res.status_code == 200, it_res.text
    it_data = it_res.json()
    assert it_data["id"] is not None
    assert len(it_data["stops"]) >= 4

    map_res = client.get("/api/maps/locations")
    assert map_res.status_code == 200
    assert len(map_res.json()["locations"]) >= 20

    nearby_res = client.get("/api/maps/nearby?lat=15.335&lon=76.46&radius_km=300")
    assert nearby_res.status_code == 200
    assert len(nearby_res.json()["nearby"]) >= 1


def test_culture_and_quizzes():
    headers = _auth_header("explorer@heritageguide.in", "Heritage@123")
    cult = client.get("/api/culture")
    assert cult.status_code == 200
    assert len(cult.json()["items"]) >= 7

    quizzes = client.get("/api/quizzes").json()
    assert len(quizzes) >= 3
    q_detail = client.get(f"/api/quizzes/{quizzes[0]['id']}").json()
    answers = {str(q["id"]): 1 for q in q_detail["questions"]}
    sub = client.post(
        f"/api/quizzes/{quizzes[0]['id']}/submit",
        headers=headers,
        json={"answers": answers},
    )
    assert sub.status_code == 200
    assert sub.json()["total_questions"] == len(q_detail["questions"])


def test_admin_rbac_and_knowledge_rag():
    user_headers = _auth_header("explorer@heritageguide.in", "Heritage@123")
    forbidden = client.get("/api/admin/stats", headers=user_headers)
    assert forbidden.status_code == 403

    admin_headers = _auth_header("admin@heritageguide.in", "Admin@Heritage123")
    stats = client.get("/api/admin/stats", headers=admin_headers)
    assert stats.status_code == 200
    assert stats.json()["total_destinations"] >= 20

    doc_res = client.post(
        "/api/admin/knowledge",
        headers=admin_headers,
        json={
            "title": "Gol Gumbaz Acoustic Dome Study",
            "source_name": "Archaeological Survey of India",
            "source_url": "https://asi.nic.in/",
            "content": "Gol Gumbaz in Vijayapura, Karnataka is the mausoleum of Mohammed Adil Shah, completed in 1656 CE and famed for its whispering gallery dome.",
        },
    )
    assert doc_res.status_code == 201
    assert doc_res.json()["chunk_count"] >= 1
