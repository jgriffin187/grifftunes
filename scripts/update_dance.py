#!/usr/bin/env python3
"""Refreshes this week's Billboard charts that come from fan-made Spotify playlists, which copy the chart each week:

  update_dance.py             dance-top25.json      "Billboard Hot Dance/Electronic/EDM Songs Top 25 Weekly"
  update_dance.py christian   christian-top25.json  "Billboard Hot Christian Songs Top 50 Weekly" (the top 25 of it)

Spotify won't let personal developer apps read other people's playlists, so this reads each playlist's public embed page
(no sign-in, no API, nothing tied to Josh's Spotify account) from GitHub's servers. Covers come from Spotify's public
oEmbed info. Run daily by .github/workflows/update-dance.yml and update-christian.yml; safe to run by hand.
"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import date, datetime
from pathlib import Path

CHARTS = {'dance': '3X8oqr3qpVuTkreQwa0DAO', 'christian': '01iOQZomltdPmMJ4EvGV0o'}
CHART = sys.argv[1] if len(sys.argv) > 1 else 'dance'
if CHART not in CHARTS: sys.exit(f'Unknown chart "{CHART}". Pick one of: {", ".join(CHARTS)}')
PL = CHARTS[CHART]
OUT = Path(__file__).resolve().parent.parent / f'{CHART}-top25.json'
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36',
      'Accept-Language': 'en-US,en;q=0.9'}

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode('utf-8', 'replace')

def get_patient(url, tries=3, wait=60):
    """Like get(), but a passing Spotify hiccup (a timeout, a 5xx or 429 answer) gets another try a minute later."""
    for n in range(1, tries + 1):
        try: return get(url)
        except OSError as e:   # HTTPError, URLError and timeouts are all OSErrors
            if n == tries or (isinstance(e, urllib.error.HTTPError) and e.code < 500 and e.code != 429): raise
            print(f'Try {n} of {tries} failed ({e}); trying again in {wait} s', flush=True)
            time.sleep(wait)

def find(o, key):
    if isinstance(o, dict):
        if key in o: return o[key]
        for v in o.values():
            x = find(v, key)
            if x is not None: return x
    elif isinstance(o, list):
        for v in o:
            x = find(v, key)
            if x is not None: return x
    return None

def chart_date(text):
    m = re.search(r'([A-Z][a-z]+)\.? (\d{1,2}),? (\d{4})', text or '')
    if not m: return None
    for f in ('%B %d %Y', '%b %d %Y'):
        try: return datetime.strptime(f'{m[1]} {m[2]} {m[3]}', f).date().isoformat()
        except ValueError: pass
    return None

def main():
    html = get_patient(f'https://open.spotify.com/embed/playlist/{PL}')
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    if not m: sys.exit('No data in the embed page')
    data = json.loads(m[1])
    tl = find(data, 'trackList') or []
    rows = []
    for t in tl[:50]:
        uri = t.get('uri') or ''
        if not uri.startswith('spotify:track:'): continue
        rows.append({'id': uri.split(':')[-1], 'uri': uri, 'name': t.get('title') or '', 'artist': t.get('subtitle') or '',
                     'duration': t.get('duration') or 0})
    print(f'{len(tl)} items in the embed page, {len(rows)} songs')
    if len(rows) < 10: sys.exit(f'Only {len(rows)} songs found; leaving the old list alone')
    # the chart date is in the playlist's description ("November 21, 2026 (Week of …)")
    desc = find(data, 'description') or ''
    if not chart_date(desc):
        try:
            page = get(f'https://open.spotify.com/playlist/{PL}')
            for mm in re.finditer(r'<meta[^>]+(?:name|property)="(?:og:)?description"[^>]+content="([^"]*)"', page):
                if chart_date(mm[1]): desc = mm[1]; break
        except Exception as e:
            print('playlist page:', e)
    print('description:', desc[:160])
    old = json.loads(OUT.read_text(encoding='utf-8')) if OUT.exists() else None
    # every id on the playlist is kept (the Christian one has 50), so a song climbing into the top 25 shows where it came from
    ids = [r['id'] for r in rows]
    rows = rows[:25]
    old_ids = (old.get('ids') or [r['id'] for r in old['rows']]) if old else None
    if old_ids == ids:
        print('No change'); return
    # no date in the description (the usual case): Billboard publishes on Tuesdays, dated the Saturday after
    t = date.today()
    d = chart_date(desc) or date.fromordinal(t.toordinal() - (t.weekday() - 1) % 7 + 4).isoformat()
    prev = old.get('prev') if old else None
    if old and old.get('date') != d:
        prev = {'date': old['date'], 'ids': old_ids}
    have = {r['id']: r.get('img') for r in (old['rows'] if old else [])}
    for r in rows:
        r['img'] = have.get(r['id']) or ''
        if r['img']: continue
        try:
            j = json.loads(get('https://open.spotify.com/oembed?url=' + urllib.parse.quote(f'https://open.spotify.com/track/{r["id"]}')))
            r['img'] = j.get('thumbnail_url') or ''
        except Exception as e:
            print('cover', r['id'], e)
        time.sleep(0.5)
    OUT.write_text(json.dumps({'date': d, 'updated': date.today().isoformat(), 'prev': prev, **({'ids': ids} if len(ids) > len(rows) else {}), 'rows': rows}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'Saved {len(rows)} songs for {d}; #1 {rows[0]["name"]} – {rows[0]["artist"]}')

if __name__ == '__main__':
    main()
