"""
generate_ieee_paper.py
Compiles MindScan_AI_IEEE_Paper.html to MindScan_AI_IEEE_Paper.pdf using headless Edge/Chrome
and regenerates MindScan_AI_IEEE_Paper.docx.
"""

import os
import sys
import subprocess

def compile_pdf():
    html_path = os.path.abspath("MindScan_AI_IEEE_Paper.html")
    pdf_path = os.path.abspath("MindScan_AI_IEEE_Paper.pdf")
    
    if not os.path.exists(html_path):
        print(f"Error: {html_path} not found!")
        return False
        
    edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    chrome_exe = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    
    browser_exe = edge_exe if os.path.exists(edge_exe) else chrome_exe
    
    cmd = [
        browser_exe,
        "--headless",
        "--disable-gpu",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={pdf_path}",
        f"file:///{html_path}"
    ]
    
    print(f"Compiling PDF via {browser_exe}...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 0:
        print(f"SUCCESS: PDF compiled at {pdf_path} (Size: {os.path.getsize(pdf_path):,} bytes)")
        return True
    else:
        print(f"PDF compilation error: {res.stderr}")
        return False

def compile_docx():
    docx_script = os.path.abspath("generate_docx.py")
    if os.path.exists(docx_script):
        python_exe = sys.executable
        res = subprocess.run([python_exe, docx_script], capture_output=True, text=True)
        print(res.stdout)
        if res.stderr:
            print(res.stderr)

if __name__ == "__main__":
    compile_pdf()
    compile_docx()
