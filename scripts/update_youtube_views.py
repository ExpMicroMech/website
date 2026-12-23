#!/usr/bin/env python3
"""Total the views of the lecture playlists and save them to _data/youtube.json.

Uses the YouTube Data API v3; set the YOUTUBE_API_KEY environment variable.
Without a key the script does nothing. On any API error the old data is kept.
"""
import datetime
import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

PLAYLISTS = [
    "PLo_ZiAxtCLkq8aTrEu622S82UmWSDJpEX",  # FIB (2026 recording)
    "PLo_ZiAxtCLkqaujdC4pnAF7_rmQ0bPiqT",  # EBSD (2021 recording)
    "PLo_ZiAxtCLkr1Voqk27Xb_LuJicH1vUjQ",  # EM characterization (SEM, EDS, FIB)
]
OUT = Path(__file__).resolve().parent.parent / "_data" / "youtube.json"


def api(endpoint, **params):
    params["key"] = os.environ["YOUTUBE_API_KEY"]
    url = f"https://www.googleapis.com/youtube/v3/{endpoint}?{urllib.parse.urlencode(params)}"
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as err:
        # Do not print the URL: it contains the key.
        raise SystemExit(f"YouTube API error {err.code} on {endpoint}") from None


def video_ids(playlist):
    ids, token = [], ""
    while True:
        page = api("playlistItems", part="contentDetails", playlistId=playlist, maxResults=50, pageToken=token)
        ids += [item["contentDetails"]["videoId"] for item in page["items"]]
        token = page.get("nextPageToken")
        if not token:
            return ids


def main():
    if not os.environ.get("YOUTUBE_API_KEY"):
        print("::notice::YOUTUBE_API_KEY is not set, so view counts were not updated.")
        return
    series, views = {}, {}
    for playlist in PLAYLISTS:
        ids = video_ids(playlist)
        for start in range(0, len(ids), 50):
            page = api("videos", part="statistics", id=",".join(ids[start:start + 50]))
            views.update({v["id"]: int(v["statistics"].get("viewCount", 0)) for v in page["items"]})
        found = [i for i in ids if i in views]
        if not found:
            raise SystemExit(f"No videos found in {playlist}; data left unchanged.")
        series[playlist] = {"videos": len(found), "views": sum(views[i] for i in found)}
    data = {
        "updated": datetime.date.today().isoformat(),
        "total": sum(views.values()),  # each video counted once
        "videos": len(views),
        "series": series,
    }
    OUT.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"{data['total']} views across {data['videos']} videos")


if __name__ == "__main__":
    main()
