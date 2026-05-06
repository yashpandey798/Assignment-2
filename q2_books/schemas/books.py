from pydantic import BaseModel

class BookSchema(BaseModel):
    name: str
    pages: int
    date_of_release: str
    isbn: str
    publisher: str