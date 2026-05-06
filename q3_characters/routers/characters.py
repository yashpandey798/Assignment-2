from fastapi import APIRouter
from fastapi.responses import JSONResponse
from services.characters_service import get_characters_data

router = APIRouter()

@router.get("/getCharacters")
def get_characters():
    characters, filename = get_characters_data()
    return JSONResponse({
        "total": len(characters),
        "excel_saved": filename,
        "note": "Sorted by number of TV season appearances (descending)",
        "characters": characters[:50]
    })