#!/usr/bin/env python3
"""GriffTunes Mission Control: checks everything, writes status.json (branch "status"), and opens a GitHub issue when a light
turns red (GitHub emails Josh), closing it when the light recovers.

Run by .github/workflows/mission-control.yml: hourly, and whenever the jukebox or the Mac mini reports in.
Everything written here is public: lights, times and versions only. Never keys, addresses or what's been playing.

  mission_control.py check STATUS_DIR    read STATUS_DIR/status.json, check, write it back
  mission_control.py alerts STATUS_DIR   open / close the issues to match status.json
"""
import json, os, re, sys, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
REPO = os.environ.get('GITHUB_REPOSITORY', 'jgriffin187/grifftunes')
OWNER = REPO.split('/')[0]
PAGE = f'https://{OWNER}.github.io/{REPO.split("/")[1]}/mission.html'
GH = f'https://github.com/{REPO}'
TZ = ZoneInfo('America/Denver')
UTC = timezone.utc
H = timedelta(hours=1)
D = timedelta(days=1)

def now():
    return datetime.now(UTC)

def api(path, method='GET', body=None):
    req = urllib.request.Request('https://api.github.com' + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'grifftunes-mission-control',
                                          **({'Authorization': 'Bearer ' + os.environ['GITHUB_TOKEN']} if os.environ.get('GITHUB_TOKEN') else {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or 'null')

def iso(t):
    return t.astimezone(UTC).strftime('%Y-%m-%dT%H:%M:%SZ') if t else None

def ts(s):
    """A saved time (ISO text) or None."""
    try: return datetime.fromisoformat(str(s).replace('Z', '+00:00')).astimezone(UTC)
    except ValueError: return None

def ms(n):
    """A jukebox time (milliseconds) or None. Times in the future are ignored."""
    try: t = datetime.fromtimestamp(float(n) / 1000, UTC)
    except (TypeError, ValueError, OverflowError, OSError): return None
    return t if t.year > 2020 and t < now() + H else None

def day(d):
    return f'{d:%b} {d.day}'

def load(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))

def runs(workflow):
    """(last finished run, last good run) of a GitHub job, any trigger."""
    rs = api(f'/repos/{REPO}/actions/workflows/{workflow}/runs?per_page=20&status=completed')['workflow_runs']
    good = next((r for r in rs if r['conclusion'] == 'success'), None)
    return (rs[0] if rs else None), good

def light(status, summary, detail='', fix=(), last=None, next=None, link=None, link_text=None):
    return dict(status=status, summary=summary, detail=detail, fix=list(fix), last=iso(last), next=next, link=link, linkText=link_text)

# ---------- the scheduled jobs ----------
def playlist_chart(t, name):
    """The dance and Christian charts: a daily job each, same kind of file."""
    url = f'{GH}/actions/workflows/update-{name}.yml'
    kw = dict(next='Every day, usually late morning to mid-afternoon', link=url, link_text='Open the job on GitHub')
    rerun = ['Open the job on GitHub, tap the newest run and read the red step.', 'Tap "Run workflow" to try again.']
    last, good = runs(f'update-{name}.yml')
    at = ts(good['updated_at']) if good else None
    kw['last'] = at
    d = load(f'{name}-top25.json'); rows = d['rows']
    if len(rows) < 15 or any(not r.get('id') or not r.get('name') for r in rows):
        return light('red', f'The chart is damaged: only {len(rows)} usable songs', fix=rerun, **kw)
    if not at or t - at > 3 * D + 12 * H:
        return light('red', 'No update for 3 days or more', fix=rerun, **kw)
    if t - at > 36 * H:
        return light('yellow', 'Missed a day', 'It tries again by itself every day.', rerun, **kw)
    if last['conclusion'] != 'success':
        return light('yellow', 'The last try failed', 'It tries again by itself every day.', rerun, **kw)
    cd = datetime.fromisoformat(d['date']).date(); old = (t.astimezone(TZ).date() - cd).days
    if old > 9:   # a chart is dated the Saturday after it comes out, so the next one is due 3 or 4 days past its date
        return light('yellow', f'The chart itself is stuck on {day(cd)}', 'The job runs, but the Spotify playlist it copies has stopped changing.',
                     ['Check whether the playlist is still kept up. If not, ask Claude to find another source.'], **kw)
    blank = sum(not r.get('img') for r in rows)
    if blank or len(rows) < 25:
        return light('yellow', f'{blank} covers missing' if blank else f'Only {len(rows)} of 25 songs', 'The chart still plays.', rerun, **kw)
    return light('green', f'25 songs, chart of {day(cd)}', **kw)

def dance(t, rep, st): return playlist_chart(t, 'dance')
def christian(t, rep, st): return playlist_chart(t, 'christian')

def hot100(t, rep, st):
    kw = dict(next='Wednesdays (GitHub sometimes runs it Thursday)', link=f'{GH}/actions/workflows/update-charts.yml', link_text='Open the job on GitHub')
    rerun = ['Open the job on GitHub, tap the newest run and read the red step.', 'Tap "Run workflow" to try again. If it finds nothing new, the free chart data it reads is late.']
    last, good = runs('update-charts.yml')
    kw['last'] = ts(good['updated_at']) if good else None
    weeks = load('hot100-top20.json')['weeks']; newest = max(weeks); have = datetime.fromisoformat(newest).date()
    if len(weeks[newest]) != 20 or any(not r[1] or not r[2] for r in weeks[newest]):
        return light('red', f'The chart of {day(have)} is damaged', fix=rerun, **kw)
    # due every Wednesday 15:17 UTC, bringing the chart dated that Saturday
    wed = (t - timedelta(days=(t.weekday() - 2) % 7)).replace(hour=15, minute=17, second=0, microsecond=0)
    if wed > t: wed -= 7 * D
    want = (wed + 3 * D).date()
    if have < want:
        late = t - wed
        if late > 4 * D or have < want - 7 * D:
            return light('red', f'Still on the chart of {day(have)}', f'The chart of {day(want)} should be in by now.', rerun, **kw)
        if late > 36 * H:
            return light('yellow', f'The chart of {day(want)} is late', fix=rerun, **kw)
    if last and last['conclusion'] != 'success':
        return light('yellow', 'The last try failed', f'The newest chart here is {day(have)}.', rerun, **kw)
    return light('green', f'Top 20 of {day(have)} is in', **kw)

def weekly(t, rep, st):
    kw = dict(next='Sundays at 8:38 PM', link='https://claude.ai', link_text='Open Claude')
    redo = ['In Claude, open your scheduled tasks and tap "GriffTunes This Week" to see the last run.',
            'If it stopped to ask about Spotify or Gmail, set those connectors to always allow, then run it again.']
    w = load('weekly/latest.json'); songs = w.get('songs') or []
    kw['last'] = ts(w.get('made'))
    lt = t.astimezone(TZ); have = datetime.fromisoformat(w['week']).date()
    monday = lt.date() - timedelta(days=lt.weekday())
    want = monday if (lt.weekday(), lt.hour) >= (0, 6) else monday - timedelta(days=7)
    if have < want:
        return light('red', 'No new picks this week', f'The newest list is for {day(have)}.', redo, **kw)
    ids = [s.get('id') for s in songs]
    if len(songs) < 15 or not all(ids):
        return light('red', f'The list is damaged: {len(songs)} songs', fix=redo, **kw)
    if lt.weekday() == 6 and lt.hour >= 22 and have <= lt.date():
        return light('yellow', "Tonight's picks aren't in yet", 'They were due at 8:38 PM.', redo, **kw)
    blank = sum(not s.get('img') for s in songs)
    bad = [f'{blank} covers missing' if blank else '', f'{len(songs)} songs instead of 25' if len(songs) != 25 else '', 'some songs are in there twice' if len(set(ids)) != len(ids) else '']
    bad = [b for b in bad if b]
    if bad:
        s = ', '.join(bad)
        return light('yellow', s[0].upper() + s[1:], 'The list still plays.', ["Ask Claude to repair this week's GriffTunes list."], **kw)
    return light('green', f'25 songs for the week of {day(have)}', **kw)

def backup(t, rep, st):
    kw = dict(next='The 1st of every month at 3:17 AM', link=f'{GH}/blob/main/RESTORE.md#monthly-backups-mac-mini', link_text='Backup instructions')
    fix = ['On the Mac mini, check that Google Drive for desktop is installed and signed in.',
           'Run the one-time setup command from the backup instructions. It makes a backup right away and reports in here.',
           'If it was already set up, read the end of ~/Library/Logs/grifftunes-backup.log.']
    b = rep.get('backup') or {}; at = ts(b.get('at')); tried = ts(b.get('failedAt'))
    kw['last'] = at
    lt = t.astimezone(TZ); due = lt.replace(day=1, hour=3, minute=17, second=0, microsecond=0)
    if due > lt: due = (due - 2 * D).replace(day=1)
    if not at:
        return light('red', 'No backup has reported in yet', 'None was found in Google Drive on Dec 22, 2026.', fix, **kw)
    if at >= due:
        return light('green', f'Saved {day(at.astimezone(TZ))}' + (f' ({b["mb"]} MB)' if b.get('mb') else ''), 'The Mac mini reported it saved to the Google Drive folder.', **kw)
    late = lt - due
    if late > 3 * D: return light('red', "This month's backup is missing", f'The last one was {day(at.astimezone(TZ))}.', fix, **kw)
    if tried and tried >= due: return light('yellow', "This month's backup failed", f'The last good one was {day(at.astimezone(TZ))}.', fix, **kw)
    if late > D: return light('yellow', "This month's backup is late", 'It runs the next time the Mac mini is awake.', fix, **kw)
    return light('green', f'Saved {day(at.astimezone(TZ))}', "This month's backup is due today.", **kw)

# ---------- the jukebox (it reports in about once an hour while GriffTunes is open) ----------
QUIET = 2 * H + timedelta(minutes=15)

def jb(rep):
    j = rep.get('jukebox') or {}
    return j, ts(j.get('at'))

def silent(at, t):
    if not at: return light('gray', 'Waiting for the first report from the jukebox')
    if t - at > QUIET: return light('gray', 'Unknown while the jukebox is off', last=at)

def jukebox(t, rep, st):
    j, at = jb(rep)
    kw = dict(last=at, next='Reports in about every hour while GriffTunes is open')
    fix = ['Check that the Chromebox is on, online and has GriffTunes open.',
           'If it is, the GitHub key may have run out: Settings → Connections → This Week. RESTORE.md says how to make a new one.']
    if not at: return light('gray', 'Waiting for the first report', 'It starts once the jukebox has updated itself.', **kw)
    if t - at > D: return light('red', 'Silent for more than a day', fix=fix, **kw)
    if t - at > QUIET: return light('gray', 'Off or asleep', 'Normal for an evening. It turns red after a full day.', **kw)
    return light('green', 'On and reporting', **kw)

def spotify(t, rep, st):
    j, at = jb(rep)
    s = silent(at, t)
    if s: return s
    if not j.get('spotify'):
        return light('red', 'Signed out of Spotify', fix=['On the jukebox: Settings → Music → Music source → Connect.'], last=at)
    if j.get('search') == 'blocked':
        since = ms(j.get('searchSince'))
        return light('yellow', 'Search is blocked' + (f' since {day(since.astimezone(TZ))}' if since else ''), 'Playback and saved songs still work.',
                     ["Wait: the jukebox checks again every 2 hours. A new Client ID doesn't help."], last=at)
    if j.get('slow'):
        return light('yellow', 'Spotify asked GriffTunes to slow down', 'It waits, then carries on by itself.', last=at)
    return light('green', 'Signed in, search working' if j.get('search') == 'ok' else 'Signed in', last=at)

def finder(t, rep, st):
    j, at = jb(rep)
    s = silent(at, t)
    if s: return s
    f = j.get('finder') or {}
    ran = max([x for x in (ms(f.get('at')), ms(f.get('done'))) if x], default=None)
    kw = dict(last=ran, next='1 to 6 AM, when nothing is playing')
    if not f.get('on'): return light('gray', 'Turned off in Settings', **kw)
    # nights the jukebox was seen on (1 to 6 AM) since the finder last did anything
    idle = [n for n in st.get('nights', []) if not ran or n > ran.astimezone(TZ).date().isoformat()]
    if len(idle) >= 3:
        return light('red', f'Nothing done for {len(idle)} nights', fix=['On the jukebox: Settings → System shows why it is waiting.', 'If Spotify search is blocked, it carries on once the block ends.'], **kw)
    if f.get('stop') and ran and t - ran < 30 * H:
        return light('yellow', "Stopped early: Spotify couldn't be reached" if f['stop'] == 'unreachable' else 'Stopped early: Spotify asked it to slow down', 'It tries again tonight.', **kw)
    if not ran: return light('gray', 'No run seen yet', **kw)
    done, looked = ms(f.get('done')), ms(f.get('at'))
    if done and (not looked or done >= looked): return light('green', 'All caught up, nothing left to find', **kw)
    return light('green', f'{int(f.get("n") or 0)} songs looked up on {day(ran.astimezone(TZ))}', 'Nothing done since then. It turns red after 3 idle nights.' if idle else '', **kw)

def releases(t, rep, st):
    """New Releases: the jukebox rebuilds it from Friday 5 AM, once nothing is playing, or by noon."""
    j, at = jb(rep)
    s = silent(at, t)
    if s: return s
    f = j.get('releases')
    if not f: return light('gray', 'Waiting for the jukebox to update to 1.77')
    built, n = ms(f.get('at')), int(f.get('n') or 0)
    kw = dict(last=built, next='Fridays, 5 AM to noon')
    lt = t.astimezone(TZ); fri = lt.replace(hour=5, minute=0, second=0, microsecond=0) - timedelta(days=(lt.weekday() - 4) % 7)
    if fri > lt: fri -= 7 * D
    fix = ['On the jukebox, open the New Releases tab. That starts a rebuild and says why if it can\'t.']
    if built and built >= fri:
        st.pop('nrLate', None)
        if not n: return light('red', 'The new list is empty', fix=fix, **kw)
        if f.get('partial') and t - built > 8 * H:
            return light('yellow', 'Only partly built', f'{n} albums so far. The jukebox keeps topping it up.', fix, **kw)
        return light('green', f'{n} albums for the week of {day(fri)}', **kw)
    # overdue: the clock starts when the jukebox is first seen on with the old list, so a jukebox that was off isn't blamed
    if (st.get('nrLate') or {}).get('week') != fri.date().isoformat(): st['nrLate'] = {'week': fri.date().isoformat(), 'at': iso(t)}
    late = t - ts(st['nrLate']['at'])
    said = "Still last week's list" if built else 'No list yet'
    if late > 3 * D: return light('red', said, f'The list of {day(fri)} is more than 3 days late.', fix, **kw)
    if j.get('search') == 'blocked': return light('yellow', said, 'Spotify search is blocked. It rebuilds once search is back.', **kw)
    if late > 8 * H: return light('yellow', said, 'It should have been rebuilt by now.', fix, **kw)
    return light('green', 'This week\'s list is on its way', 'It rebuilds when nothing is playing, or by noon.', **kw)

def clock(st, key, week, t):
    """How long something has been overdue, counted from when the jukebox was first seen on with it (so an evening off isn't blamed)."""
    late = st.setdefault('late', {})
    if (late.get(key) or {}).get('week') != week: late[key] = {'week': week, 'at': iso(t)}
    return t - ts(late[key]['at'])

def on_time(st, key):
    st.get('late', {}).pop(key, None)

def job(rep, name):
    return ((rep.get('jukebox') or {}).get('jobs') or {}).get(name)

WAIT = 'Waiting for the jukebox to update to 1.78'

def playlist(t, rep, st):
    s = silent(jb(rep)[1], t)
    if s: return s
    p = job(rep, 'playlist')
    if p is None: return light('gray', WAIT)
    kw = dict(next='Sunday night, after the new picks arrive')
    want = load('weekly/latest.json')['week']; name = day(datetime.fromisoformat(want).date())
    if p.get('built') and p.get('week') == want:
        on_time(st, 'playlist'); return light('green', f'The Spotify playlist for {name} is made', **kw)
    if not p.get('allowed'):
        return light('yellow', "GriffTunes isn't allowed to make playlists", fix=['On the jukebox, sign in to Spotify again: Settings → Connections.'], **kw)
    late = clock(st, 'playlist', want, t)
    said, fix = f"The Spotify playlist for {name} isn't made yet", ['Reload GriffTunes on the jukebox. It tries again within 2 minutes.', 'The picks still play from the This Week tab.']
    if late > 3 * D: return light('red', said, 'It keeps failing.', fix, **kw)
    if late > 12 * H: return light('yellow', said, 'The jukebox tries every 30 minutes.', fix, **kw)
    return light('green', f'The playlist for {name} is on its way', **kw)

def ratings(t, rep, st):
    s = silent(jb(rep)[1], t)
    if s: return s
    r = job(rep, 'ratings')
    if r is None: return light('gray', WAIT)
    sent = ms(r.get('at'))
    kw = dict(last=sent, next='After you rate songs, and Sunday afternoons')
    if not r.get('on'): return light('gray', 'Not set up on the jukebox', **kw)
    fix = ['On the jukebox: Settings → Connections → This Week shows the key and passphrase.', 'Then Settings → DJ Griff → 🆕 This Week, and send your ratings by hand.']
    if r.get('why') == 'key': return light('red', 'GitHub turned the key down', "Claude's picks can't learn from your ratings.", fix, **kw)
    lt = t.astimezone(TZ); sun = lt.replace(hour=12, minute=0, second=0, microsecond=0) - timedelta(days=(lt.weekday() + 1) % 7)
    if sun > lt: sun -= 7 * D
    # a push up to 12 hours before Sunday noon counts: the jukebox doesn't send again that soon
    if sent and sent >= sun - 12 * H: on_time(st, 'ratings')
    else:
        late = clock(st, 'ratings', sun.date().isoformat(), t)
        if late > D: return light('red', 'Ratings are more than a day late', "Claude's picks can't learn from your ratings.", fix, **kw)
        if late > 4 * H: return light('yellow', 'Ratings are late', 'The jukebox tries every 30 minutes on Sundays.', fix, **kw)
    if (r.get('n') or 0) >= 2: return light('yellow', "The last tries didn't go through", 'It tries again by itself.', fix, **kw)
    return light('green', 'Claude has your ratings' if sent else 'Nothing to send yet', **kw)

def djprofile(t, rep, st):
    s = silent(jb(rep)[1], t)
    if s: return s
    if job(rep, 'playlist') is None: return light('gray', WAIT)
    at = ms(job(rep, 'profile'))
    kw = dict(last=at, next='About once a day')
    if at and t - at < 26 * H:
        on_time(st, 'djprofile'); return light('green', 'Knows your latest music', **kw)
    late = clock(st, 'djprofile', iso(at) or 'none', t)
    fix = ['On the jukebox: Settings → DJ Griff → Josh DJ, and rebuild it by hand. It says what went wrong.']
    if late > 3 * D: return light('red', 'Not refreshed for days', 'The Josh DJ still plays, from what it knew before.', fix, **kw)
    if late > 12 * H: return light('yellow', 'The daily refresh is late', 'The Josh DJ still plays, from what it knew before.', fix, **kw)
    return light('green', "Today's refresh is on its way", **kw)

# ---------- DJ Griff ----------
def link(rep, t, name, has_key, no_key, good, broken, key_fix, detail, red_after=D):
    """One of DJ Griff's connections, from what the jukebox noted the last times it used or checked it."""
    s = silent(jb(rep)[1], t)
    if s: return s
    dj = (rep.get('jukebox') or {}).get('dj')
    if dj is None: return light('gray', WAIT)
    if not dj.get(has_key): return light('gray', no_key)
    x = dj.get(name) or {}; ok, since, n, why = ms(x.get('ok')), ms(x.get('since')), x.get('n') or 0, x.get('why')
    kw = dict(last=ok)
    if n and why == 'key': return light('red', f'{broken}: the key was turned down', detail, key_fix, **kw)
    if n >= 2:
        said = {'quota': 'the allowance is used up', 'net': 'no answer', 'server': 'Google is having trouble'}.get(why, 'the request was refused')
        fix = ['Usually clears up by itself within a day.'] if why in ('quota', 'server') else key_fix
        return light('red' if since and t - since > red_after else 'yellow', f'{broken}: {said}', detail, fix, **kw)
    if not ok: return light('gray', 'Not used yet', **kw)
    return light('green', good, **kw)

def gemini(t, rep, st):
    x = link(rep, t, 'gem', 'gemKey', 'No Gemini key on the jukebox', 'Gemini is answering', "Gemini isn't answering",
             ['Check the Writing key: Settings → DJ Griff → Setup. A new one comes from aistudio.google.com.'],
             'DJ Griff has nothing to say, and "Hey DJ" only understands simple requests.', 2 * D)
    dj = (rep.get('jukebox') or {}).get('dj') or {}
    if x['status'] == 'green' and dj.get('model') is False:
        x.update(status='yellow', summary='The main Gemini model was retired', detail='A backup model writes song intros, but roasts and spoken replies need the main one.',
                 fix=['Ask Claude to move GriffTunes to a newer Gemini model.'])
    x['next'] = 'Used as he talks, and checked once a day'
    return x

def voice(t, rep, st):
    x = link(rep, t, 'voice', 'voiceKey', 'No voice key on the jukebox', 'Google Text-to-Speech is answering', "His voice isn't working",
             ['Check the Voice key: Settings → DJ Griff → Setup. In Google Cloud, Text-to-Speech has to be on, with billing.'], "DJ Griff can't talk.", 2 * D)
    x['next'] = 'Used as he talks, and checked once a day'
    return x

def onair(t, rep, st):
    clip = link(rep, t, 'clip', 'wiimSet', 'The WiiM is not set up for DJ Griff', 'His clips upload', "His clips won't upload",
                ['Check the Firebase bucket: Settings → DJ Griff → Setup.'], "DJ Griff can't be heard.")
    wiim = link(rep, t, 'wiim', 'wiimSet', 'The WiiM is not set up for DJ Griff', 'The WiiM is answering', "The jukebox can't reach the WiiM",
                ['On the jukebox: open the app launcher and tap GriffTunes Helper. It has to be started once after the Chromebox restarts.', 'Without the helper: Settings → Connections → Trust the WiiM, then Advanced → Proceed. Chrome forgets this about once a week.', 'If that fails, check that the WiiM is plugged in.'],
                'DJ Griff and the Fitz bell have no sound.')
    rank = {'red': 3, 'yellow': 2, 'green': 1, 'gray': 0}
    x = clip if rank[clip['status']] > rank[wiim['status']] else wiim
    if x['status'] == 'green':
        x = light('green', 'The WiiM is answering, and his clips upload' if clip['status'] == wiim['status'] == 'green' else x['summary'], last=ts(x['last']))
    x['next'] = 'WiiM checked every 20 minutes, clips as he talks'
    return x

def version(t, rep, st):
    j, at = jb(rep)
    m = re.search(r"const GT_VERSION='([^']+)'", (ROOT / 'index.html').read_text(encoding='utf-8'))
    live = m[1] if m else '?'
    s = silent(at, t)
    if s:
        s['detail'] = f'Newest version: {live}'
        return s
    v = j.get('version')
    if v == live:
        st.pop('behind', None)
        return light('green', f'Running {v}, the newest', last=at)
    if (st.get('behind') or {}).get('live') is None: st['behind'] = {'live': live, 'at': iso(t)}
    late = t - ts(st['behind']['at'])
    fix = ['Tap Update at the top of the jukebox screen, or reload the page.']
    said = f'Running {v}; the newest is {live}'
    if late > 3 * D: return light('red', said, 'Behind for 3 days or more.', fix, last=at)
    if late > D: return light('yellow', said, 'Behind for more than a day.', fix, last=at)
    return light('green', said, 'It updates by itself at a quiet moment.', last=at)

LIGHTS = [('dance', 'Dance chart', 'jobs', dance), ('christian', 'Christian chart', 'jobs', christian), ('hot100', 'Hot 100', 'jobs', hot100), ('weekly', 'This Week picks', 'jobs', weekly),
          ('playlist', 'This Week playlist', 'jobs', playlist), ('ratings', 'Ratings to Claude', 'jobs', ratings),
          ('releases', 'New Releases', 'jobs', releases), ('djprofile', 'Josh DJ profile', 'jobs', djprofile), ('backup', 'Offsite backup', 'jobs', backup), ('finder', 'Overnight song finder', 'jobs', finder),
          ('gemini', 'Writing (Gemini)', 'dj', gemini), ('voice', 'Voice', 'dj', voice), ('onair', 'On the speakers', 'dj', onair),
          ('jukebox', 'Jukebox', 'jukebox', jukebox), ('spotify', 'Spotify', 'jukebox', spotify), ('version', 'Version', 'jukebox', version)]

# ---------- reports ----------
def take_report(S, t):
    """A report from the jukebox or the Mac mini arrives as a repository_dispatch event. Only known fields are kept."""
    try: ev = json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_text())
    except (KeyError, OSError, ValueError): return
    kind, p = ev.get('action'), ev.get('client_payload') or {}
    if os.environ.get('GITHUB_EVENT_NAME') != 'repository_dispatch' or not isinstance(p, dict): return
    num = lambda v: v if isinstance(v, (int, float)) and not isinstance(v, bool) else None
    one = lambda v, ok: v if v in ok else None
    if kind == 'jukebox-report':
        f = p.get('finder') if isinstance(p.get('finder'), dict) else {}
        S['reports']['jukebox'] = {
            'at': iso(t), 'version': str(p.get('version') or '')[:12] if re.fullmatch(r'[\d.]{1,12}', str(p.get('version') or '')) else '?',
            'spotify': p.get('spotify') is True, 'search': one(p.get('search'), ('ok', 'blocked')), 'searchSince': num(p.get('searchSince')), 'slow': p.get('slow') is True,
            'finder': {'on': f.get('on') is True, 'at': num(f.get('at')), 'n': num(f.get('n')), 'done': num(f.get('done')), 'stop': one(f.get('stop'), ('slow', 'unreachable'))}}
        r = p.get('releases')
        if isinstance(r, dict): S['reports']['jukebox']['releases'] = {'at': num(r.get('at')), 'n': num(r.get('n')), 'partial': r.get('partial') is True}
        J = S['reports']['jukebox']; obj = lambda v: v if isinstance(v, dict) else {}
        con = lambda v: {'ok': num(obj(v).get('ok')), 'since': num(obj(v).get('since')), 'n': num(obj(v).get('n')), 'why': one(obj(v).get('why'), ('key', 'quota', 'net', 'server', 'bad'))}
        if isinstance(p.get('jobs'), dict):
            q = p['jobs']; ra, pl = obj(q.get('ratings')), obj(q.get('playlist')); wk = str(pl.get('week') or '')
            J['jobs'] = {'profile': num(q.get('profile')), 'ratings': {'on': ra.get('on') is True, 'at': num(ra.get('at')), **{k: v for k, v in con(ra).items() if k in ('n', 'why')}},
                         'playlist': {'week': wk if re.fullmatch(r'\d{4}-\d\d-\d\d', wk) else None, 'built': pl.get('built') is True, 'allowed': pl.get('allowed') is True}}
        if isinstance(p.get('dj'), dict):
            d = p['dj']
            J['dj'] = {**{k: d.get(k) is True for k in ('gemKey', 'voiceKey', 'wiimSet', 'model')}, **{k: con(d.get(k)) for k in ('gem', 'voice', 'clip', 'wiim')}}
        lt = t.astimezone(TZ)
        if 2 <= lt.hour < 6:   # on during the finder's hours (2, not 1: give it an hour to get going)
            S['state']['nights'] = sorted(set(S['state'].get('nights', []) + [lt.date().isoformat()]))[-14:]
    elif kind == 'backup-report':
        b = S['reports'].setdefault('backup', {})
        if p.get('ok') is True: b.update(at=iso(t), mb=num(p.get('mb')))
        else: b['failedAt'] = iso(t)

