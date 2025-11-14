import os
# activamos el lector env
import dotenv
from typing import Union
from fastapi import FastAPI

dotenv.load_dotenv(override=True)
EMAIL = os.getenv("EMAIL_WISPRO")
PASSWORD = os.getenv("EMAIL_PASSWORD")

print(EMAIL)
print(PASSWORD)


app = FastAPI()

@app.get("/") 
async def root():
    return{"message": "Soy el scrapper"}
    