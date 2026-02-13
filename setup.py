from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="growingupvideo-slideshow",
    version="1.0.0",
    author="GrowingUpVideo",
    author_email="info@growingupvideo.com",
    description="Generate HTML slideshows from photos with smooth CSS transitions",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://growingupvideo.com",
    project_urls={
        "Homepage": "https://growingupvideo.com",
        "Repository": "https://github.com/claude-assistant-aviad/growingupvideo-slideshow-python",
        "Bug Tracker": "https://github.com/claude-assistant-aviad/growingupvideo-slideshow-python/issues",
    },
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Multimedia :: Graphics :: Presentation",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "growingupvideo-slideshow=growingupvideo_slideshow.cli:main",
        ],
    },
    keywords=[
        "slideshow", "photo", "image", "transition", "growing-up",
        "growingupvideo", "html-slideshow", "gallery", "css-transitions",
        "timeline", "before-after",
    ],
)
