#!/usr/bin/env python3
"""Rank a public stats.fm profile's songs, favouring recent and heavy listening."""

import argparse
import json
import math
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api-v2.stats.fm/api/v1/users"
RANGES = ("weeks", "months", "lifetime")
PAGE = 500
MAX_OFFSET = 10_000  # the API answers 400 "Invalid offset" from here on


def fetch_range(user: str, name: str) -> list[dict]:
    items: list[dict] = []
    while len(items) < MAX_OFFSET:
        query = urllib.parse.urlencode({"range": name, "limit": PAGE, "offset": len(items)})
        request = urllib.request.Request(
            f"{API}/{urllib.parse.quote(user, safe='')}/top/tracks?{query}",
            headers={"User-Agent": "story-song-skill"},
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            page = json.load(response)["items"]
        items += page
        if len(page) < PAGE:
            return items
        time.sleep(0.4)
    print(f"warning: {name} stops at {len(items)} songs (API limit)", file=sys.stderr)
    return items


def rank(history: dict[str, list[dict]], weights: list[float]) -> list[tuple[float, str, list[int]]]:
    streams: dict[str, list[int]] = {}
    for index, name in enumerate(RANGES):
        for item in history[name]:
            track = item["track"]
            label = f"{track['name']} – {', '.join(a['name'] for a in track['artists'])}"
            streams.setdefault(label, [0] * len(RANGES))[index] += item["streams"] or 0
    peaks = [max((s[i] for s in streams.values()), default=0) or 1 for i in range(len(RANGES))]
    # The square root keeps one song on repeat from crushing all the others.
    scored = [
        (sum(w * math.sqrt(n / p) for w, n, p in zip(weights, counts, peaks)), label, counts)
        for label, counts in streams.items()
    ]
    return sorted(scored, key=lambda row: (-row[0], row[1]))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("user", help="the part after stats.fm/ in the profile link")
    parser.add_argument("--top", type=int, default=200, help="number of songs to print")
    parser.add_argument(
        "--weights", type=float, nargs=3, default=[0.4, 0.3, 0.3], metavar=("WEEKS", "MONTHS", "LIFETIME")
    )
    args = parser.parse_args()

    try:
        history = {name: fetch_range(args.user, name) for name in RANGES}
    except urllib.error.HTTPError as error:
        sys.exit(f"stats.fm answered {error.code}: check the username and that top tracks are public")
    except urllib.error.URLError as error:
        sys.exit(f"stats.fm is unreachable: {error.reason}")

    print("songs read: " + ", ".join(f"{name} {len(history[name])}" for name in RANGES))
    print("rank. song – artists [4 weeks / 6 months / lifetime streams]")
    for position, (_, label, counts) in enumerate(rank(history, args.weights)[: args.top], 1):
        print(f"{position}. {label} [{' / '.join(map(str, counts))}]")


if __name__ == "__main__":
    main()