def check(folder, t=None):
    t = t or now(); f = Path(folder) / 'status.json'
    S = json.loads(f.read_text()) if f.exists() else {}
    S.setdefault('reports', {}); S.setdefault('state', {})
    take_report(S, t)
    before = {x['id']: x for x in S.get('lights', [])}; out = []
    for id_, name, group, fn in LIGHTS:
        try: x = fn(t, S['reports'], S['state'])
        except Exception as e:
            print(id_, 'check failed:', repr(e))
            x = light('gray', "Couldn't be checked just now", 'Mission Control tries again within the hour.')
        old = before.get(id_, {})
        x = dict(id=id_, name=name, group=group, **x)
        x['since'] = old['since'] if old.get('status') == x['status'] and old.get('since') else iso(t)
        out.append(x); print(f'{x["status"]:6} {name}: {x["summary"]}')
    S.update(v=1, checked=iso(t), lights=out)
    f.write_text(json.dumps(S, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    return S

# ---------- emails, by way of GitHub issues ----------
def alerts(folder):
    S = json.loads((Path(folder) / 'status.json').read_text())
    issues = {}
    for i in api(f'/repos/{REPO}/issues?state=open&labels=mission-control&per_page=100'):
        m = re.search(r'<!-- mc:(\w+) -->', i.get('body') or '')
        if m and i['user']['login'] == 'github-actions[bot]': issues[m[1]] = i
    for x in S['lights']:
        i = issues.get(x['id'])
        if x['group'] == 'dj': x['name'] = 'DJ Griff · ' + x['name']
        if x['status'] == 'red' and not i:
            steps = '\n'.join(f'{n}. {s}' for n, s in enumerate(x['fix'], 1))
            body = (f'@{OWNER} **{x["name"]}** turned red.\n\n**What\'s wrong:** {x["summary"]}. {x["detail"]}\n\n'
                    + (f'**What to do:**\n\n{steps}\n\n' if steps else '') + (f'[{x["linkText"]}]({x["link"]})\n\n' if x['link'] else '')
                    + f'[Open Mission Control]({PAGE})\n\nThis closes by itself when it\'s fixed.\n\n<!-- mc:{x["id"]} -->')
            r = api(f'/repos/{REPO}/issues', 'POST', {'title': f'🔴 GriffTunes: {x["name"]}: {x["summary"]}', 'body': body, 'labels': ['mission-control']})
            print('opened', r['html_url'])
        elif i and x['status'] in ('green', 'yellow'):
            api(f'/repos/{REPO}/issues/{i["number"]}/comments', 'POST', {'body': f'@{OWNER} 🟢 **{x["name"]}** is working again: {x["summary"]}.\n\n[Open Mission Control]({PAGE})'})
            api(f'/repos/{REPO}/issues/{i["number"]}', 'PATCH', {'state': 'closed', 'state_reason': 'completed'})
            print('closed', i['html_url'])

if __name__ == '__main__':
    {'check': check, 'alerts': alerts}[sys.argv[1]](sys.argv[2])
