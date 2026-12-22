from fastapi import APIRouter, HTTPException
from app.schema.incident import IncidentCreate, IncidentResponse
from uuid import uuid4

router =APIRouter(
    prefix="/incidents",
    tags=["incidents"]
)

#Temporary in-memory storage for incidents. will be replaced with a database in the future.
incidents_db={}



@router.post("",response_model=IncidentResponse,status_code=201)
async def create_incident(incident:IncidentCreate):
    incident_id=str(uuid4())
    new_incident=IncidentResponse(
        incident_id=incident_id,
        **incident.model_dump()
    )
    incidents_db[incident_id]=new_incident
    return new_incident

@router.get("",response_model=list[IncidentResponse])
async def retrieve_incidents():
    return list(incidents_db.values())

@router.get("/{incident_id}",response_model=IncidentResponse)
async def retrieve_incident(incident_id:str):
    if incident_id not in incidents_db:
        raise HTTPException(status_code=404,detail="Incident not found")
    incident=incidents_db[incident_id]
    if not incident:
        raise HTTPException(status_code=404,detail="Incident not found")
    return incident 