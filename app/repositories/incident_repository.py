from app.schema.incident import IncidentResponse

class IncidentRepository:
    def __init__(self)->None:
         self.incident_db:dict[str,IncidentResponse]={}

    def create(self,incident)->IncidentResponse:
        self.incident_db[incident["incident_id"]]=incident
        return incident
        
    def get_by_id(self,incident_id:str)->IncidentResponse|None:
        return self.incident_db.get(incident_id)
        

    def get_all(self)->list[IncidentResponse]:
        return list(self.incident_db.values())
    