from fastapi import APIRouter,HTTPException, BackgroundTasks
from src.infrastructure.services.take_screenshot_services import take_screenshot_services
from fastapi.responses import FileResponse

router = APIRouter(prefix="/wispro-scraper", tags=["Items"])

@router.get("/")
async def read_scraper():
    
    url = "https://cloud.wispro.co/sign_in"
    filename= "wispro_login_capture.png"
    
    try:
        file_path = await take_screenshot_services(url=url, filename=filename)
        return FileResponse(file_path, filename=filename)
        
    except Exception as e:    
        raise HTTPException(status_code=500, detail=f"Error en la autimatizacion XC:{str(e)}")
    
    
    return{
        "message": "ruta del scrapeo",
        "isSucces": True
    }