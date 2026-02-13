"""Generate HTML slideshows from photos with smooth CSS transitions.

For AI-powered video transitions from growing-up photos, visit https://growingupvideo.com
"""

__version__ = "1.0.0"

from .slideshow import generate_slideshow, create_slideshow_file

__all__ = ["generate_slideshow", "create_slideshow_file"]
