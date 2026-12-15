#!/usr/bin/env python3
"""Turn a Spotify "Extended streaming history" export into weekly/history.enc, the sealed lifetime-listening file that
Josh DJ (the jukebox) and the weekly picks agent read. The export itself never goes in the repo; only the sealed file does.

  WEEKLY_PASS=… python3 scripts/history_pack.py "<folder with Streaming_History_Audio_*.json>" weekly/history.enc

Only music is kept (no podcasts, audiobooks or videos), and only what the DJ needs: no IP addresses, countries or devices.
A play counts when 30 seconds or more were heard; a skip is the next button (or Spotify's "skipped") before 45 seconds.

The sealed JSON (gzipped, then AES-GCM like josh.enc, see weekly_crypt.py):
  v, at (ms), from / to (dates), tot {plays, hours, tracks, artists}, yr {year: [plays, hours]}
  t: [[trackId, plays, skips, peakYear, lastPlayedDay, firstYear], …]   songs played or skipped 2+ times
     (peakYear: the year he played it most; lastPlayedDay: days since 1970-01-01, 0 if never played through)
  m: {trackId: [name, artist, album]}   the songs he played 5+ times (more plays than skips), no Christmas songs
  a: {artist: [plays, skips, firstYear, lastYear, peakYear, playsInTheLastYear]}   every artist he ever played
  k: base64 of sorted 32-bit FNV-1a hashes of "songKey|artKey" (dj.js) for every song he ever played through
"""
import base64, collections, datetime, glob, gzip, json, os, re, struct, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from weekly_crypt import seal_bytes  # noqa: E402

XMAS = re.compile(r"christmas|xmas|x-mas|holiday|noel|navidad", re.I)


def fold(s):
    s = unicodedata.normalize("NFD", str(s or ""))
    return re.sub("[̀-ͯ]", "", s).lower()


def lead(a):
    return re.split(r"\s*,\s*|\s+(?:feat\.?|ft\.?|featuring)\s+", str(a or ""), flags=re.I)[0].strip()


def art_key(a):
    k = re.sub(r"^the\s+", "", fold(lead(a))).replace("&", "and")
    return re.sub(r"[^a-z0-9$]", "", k)


def song_key(n):
    k = re.sub(r"\s*[\(\[][^)\]]*[\)\]]", "", fold(n))
    k = re.sub(r"\s+-\s+.*$", "", k)
    return re.sub(r"[^a-z0-9]", "", k)


def fnv(s):
    h = 0x811C9DC5
    for ch in s:
        h ^= ord(ch)
        h = (h * 0x01000193) & 0xFFFFFFFF
    return h


def build(folder):
    rows = []
    for f in sorted(glob.glob(os.path.join(folder, "Streaming_History_Audio_*.json"))):
        rows += json.load(open(f, encoding="utf-8"))
    rows = [r for r in rows if r.get("spotify_track_uri") and r.get("master_metadata_track_name")]
    if not rows:
        sys.exit("no music plays found in " + folder)
    end = max(r["ts"] for r in rows)
    end_dt = datetime.datetime.fromisoformat(end.replace("Z", "+00:00"))
    year_ago = (end_dt - datetime.timedelta(days=365)).isoformat()[:19]
    T, A, Y, keys = {}, {}, collections.defaultdict(lambda: [0, 0.0]), set()
    for r in rows:
        tid = r["spotify_track_uri"].split(":")[-1]
        name, artist, album = r["master_metadata_track_name"], r["master_metadata_album_artist_name"] or "", r["master_metadata_album_album_name"] or ""
        ms, ts = int(r.get("ms_played") or 0), r["ts"]
        y = int(ts[:4])
        played = ms >= 30000
        skip = (r.get("skipped") or r.get("reason_end") == "fwdbtn") and ms < 45000
        t = T.setdefault(tid, {"n": name, "a": artist, "al": album, "p": 0, "k": 0, "yrs": collections.Counter(), "last": "", "first": 9999})
        a = A.setdefault(artist, {"p": 0, "k": 0, "yrs": collections.Counter(), "recent": 0})
        if played:
            t["p"] += 1; t["yrs"][y] += 1; t["last"] = max(t["last"], ts); t["first"] = min(t["first"], y)
            a["p"] += 1; a["yrs"][y] += 1
            if ts[:19] >= year_ago:
                a["recent"] += 1
            Y[y][0] += 1; Y[y][1] += ms / 3.6e6
            keys.add(song_key(name) + "|" + art_key(artist))
        if skip:
            t["k"] += 1; a["k"] += 1
    day = lambda ts: (datetime.datetime.fromisoformat(ts.replace("Z", "+00:00")).date() - datetime.date(1970, 1, 1)).days if ts else 0
    peak = lambda c: max(c.items(), key=lambda kv: (kv[1], kv[0]))[0] if c else 0
    t_rows, meta = [], {}
    for tid, t in T.items():
        if t["p"] >= 2 or t["k"] >= 2:
            t_rows.append([tid, t["p"], t["k"], peak(t["yrs"]), day(t["last"]), t["first"] if t["p"] else 0])
        if t["p"] >= 5 and t["p"] > t["k"] and not XMAS.search(t["n"] + " " + t["al"]):
            meta[tid] = [t["n"], t["a"], t["al"]]
    t_rows.sort(key=lambda x: -x[1])
    arts = {}
    for name, a in A.items():
        if a["p"] or a["k"] >= 2:
            ys = sorted(a["yrs"])
            arts[name] = [a["p"], a["k"], ys[0] if ys else 0, ys[-1] if ys else 0, peak(a["yrs"]), a["recent"]]
    hk = sorted(fnv(k) for k in keys)
    pack = {
        "v": 1, "at": int(datetime.datetime.now(datetime.timezone.utc).timestamp() * 1000),
        "from": min(r["ts"] for r in rows)[:10], "to": end[:10],
        "tot": {"plays": sum(v[0] for v in Y.values()), "hours": round(sum(v[1] for v in Y.values())),
                "tracks": sum(1 for t in T.values() if t["p"]), "artists": sum(1 for a in A.values() if a["p"])},
        "yr": {str(y): [v[0], round(v[1])] for y, v in sorted(Y.items())},
        "t": t_rows, "m": meta, "a": arts,
        "k": base64.b64encode(b"".join(struct.pack("<I", h) for h in hk)).decode(),
    }
    return pack


if __name__ == "__main__":
    pw = os.environ.get("WEEKLY_PASS", "")
    if len(sys.argv) != 3 or not pw:
        sys.exit('usage: WEEKLY_PASS=… history_pack.py "<export folder>" weekly/history.enc')
    pack = build(sys.argv[1])
    raw = gzip.compress(json.dumps(pack, separators=(",", ":"), ensure_ascii=False).encode(), 9)
    open(sys.argv[2], "w").write(seal_bytes(raw, pw, gz=True))
    print(f"{sys.argv[2]}: {len(pack['t'])} songs, {len(pack['m'])} favorites, {len(pack['a'])} artists, {len(raw)//1024} KB gzipped")
