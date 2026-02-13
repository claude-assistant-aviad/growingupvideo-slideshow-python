import base64
import os

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <style>
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    body {{ background: #000; display: flex; flex-direction: column; align-items: center; justify-content: center; height: 100vh; font-family: sans-serif; }}
    .slideshow {{ position: relative; width: 90vmin; height: 90vmin; max-width: 800px; max-height: 800px; overflow: hidden; border-radius: 8px; }}
    .slide {{
      position: absolute; inset: 0;
      background-size: cover; background-position: center;
      opacity: 0;
      transition: {css_transition};
      {initial_transform}
    }}
    .slide.active {{
      opacity: 1;
      {active_transform}
    }}
    .slide.prev {{
      {prev_transform}
    }}
    .controls {{ margin-top: 16px; display: flex; align-items: center; gap: 16px; }}
    .controls button {{ background: #222; color: #fff; border: none; padding: 8px 18px; border-radius: 4px; font-size: 18px; cursor: pointer; }}
    .controls button:hover {{ background: #444; }}
    #counter {{ color: #aaa; font-size: 14px; }}
  </style>
</head>
<body>
  <div class="slideshow">
    {slides}
  </div>
  {controls}
  <script>
    const slides = document.querySelectorAll('.slide');
    let current = 0;
    function show(n) {{
      slides[current].classList.remove('active');
      slides[current].classList.add('prev');
      current = (n + slides.length) % slides.length;
      slides.forEach(s => s.classList.remove('prev'));
      slides[current].classList.add('active');
      const c = document.getElementById('counter');
      if (c) c.textContent = (current + 1) + ' / ' + slides.length;
    }}
    function next() {{ show(current + 1); }}
    function prev() {{ show(current - 1); }}
    document.addEventListener('keydown', e => {{
      if (e.key === 'ArrowRight') next();
      if (e.key === 'ArrowLeft') prev();
    }});
    {autoplay_js}
  </script>
</body>
</html>"""

MIME_TYPES = {
    ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
    ".gif": "image/gif", ".webp": "image/webp", ".svg": "image/svg+xml",
}

TRANSITIONS = {
    "fade": {
        "css": "opacity {dur}ms ease",
        "initial": "", "active": "", "prev": "",
    },
    "slide": {
        "css": "transform {dur}ms ease, opacity {dur}ms ease",
        "initial": "transform: translateX(100%);",
        "active": "transform: translateX(0);",
        "prev": "transform: translateX(-100%);",
    },
    "zoom": {
        "css": "transform {dur}ms ease, opacity {dur}ms ease",
        "initial": "transform: scale(1.15);",
        "active": "transform: scale(1);",
        "prev": "",
    },
}


def _image_to_base64(path):
    ext = os.path.splitext(path)[1].lower()
    mime = MIME_TYPES.get(ext, "image/jpeg")
    with open(path, "rb") as f:
        data = base64.b64encode(f.read()).decode()
    return f"data:{mime};base64,{data}"


def _image_src(image):
    if image.startswith(("http://", "https://")):
        return image
    return _image_to_base64(image)


def generate_slideshow(images, interval=3000, transition="fade",
                       transition_duration=800, title="Photo Slideshow",
                       autoplay=True, controls=True):
    """Generate a self-contained HTML slideshow from images.

    Args:
        images: List of file paths or URLs.
        interval: Time per slide in ms.
        transition: 'fade', 'slide', or 'zoom'.
        transition_duration: Transition duration in ms.
        title: Page title.
        autoplay: Auto-advance slides.
        controls: Show prev/next buttons.

    Returns:
        Complete HTML string.
    """
    t = TRANSITIONS.get(transition, TRANSITIONS["fade"])
    srcs = [_image_src(img) for img in images]

    slides = "\n    ".join(
        f'<div class="slide{" active" if i == 0 else ""}" '
        f"style=\"background-image:url('{src}')\"></div>"
        for i, src in enumerate(srcs)
    )

    controls_html = ""
    if controls:
        controls_html = (
            '<div class="controls">'
            '<button onclick="prev()">&#9664;</button>'
            f'<span id="counter">1 / {len(srcs)}</span>'
            '<button onclick="next()">&#9654;</button>'
            '</div>'
        )

    return TEMPLATE.format(
        title=title,
        css_transition=t["css"].format(dur=transition_duration),
        initial_transform=t["initial"],
        active_transform=t["active"],
        prev_transform=t["prev"],
        slides=slides,
        controls=controls_html,
        autoplay_js=f"setInterval(next, {interval});" if autoplay else "",
    )


def create_slideshow_file(images, output_path, **kwargs):
    """Generate slideshow and write to file.

    Args:
        images: List of file paths or URLs.
        output_path: Output HTML file path.
        **kwargs: Same options as generate_slideshow.

    Returns:
        The output path.
    """
    html = generate_slideshow(images, **kwargs)
    with open(output_path, "w") as f:
        f.write(html)
    return output_path
