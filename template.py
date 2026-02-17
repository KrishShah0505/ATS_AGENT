

def esc(text):
    if not text:
        return ""

    replacements = {
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
        "\\": r"\textbackslash{}",
    }

    text = str(text)

    for k,v in replacements.items():
        text = text.replace(k,v)

    return text

def build_latex(data):

    ci = data.get("contact_info", {})
    edu = data.get("education", [])
    exp = data.get("experience", [])
    projects = data.get("projects", [])
    skills = data.get("skills", {})
    certs = data.get("certifications", [])
    extras = data.get("extracurriculars", [])

    latex = r"""
\documentclass[10pt]{article}
\usepackage[left=0.7in,right=0.7in,top=0.6in,bottom=0.6in]{geometry}
\usepackage{titlesec}
\usepackage{enumitem}
\usepackage[hidelinks]{hyperref}

\titleformat{\section}{\large\bfseries}{}{0em}{}[\titlerule]
\setlist[itemize]{noitemsep, topsep=0pt}
\pagestyle{empty}

\begin{document}

\begin{center}
{\LARGE \textbf{""" + esc(ci.get("name")) + r"""}} \\
""" + esc(ci.get("phone")) + r""" | """ + esc(ci.get("email")) + r""" | """ + esc(ci.get("linkedin")) + r"""
\end{center}
"""

    # EDUCATION
    latex += r"\section*{Education}"
    for e in edu:
        latex += f"""
\\textbf{{{esc(e.get("institution"))}}} \\hfill {esc(e.get("grad_date"))} \\\\
{esc(e.get("degree"))} \\hfill {esc(e.get("gpa"))}
"""

    # EXPERIENCE
    latex += r"\section*{Experience}"
    for ex in exp:
        latex += f"""
\\textbf{{{esc(ex.get("job_title"))}}} - {esc(ex.get("company"))} \\hfill {esc(ex.get("dates"))}
\\begin{{itemize}}
"""
        for a in ex.get("achievements", []):
            latex += f"\\item {esc(a)}"
        latex += "\\end{itemize}"

    # PROJECTS
    latex += r"\section*{Projects}"
    for p in projects:
        latex += f"""
\\textbf{{{esc(p.get("name"))}}} ({', '.join(p.get("tech_stack", []))})
\\begin{{itemize}}
"""
        for a in p.get("achievements", []):
            latex += f"\\item {esc(a)}"
        latex += "\\end{itemize}"

    # SKILLS
    latex += r"\section*{Skills}"
    for k,v in skills.items():
        latex += f"\\textbf{{{esc(k)}}}: {', '.join(v)} \\\\"

    # CERTIFICATIONS & EXTRAS
    latex += r"\section*{Certifications \& Leadership}"
    latex += "\\begin{itemize}"

    for c in certs:
        latex += f"\\item {esc(c.get('certification'))} - {esc(c.get('institution'))}"

    for ex in extras:
        latex += f"\\item {esc(ex.get('role'))} - {esc(ex.get('organization'))}"

    latex += "\\end{itemize}"

    latex += r"\end{document}"

    return latex
