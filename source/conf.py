# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration



# -- Project information -----------------------------------------------------

project = 'Meldog-dokumentacja'
copyright = '2026, Koło Naukowe Robotyków'
author = 'Ewa Kułaga'
release = '0'

# -- General configuration ---------------------------------------------------

extensions = []

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

language = 'pl'

# -- Options for HTML output -------------------------------------------------

html_theme = 'furo'
html_theme_options = {
   'logo_only': True,
    'collapse_navigation': True, 
    'sticky_navigation': True,
    'includehidden': True,
    'navigation_depth': 4,
    'Titles_only': False,
    
    "light_css_variables": {
        "font-stack": "Verdana, Geneva, sans-serif",
        "font-stack--headings": "'Trebuchet MS', sans-serif",
        "font-stack--monospace": "Consolas, monospace",
    },
    
    "dark_css_variables": {
        "font-stack": "Verdana, Geneva, sans-serif",
        "font-stack--headings": "'Trebuchet MS', sans-serif",
        "font-stack--monospace": "Consolas, monospace",
    }
}
html_title = "Meldog"
html_logo = "KNR_log.png"
html_static_path = ['_static']
html_css_files = ["custom.css"]
