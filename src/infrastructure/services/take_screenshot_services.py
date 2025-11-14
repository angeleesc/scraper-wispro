from playwright.async_api import async_playwright
import os


OUTPUT_DIR = "captura"
os.makedirs(OUTPUT_DIR, exist_ok=True)

async def take_screenshot_services(url:str, filename:str):
    output_path = os.path.join(OUTPUT_DIR, filename)
    
    # visitamos la url y hacemos un capture de pantalla
    
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        await page.goto(url, wait_until="networkidle")
        await page.screenshot(path=output_path)
        await browser.close()
    return output_path
