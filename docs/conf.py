"""Sphinx configuration for the public PACS-RIS Crawler documentation."""

project = "PACS-RIS Crawler"
author = "Joshy Cyriac"

extensions = ["sphinx.ext.githubpages"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

html_theme = "furo"
html_title = project
html_static_path = ["_static"]
html_css_files = ["site.css"]
html_show_copyright = False
html_show_sourcelink = False
html_theme_options = {
    "light_css_variables": {
        "color-brand-primary": "#075b52",
        "color-brand-content": "#075b52",
        "color-background-secondary": "#f2f6f4",
    },
    "dark_css_variables": {
        "color-brand-primary": "#81decb",
        "color-brand-content": "#81decb",
        "color-background-secondary": "#142323",
    },
    "footer_icons": [
        {
            "name": "GitHub",
            "url": "https://github.com/pacs-ris-crawler/pacs-ris-crawler",
            "html": "GitHub",
            "class": "github-link",
        },
    ],
}
