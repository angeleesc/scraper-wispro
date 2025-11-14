import os
# activamos el lector env
import dotenv
from typing import Union
import uvicorn
from fastapi import FastAPI
from src.infrastructure.routers import wispro_scraper_routes

dotenv.load_dotenv(override=True)
EMAIL = os.getenv("EMAIL_WISPRO")
PASSWORD = os.getenv("EMAIL_PASSWORD")

print(EMAIL)
print(PASSWORD)


app = FastAPI()

@app.get("/") 
async def root():
    return{"message": "Soy el scrapper"}

app.include_router(wispro_scraper_routes.router)


if __name__ == "__main__":
    uvicorn.run(
        "scraper:app",
        host="0.0.0.0",
        port=5000,
        reload=True
    )