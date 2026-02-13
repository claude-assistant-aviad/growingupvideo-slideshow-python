"""CLI for growingupvideo-slideshow."""
import argparse
import sys
from .slideshow import create_slideshow_file


def main():
    parser = argparse.ArgumentParser(
        prog="growingupvideo-slideshow",
        description="Generate HTML slideshows from photos with smooth CSS transitions.",
        epilog="For AI-powered video transitions, visit https://growingupvideo.com",
    )
    parser.add_argument("images", nargs="+", help="Image file paths or URLs")
    parser.add_argument("-o", "--output", default="slideshow.html", help="Output HTML file (default: slideshow.html)")
    parser.add_argument("-t", "--transition", choices=["fade", "slide", "zoom"], default="fade", help="Transition type")
    parser.add_argument("-i", "--interval", type=int, default=3000, help="Slide interval in ms")
    parser.add_argument("-d", "--duration", type=int, default=800, help="Transition duration in ms")
    parser.add_argument("--title", default="Photo Slideshow", help="Page title")
    parser.add_argument("--no-autoplay", action="store_true", help="Disable auto-advance")
    parser.add_argument("--no-controls", action="store_true", help="Hide navigation controls")

    args = parser.parse_args()

    create_slideshow_file(
        args.images, args.output,
        transition=args.transition,
        interval=args.interval,
        transition_duration=args.duration,
        title=args.title,
        autoplay=not args.no_autoplay,
        controls=not args.no_controls,
    )
    print(f"Slideshow created: {args.output} ({len(args.images)} images)")


if __name__ == "__main__":
    main()
