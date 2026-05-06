from fastapi import APIRouter
from fastapi.responses import JSONResponse
from services.houses_service import get_sorted_houses, write_to_file

router = APIRouter()

@router.get("/getHouses")
def get_houses():
    houses = get_sorted_houses()
    filename = write_to_file(houses)
    return JSONResponse({
        "total": len(houses),
        "file_saved": filename,
        "houses": houses
    })