import asyncio
from playwright.async_api import async_playwright
import os

async def generate_task_board_pdf():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        html_path = "file:///C:/Users/DELL/.gemini/antigravity-ide/scratch/hustlershield-solution/task-board.html"
        print(f"Loading Task Board HTML from {html_path}...")
        await page.goto(html_path, wait_until="networkidle")
        
        downloads_dir = "C:/Users/DELL/Downloads"
        pdf_path = os.path.join(downloads_dir, "HustlerShield_TaskBoard_TeamCodengers.pdf")
        
        print(f"Generating Task Board PDF to {pdf_path}...")
        
        await page.pdf(
            path=pdf_path,
            format="A4",
            print_background=True,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"}
        )
        
        print(f"Task Board PDF Generated Successfully at: {pdf_path}")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(generate_task_board_pdf())
