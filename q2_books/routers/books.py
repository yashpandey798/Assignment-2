from fastapi import APIRouter
from fastapi.responses import JSONResponse
from services.books_service import get_books_data

router = APIRouter()

@router.get("/getBooks")
def get_books():
    books_dict, filename = get_books_data()
    formatted = [
        {
            "name": name,
            "pages": details[0],
            "date_of_release": details[1],
            "isbn": details[2],
            "publisher": details[3],
        }
        for name, details in books_dict.items()
    ]
    return JSONResponse({
        "total": len(formatted),
        "csv_saved": filename,
        "books": formatted
    })