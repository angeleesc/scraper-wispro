from fastapi import APIRouter


router = APIRouter(prefix="/wispro-scraper", tags=["Items"])



@router.get("/")
def read_scraper():
    return{
        "message": "ruta del scrapeo",
        "isSucces": True
    }