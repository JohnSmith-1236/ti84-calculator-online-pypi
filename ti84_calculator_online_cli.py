"""Command-line shortcut and practice topics for TI 84 Calculator Online."""

from __future__ import annotations

import argparse
import webbrowser

HOMEPAGE_LABEL = "Free TI 84 tool"
HOMEPAGE_URL = "https://ti84calculatonline.com/"
HOMEPAGE_DESCRIPTION = (
    "Free online graphing calculator for algebra, calculus, statistics, "
    "matrices, and scientific calculations. No download, no sign-up."
)

PRACTICE_TOPICS = [
    "Graphing functions: zeros, intercepts, and intersection points",
    "Tables of values: how outputs change as inputs increase",
    "Algebra: checking solutions against the original equation",
    "Trigonometry: degree mode versus radian mode",
    "Statistics lists: mean, sample standard deviation (Sx), "
    "population standard deviation (sigma x)",
    "Matrices: entering rows carefully and checking dimensions",
    "Scientific calculations: fractions, roots, powers, and notation",
]


def _print_homepage(markdown: bool) -> None:
    if markdown:
        print(f"[{HOMEPAGE_LABEL}]({HOMEPAGE_URL})")
    else:
        print(f"{HOMEPAGE_LABEL}: {HOMEPAGE_URL}")
        print(HOMEPAGE_DESCRIPTION)


def _print_topics() -> None:
    print("Suggested TI-84 practice topics:")
    for index, topic in enumerate(PRACTICE_TOPICS, start=1):
        print(f"{index}. {topic}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Print or open the TI 84 Calculator Online link, "
            "or list suggested practice topics."
        )
    )
    parser.add_argument(
        "resource",
        nargs="?",
        choices=["homepage"],
        help="Resource to print or open (default: homepage).",
    )
    parser.add_argument(
        "--markdown",
        action="store_true",
        help="Print the homepage link as Markdown.",
    )
    parser.add_argument(
        "--open",
        action="store_true",
        dest="open_browser",
        help="Open the homepage in your default web browser.",
    )
    parser.add_argument(
        "--topics",
        action="store_true",
        help="List suggested calculator practice topics.",
    )
    args = parser.parse_args(argv)

    if args.topics:
        _print_topics()
        return 0

    if args.open_browser:
        webbrowser.open(HOMEPAGE_URL)
    _print_homepage(markdown=args.markdown)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
