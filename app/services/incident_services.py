from uuid import uuid4
from datetime import datetime,timezone
from app.repositories.incident_repository import IncidentRepository
from app.schema.incident import IncidentResponse,IncidentCreate,StatusEnum

class IncidentService:
    def __init__(self,repository:IncidentRepository)->None:
        self.repository=repository

    def create_incident(self,data:IncidentCreate):
        incident=IncidentResponse(
            **data.model_dump(),
            incident_id=str(uuid4()),
            status=StatusEnum.OPEN,
            created_at=datetime.now(timezone.utc),
        )


        return self.repository.create(incident)

    def get_incident(self,incident_id)->IncidentResponse|None:
        return self.repository.get_by_id(incident_id)

    def get_all_incidents(self)->list[IncidentResponse]:
        return self.repository.get_all()

        

    
