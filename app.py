
import asyncio
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from playwright.async_api import async_playwright

app = FastAPI()

HTML_FORM = """
<!DOCTYPE html>
<html>
<head><title>ScraperGPT Pro++</title></head>
<body>
  <h1>ScraperGPT Pro++ (Playwright)</h1>
  <form action="/scrape" method="post">
    <input type="text" name="url" placeholder="Enter Facebook Ads Library URL" style="width: 80%%;" required>
    <button type="submit">Scrapear</button>
  </form>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def home():
    return HTML_FORM

@app.post("/scrape")
async def scrape(url: str = Form(...)):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(url)
        content = await page.content()
        await browser.close()
    return {"html_snippet": content[:1000]}  # Truncado por simplicidad
