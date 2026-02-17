import subprocess

def generate_files(latex_text, data):

    tex_path = "resume.tex"

    # write latex file directly
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(latex_text)

    # compile using pdflatex
    subprocess.run(
    ["pdflatex", "-interaction=nonstopmode", tex_path],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)


    return {
        "pdf": "resume.pdf"
    }
