#!/usr/bin/env python3
"""Read weekly/history.enc (Josh's sealed Spotify lifetime history, see history_pack.py) for the weekly picks.

  WEEKLY_PASS=… python3 scripts/history_lookup.py summary
      totals, all-time and last-12-months top artists, faded favorites, artists he skips, his top songs year by year
  WEEKLY_PASS=… python3 scripts/history_lookup.py check "Title|Artist" "Title|Artist" …
      for each candidate: has he played the song through before, and how many lifetime plays the artist has

Never copy anything this prints into the public repo. It's for choosing songs and for the private email only.
"""
import base64, collections, json, os, struct, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from weekly_crypt import open_file  # noqa: E402
from history_pack import art_key, fnv, song_key  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load():
    pw = os.environ.get("WEEKLY_PASS", "")
    if not pw:
        sys.exit("set WEEKLY_PASS")
    return open_file(os.path.join(HERE, "weekly", "history.enc"), pw)


def artists_by_key(p):
    A = {}
    for name, v in p["a"].items():
        k = art_key(name)
        o = A.get(k)
        if not o or o[1][0] < v[0]:
            A[k] = (name, v)
    return A


def summary(p):
    A = sorted(p["a"].items(), key=lambda kv: -kv[1][0])
    to_y = int(p["to"][:4])
    by_year = collections.defaultdict(list)
    for r in p["t"]:
        if r[0] in p["m"]:
            by_year[r[3]].append((r[1], r[0]))
    out = {
        "span": [p["from"], p["to"]], "totals": p["tot"],
        "topArtistsAllTime": [[n, v[0], v[2], v[3]] for n, v in A[:50]],
        "topArtistsLast12Months": [[n, v[5]] for n, v in sorted(A, key=lambda kv: -kv[1][5])[:30] if v[5]],
        "fadedFavorites": [[n, v[0], v[4], v[3]] for n, v in A if v[0] >= 80 and v[3] <= to_y - 3][:30],
        "skippedArtists": [[n, v[0], v[1]] for n, v in A if v[1] >= 15 and v[1] >= 2 * v[0]][:30],
        "topSongsByYear": {str(y): [[p["m"][i][0], p["m"][i][1], n] for n, i in sorted(L, reverse=True)[:6]] for y, L in sorted(by_year.items())},
    }
    print(json.dumps(out, indent=1, ensure_ascii=False))


def check(p, pairs):
    b = base64.b64decode(p["k"])
    keys = set(struct.unpack("<%dI" % (len(b) // 4), b))
    A = artists_by_key(p)
    for x in pairs:
        title, _, artist = x.partition("|")
        a = A.get(art_key(artist))
        print(json.dumps({"title": title, "artist": artist,
                          "playedSongBefore": fnv(song_key(title) + "|" + art_key(artist)) in keys,
                          "artistLifetimePlays": a[1][0] if a else 0,
                          "artistYears": [a[1][2], a[1][3]] if a else None}, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("summary", "check"):
        sys.exit(__doc__)
    p = load()
    summary(p) if sys.argv[1] == "summary" else check(p, sys.argv[2:])
