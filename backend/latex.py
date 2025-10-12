# latex_compiler.py
import tempfile
import subprocess
import os
from fastapi import HTTPException
from starlette.responses import Response

def compile_latex_to_pdf(latex_code: str) -> Response:
    """
    Saves LaTeX code to a temporary .tex file, compiles it using pdflatex,
    and returns a FastAPI FileResponse for the resulting PDF.
    
    Args:
        latex_code: The raw LaTeX content string.
        
    Returns:
        A Response object containing the PDF binary data.
        
    Raises:
        HTTPException: If the compiler is not found, compilation fails, or file handling fails.
    """
    
    # 1. Use a temporary directory for all compilation files (tex, log, aux, pdf)
    with tempfile.TemporaryDirectory() as temp_dir:
        file_base_name = "resume"
        tex_file_path = os.path.join(temp_dir, f"{file_base_name}.tex")
        pdf_file_path = os.path.join(temp_dir, f"{file_base_name}.pdf")
        log_file_path = os.path.join(temp_dir, f"{file_base_name}.log")

        # 2. Save the incoming LaTeX code to a .tex file
        try:
            with open(tex_file_path, "w", encoding="utf-8") as f:
                f.write(latex_code)
        except IOError as e:
            raise HTTPException(status_code=500, detail=f"Could not save .tex file: {e}")

        # 3. Compile the .tex file into a .pdf using pdflatex (run twice for stability)
        for _ in range(2):
            try:
                # Command execution with crucial '-output-directory' flag
                result = subprocess.run(
                    ['pdflatex', '-interaction=nonstopmode', f'-output-directory={temp_dir}', tex_file_path],
                    capture_output=True,
                    check=False,
                    text=True,
                    timeout=30 
                )
            except FileNotFoundError:
                raise HTTPException(
                    status_code=500, 
                    detail="LaTeX compiler (pdflatex) not found. Ensure TeX Live/MiKTeX is installed and in PATH."
                )
            except subprocess.TimeoutExpired:
                raise HTTPException(status_code=500, detail="LaTeX compilation timed out.")

            # Check for compilation errors
            if result.returncode != 0:
                log_content = "Log file not found or empty."
                if os.path.exists(log_file_path):
                    with open(log_file_path, 'r', encoding='utf-8', errors='ignore') as log_f:
                        # Grab the last 1000 characters of the log for error debugging
                        log_f.seek(0, os.SEEK_END)
                        f_size = log_f.tell()
                        log_f.seek(max(0, f_size - 1000), os.SEEK_SET)
                        log_content = log_f.read()
                
                raise HTTPException(
                    status_code=400, 
                    detail={
                        "message": "LaTeX compilation failed. Check your syntax.",
                        "log_snippet": log_content
                    }
                )

        # 4. Check if the PDF file was successfully created
        if not os.path.exists(pdf_file_path):
            raise HTTPException(status_code=500, detail="PDF file was not created by the compiler (unknown error).")

        # 5. Read the PDF file content and return it as Response
        # This way we can read the content while the temp directory still exists
        try:
            with open(pdf_file_path, 'rb') as pdf_file:
                pdf_content = pdf_file.read()
        except IOError as e:
            raise HTTPException(status_code=500, detail=f"Could not read generated PDF file: {e}")

        # Return the PDF content as a Response with appropriate headers
        return Response(
            content=pdf_content,
            media_type='application/pdf',
            headers={
                'Content-Disposition': 'attachment; filename=resume.pdf'
            }
        )

# Create a sample function to illustrate usage (not for actual backend, just testing)
if __name__ == '__main__':
    sample_latex = """
\\documentclass{article}
\\begin{document}
\\section*{Hello World}
This is a test PDF generation from the compiler module.
\\end{document}
"""
    # This block won't work perfectly outside of a FastAPI context, 
    # as compile_latex_to_pdf returns a FileResponse object, not raw bytes.
    print("This module is intended to be imported into FastAPI.")