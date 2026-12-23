from fastapi.testclient import TestClient
from app.main import app


client=TestClient(app)


def test_health_check():
    response=client.get("/health")
    assert response.status_code==200
    assert response.json()=={"status":"healthy"}

def test_create_incident():
    response=client.post("/api/v1/incidents", json={
  "title": "stringsgrrsg",
  "description": "stringgsrgrsstri",
  "severity": "critical",
  "service_name": "stringaterht"
})
    assert response.status_code==201
    assert response.json()["status"]=="open"
    assert response.json()["incident_id"] is not None

def test_create_bad_incident():
    response=client.post("/api/v1/incidents", json={
  "title": "stringsgrrsg",
  "description": "stringgsrgrsstri",
  "severity": "bad",
  "service_name": "stringaterht"
})
    assert response.status_code==422

def test_retrieve_incidents():
    response=client.get("/api/v1/incidents")
    assert response.status_code==200
    data=response.json()
    assert isinstance(data, list)

def test_retrieve_incident():
    # To retieive an incident using incident id we need to create one first
    create_response=client.post("/api/v1/incidents", json={
      "title": "stringsgrrsg",
      "description": "stringgsrgrsstri",
      "severity": "critical",
      "service_name": "stringaterht"
    })
    incident_id=create_response.json()["incident_id"]
    response=client.get(f"/api/v1/incidents/{incident_id}")
    assert response.status_code==200

def test_retrive_incident_not_found():
    response=client.get("/api/v1/incidents/nonexistent_id")
    assert response.status_code==404
    assert response.json()["detail"]=="Incident not found"
