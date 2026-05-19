from .base import BaseResolver

__all__ = [
    'BaseResolver',
    'shortener',
    'file_sharer',
    'direct_link_generator',
    'site_scrapping',
]

from .shortener import *
from .file_sharer import *
from .direct_link_generator import *
from .site_scrapping import *
