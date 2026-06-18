import asyncio
from playwright.async_api import async_playwright
import os

async def generate_architecture_pdf():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        html_path = "file:///C:/Users/DELL/.gemini/antigravity-ide/scratch/hustlershield-solution/architecture.html"
        print(f"Loading Architecture HTML from {html_path}...")
        await page.goto(html_path, wait_until="networkidle")
        
        downloads_dir = "C:/Users/DELL/Downloads"
        pdf_path = os.path.join(downloads_dir, "HustlerShield_MasterArchitecture.pdf")
        
        print(f"Generating Architecture PDF to {pdf_path}...")
        
        await page.pdf(
            path=pdf_path,
            format="A4",
            print_background=True,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"}
        )
        
        print(f"Architecture PDF Generated Successfully at: {pdf_path}")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(generate_architecture_pdf())
