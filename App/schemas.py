from pydantic import BaseModel

class SectorResponse(BaseModel):
    sector: str
    report: str
