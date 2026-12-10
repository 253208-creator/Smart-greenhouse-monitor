import os
import sys

sys.path.insert(0, os.path.abspath('../project'))

project = 'Smart Greenhouse Monitor'
copyright = '2026, Artem Balaniuk, Reshat Uchak, Jan Brančík, Danat Pustynnikov'
author = 'Artem Balaniuk, Reshat Uchak, Jan Brančík, Danat Pustynnikov'
release = '1.0'

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
]


autodoc_mock_imports = [
    'machine',
    'framebuf',
    'network',
    'urequests',
    'utime',
    'uasyncio',
    'micropython',
    'rp2',
    'config',
    'pack.config',
    'bme280',
    'pack.bme280',
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

html_theme = 'sphinx_rtd_theme'
