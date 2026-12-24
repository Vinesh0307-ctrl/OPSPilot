import pytest
from fastapi.testclient import TestClient
from app.services.incident_services import IncidentService
from app.repositories.incident_repository import IncidentRepository
from app.main import app
from app.api.incidents import get_service

@pytest.fixture
def client():
    service=IncidentService(IncidentRepository())
    app.dependency_overrides[get_service]=lambda: service
    yield TestClient(app)
    app.dependency_overrides.clear()

URL="/api/v1/incidents"

def test_health_check(client):
    response=client.get("/health")
    assert response.status_code==200
    assert response.json()=={"status":"healthy"}

def test_create_incident(client):
    response=client.post(URL, json={
  "title": "stringsgrrsg",
  "description": "stringgsrgrsstri",
  "severity": "critical",
  "service_name": "stringaterht"
})
    assert response.status_code==201
    assert response.json()["status"]=="open"
    assert response.json()["incident_id"] is not None

def test_create_bad_incident(client):
    response=client.post(URL, json={
  "title": "stringsgrrsg",
  "description": "stringgsrgrsstri",
  "severity": "bad",
  "service_name": "stringaterht"
})
    assert response.status_code==422


def test_retrieve_incident(client):
    # To retieive an incident using incident id we need to create one first
    create_response=client.post(URL, json={
      "title": "stringsgrrsg",
      "description": "stringgsrgrsstri",
      "severity": "critical",
      "service_name": "stringaterht"
    })
    incident_id=create_response.json()["incident_id"]
    response=client.get(f"{URL}/{incident_id}")
    assert response.status_code==200

def test_retrive_incident_not_found(client):
    response=client.get(f"{URL}/nonexistent_id")
    assert response.status_code==404
    assert response.json()["detail"]=="Incident not found"

def test_one_incident(client):
    # Create an incident
    client.post(URL, json={
      "title": "stringsgrrsg",
      "description": "stringgsrgrsstri",
      "severity": "critical",
      "service_name": "stringaterht"
    })
    response=client.get(URL)
    assert response.status_code==200
    assert len(response.json())==1