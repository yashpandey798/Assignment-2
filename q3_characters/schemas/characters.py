from pydantic import BaseModel

class CharacterSchema(BaseModel):
    name: str
    seasons_count: int
    gender: str
    culture: str
    born: str
    died: str
    titles: str
    aliases: str
    tv_series: str
    played_by: str