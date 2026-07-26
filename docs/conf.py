import os
import sys

import sphinx_rtd_theme

from gradpyent import __version__ as version

sys.path.insert(0, os.path.abspath('../src'))


# -- Project information -----------------------------------------------------

project = 'Gradpyent'
copyright = '2021-2026, Lyle Schlueter'
author = 'Lyle Schlueter'

# The full version, including alpha/beta/rc tags
release = version

# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
    'myst_parser',
    'sphinx.ext.napoleon',
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary',
    'sphinx.ext.viewcode',        # Adds links to highlighted source code
    'sphinx.ext.intersphinx',     # Links to stdlib/3rdparty docs if referenced
]

# Napoleon settings
napoleon_google_docstring = True
napoleon_numpy_docstring = False

# Intersphinx settings: link type hints like Iterable/Any to Python's docs.
intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
}

# MyST settings: generate heading anchors so README.md's in-page
# table-of-contents links (e.g. #installation) resolve when included.
myst_heading_anchors = 2

# README.md links to the repo's LICENSE file for GitHub/PyPI rendering;
# it isn't a Sphinx doc, so MyST can't resolve it as a cross-reference.
nitpick_ignore = [
    ("myst", "LICENSE"),
]

# Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_theme = "sphinx_rtd_theme"

# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ['_static']

autosummary_generate = True
