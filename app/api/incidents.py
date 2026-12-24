from fastapi import APIRouter, HTTPException, Depends
from app.schema.incident import IncidentCreate, IncidentResponse
from app.repositories.incident_repository import IncidentRepository  
from app.services.incident_services import IncidentService



router =APIRouter(
    prefix="/incidents",
    tags=["incidents"]
)

#Temporary in-memory storage for incidents. will be replaced with a database in the future.
service=IncidentService(IncidentRepository())

def get_service()->IncidentService:
    return service



@router.post("",response_model=IncidentResponse,status_code=201)
async def create_incident(incident:IncidentCreate,svc:IncidentService=Depends(get_service)):
    return svc.create_incident(incident)

@router.get("",response_model=list[IncidentResponse])
async def retrieve_incidents(svc:IncidentService=Depends(get_service)):
    return svc.get_all_incidents()

@router.get("/{incident_id}",response_model=IncidentResponse)
async def retrieve_incident(incident_id:str, svc:IncidentService=Depends(get_service)):
    incident=svc.get_incident(incident_id)
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return incident
