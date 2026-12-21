import importlib.util
from pathlib import Path
import sys
import pytest
from fastapi.testclient import TestClient

APP_PATH=Path(__file__).parents[1]/"app.py"
spec=importlib.util.spec_from_file_location("tested_portal",APP_PATH)
portal=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=portal
spec.loader.exec_module(portal)

@pytest.fixture
def client(tmp_path):
    with TestClient(portal.create_app(tmp_path/"test.db")) as instance:
        yield instance

def payload(**changes):
    value=dict(student="S01",day=1,topic="arrays",problem="two-sum",status="attempted",minutes=30,notes="Use a complement map")
    value.update(changes)
    return value

def test_empty_summary_and_ui(client):
    assert client.get("/api/summary").json()["total"]==0
    assert "Practice journal" in client.get("/").text
    assert client.get("/health").json()=={"status":"ok"}

def test_crud_roundtrip(client):
    response=client.post("/api/submissions",json=payload())
    assert response.status_code==201
    entry=response.json()
    assert entry["notes"]=="Use a complement map"
    assert client.get(f"/api/submissions/{entry['id']}").json()==entry
    assert client.patch(f"/api/submissions/{entry['id']}",json={"status":"solved"}).json()["status"]=="solved"
    assert client.delete(f"/api/submissions/{entry['id']}").status_code==204
    assert client.get(f"/api/submissions/{entry['id']}").status_code==404

@pytest.mark.parametrize("changes",[{"day":0},{"day":101},{"minutes":-1},{"minutes":1441},{"problem":" "},{"student":" "},{"status":"done"},{"unknown":True}])
def test_validation(client,changes):
    assert client.post("/api/submissions",json=payload(**changes)).status_code==422

def test_duplicate_conflict(client):
    assert client.post("/api/submissions",json=payload()).status_code==201
    assert client.post("/api/submissions",json=payload()).status_code==409
    assert client.post("/api/submissions",json=payload(student="S02")).status_code==201

def test_missing_update_and_delete(client):
    assert client.patch("/api/submissions/999",json={"status":"solved"}).status_code==404
    assert client.delete("/api/submissions/999").status_code==404

def test_filter_summary_and_priority(client):
    for item in [payload(day=5,status="solved"),payload(day=2),payload(student="S02",day=1)]:
        assert client.post("/api/submissions",json=item).status_code==201
    rows=client.get("/api/submissions?student=S01").json()
    assert len(rows)==2
    summary=client.get("/api/summary?student=S01").json()
    assert summary["total"]==2 and summary["solved"]==1
    assert summary["minutes"]==60 and summary["distinct_days"]==2
    assert summary["by_topic"]=={"arrays":2}
    assert client.get("/api/revisions?student=S01&limit=1").json()[0]["day"]==2
    assert client.get("/api/revisions?limit=0").status_code==422

def test_parameterized_filter(client):
    client.post("/api/submissions",json=payload())
    assert client.get("/api/submissions",params={"student":"S01' OR 1=1 --"}).json()==[]

def test_persistence_across_instances(tmp_path):
    database=tmp_path/"persistent.db"
    with TestClient(portal.create_app(database)) as first:
        assert first.post("/api/submissions",json=payload()).status_code==201
    with TestClient(portal.create_app(database)) as second:
        entry=second.get("/api/submissions/1").json()
        assert entry["day"]==1 and entry["minutes"]==30
