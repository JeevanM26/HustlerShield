import asyncio
from playwright.async_api import async_playwright
import os

async def generate_perfect_pdf():
    # We use playwright to render the HTML exactly as Chromium sees it, 
    # ensuring all CSS, gradients, and layouts are perfectly preserved.
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        # Load the updated HTML file
        html_path = "file:///C:/Users/DELL/.gemini/antigravity-ide/scratch/hustlershield-solution/index.html"
        print(f"Loading HTML from {html_path}...")
        await page.goto(html_path, wait_until="networkidle")
        
        # The user requested it to be saved to the Downloads folder
        downloads_dir = "C:/Users/DELL/Downloads"
        pdf_path = os.path.join(downloads_dir, "HustlerShield_BOI_Submission_FINAL-2.pdf")
        
        print(f"Generating perfect PDF to {pdf_path}...")
        
        # A4 format with backgrounds enabled and margins controlled by the CSS we wrote
        await page.pdf(
            path=pdf_path,
            format="A4",
            print_background=True,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"}
        )
        
        print("PDF Generation Complete!")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(generate_perfect_pdf())
