from pydantic import BaseModel

class HouseSchema(BaseModel):
    name: str
    region: str