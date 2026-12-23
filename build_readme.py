s = chr(47)
h = "https:" + s + s
sh = h + "img.shields.io" + s + "badge" + s
style = "-210408?style=for-the-badge&logoColor=FBBF24&labelColor=140204"

# Exact full URLs from your CV & original README
url_web = h + "akshatsharma31.github.io" + s
url_scholar = h + "https://google.com" + s + "citations?user=D2c7uYUAAAAJ&hl=en"
url_orcid = h + "orcid.org" + s + "0009-0000-8474-5816"
url_cv = h + "github.com" + s + "AkshatSharma31" + s + "Curriculum-Vitae" + s + "blob" + s + "main" + s + "Akshat%20CV.pdf"
url_li = h + "https://linkedin.com" + s + "in" + s + "akshat-sharma31" + s
url_mail = "mailto:as23ms078@iiserkol.ac.in"

url_doi = h + "doi.org" + s + "10.1007" + s + "s00894-026-07017-7"
url_arxiv = h + "arxiv.org" + s + "abs" + s + "2607.17907"
url_repos = h + "github.com" + s + "AkshatSharma31?tab=repositories"
url_web_pubs = h + "akshatsharma31.github.io" + s + "publications" + s

def badge(href, text, logo, alt):
    img = f"{sh}{text}{style}&logo={logo}"
    return f'  <a href="{href}">\n    <img src="{img}" alt="{alt}" />\n  </a>'

readme_lines = [
    '<div align="center">',
    '  <img src="assets/hero.svg?v=2" alt="Akshat Sharma" width="100%" />',
    '</div>',
    '',
    '<br>',
    '',
    '<div align="center">',
    badge(url_web, "WEBSITE-akshatsharma31.github.io", "googlechrome", "Website"),
    badge(url_scholar, "GOOGLE_SCHOLAR-Publications", "googlescholar", "Google Scholar"),
    badge(url_orcid, "ORCID-0009--0000--8474--5816", "orcid", "ORCID"),
    badge(url_cv, "CV-PDF", "adobeacrobatreader", "CV PDF"),
    badge(url_li, "LINKEDIN-Connect", "linkedin", "LinkedIn"),
    badge(url_mail, "EMAIL-as23ms078%40iiserkol.ac.in", "gmail", "Email"),
    '</div>',
    '',
    '<div align="center">',
    '  <img src="assets/divider.svg?v=2" alt="Divider" width="100%" />',
    '</div>',
    '',
    '<div align="center">',
    '  <img src="assets/status.svg?v=2" alt="System Telemetry" width="100%" />',
    '</div>',
    '',
    '<div align="center">',
    '  <img src="assets/divider.svg?v=2" alt="Divider" width="100%" />',
    '</div>',
    '',
    '<div align="center">',
    '  <img src="assets/trajectory.svg?v=2" alt="Research Trajectory" width="100%" />',
    '</div>',
    '',
    '<div align="center">',
    '  <img src="assets/divider.svg?v=2" alt="Divider" width="100%" />',
    '</div>',
    '',
    '<div align="center">',
    '  <img src="assets/publications.svg?v=1" alt="Publications" width="100%" />',
    '</div>',
    '',
    '<div align="center">',
    badge(url_doi, "01_PUBLISHED-J._Mol._Model._(2026)", "springer", "DOI Paper"),
    badge(url_arxiv, "02_PREPRINT-arXiv:2607.17907", "arxiv", "arXiv Preprint"),
    badge(url_repos, "03_CODE-Active_Repositories", "github", "GitHub Repositories"),
    badge(url_web_pubs, "04_ARCHIVE-Full_Research_List", "googlechrome", "Full Publications"),
    '</div>',
    '',
    '<div align="center">',
    '  <img src="assets/divider.svg?v=2" alt="Divider" width="100%" />',
    '</div>',
    '',
    '<div align="center">',
    '  <img src="assets/arsenal.svg?v=1" alt="Technical Arsenal" width="100%" />',
    '</div>',
]

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(readme_lines) + "\n")

print("Wrote complete README.md with intact links!")
