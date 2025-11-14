import os
# activamos el lector env
import dotenv

dotenv.load_dotenv(override=True)


EMAIL = os.getenv("EMAIL_WISPRO")
PASSWORD = os.getenv("EMAIL_PASSWORD")

print(EMAIL)
print(PASSWORD)