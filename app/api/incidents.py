from fastapi import APIRouter, HTTPException
from app.schema.incident import IncidentCreate, IncidentResponse
from app.repositories.incident_repository import IncidentRepository  
from app.services.incident_services import IncidentService



router =APIRouter(
    prefix="/incidents",
    tags=["incidents"]
)

#Temporary in-memory storage for incidents. will be replaced with a database in the future.
service=IncidentService(IncidentRepository())



@router.post("",response_model=IncidentResponse,status_code=201)
async def create_incident(incident:IncidentCreate):
    return service.create_incident(incident)

@router.get("",response_model=list[IncidentResponse])
async def retrieve_incidents():
    return service.get_all_incidents()

@router.get("/{incident_id}",response_model=IncidentResponse)
async def retrieve_incident(incident_id:str):
    incident=service.get_incident(incident_id)
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return incident
