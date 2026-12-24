#!/usr/bin/env python3
"""GriffTunes WiiM helper: a tiny relay that runs in the Chromebox's own Linux.

The WiiM only answers over https, with a homemade certificate that Chrome stops trusting after about a week.
GriffTunes asks this helper instead (http://127.0.0.1:8337, this Chromebox only) and the helper asks the WiiM.

It is deliberately narrow: only GriffTunes' own page may use it, only addresses on the home network are contacted,
and only the four commands GriffTunes needs are passed on. Standard library only. Setup: helper/setup.sh
"""
import http.client
import ipaddress
import json
import os
import re
import ssl
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

VERSION = 1
PORT = int(os.environ.get('GT_HELPER_PORT', '8337'))
WIIM_PORT = int(os.environ.get('GT_WIIM_PORT', '443'))      # only changed by the tests
ORIGIN = 'https://jgriffin187.github.io'
TIMEOUT = 5                                                 # GriffTunes itself gives up after 8 seconds
HOME = [ipaddress.ip_network(n) for n in ('10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16')]
OK = re.compile(
    r'getStatusEx'
    r'|setPlayerCmd:stop'
    r'|setPlayerCmd:vol:(?:100|[1-9]?[0-9])'
    r"|setPlayerCmd:play:https://(?:firebasestorage\.googleapis\.com|jgriffin187\.github\.io)/[A-Za-z0-9._~%/?=&!'()*-]+")

# The certificate can't be checked (it's homemade), the same as choosing Proceed in Chrome.
TLS = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
TLS.check_hostname = False
TLS.verify_mode = ssl.CERT_NONE
TLS.set_ciphers('DEFAULT@SECLEVEL=0')                       # small devices often have short keys


def home_ip(text):
    try:
        ip = ipaddress.IPv4Address(text)
    except ValueError:
        return None
    return str(ip) if any(ip in n for n in HOME) else None


def ask_wiim(ip, command):
    c = http.client.HTTPSConnection(ip, WIIM_PORT, timeout=TIMEOUT, context=TLS)
    try:
        c.request('GET', '/httpapi.asp?command=' + command)
        r = c.getresponse()
        r.read(65536)
        return r.status
    finally:
        c.close()


class Handler(BaseHTTPRequestHandler):
    timeout = 15

    def reply(self, code, **body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Vary', 'Origin')
        if self.headers.get('Origin') == ORIGIN:
            self.send_header('Access-Control-Allow-Origin', ORIGIN)
            self.send_header('Access-Control-Allow-Private-Network', 'true')
        self.end_headers()
        self.wfile.write(data)

    def allowed(self):
        host = (self.headers.get('Host') or '').rsplit(':', 1)[0]
        return host in ('127.0.0.1', 'localhost') and self.headers.get('Origin') == ORIGIN

    def do_OPTIONS(self):
        self.reply(200 if self.allowed() else 403)

    def do_GET(self):
        if not self.allowed():
            return self.reply(403, error='only GriffTunes can use this')
        u = urlsplit(self.path)
        if u.path == '/ping':
            return self.reply(200, helper=VERSION)
        if u.path != '/wiim':
            return self.reply(404, error='not found')
        q = parse_qs(u.query)
        ip, command = home_ip(q.get('ip', [''])[0]), q.get('command', [''])[0]
        if not ip:
            return self.reply(400, error='not a home network address')
        if not OK.fullmatch(command):
            return self.reply(400, error='command not allowed')
        try:
            status = ask_wiim(ip, command)
        except (OSError, http.client.HTTPException) as e:
            return self.reply(502, error=f"the WiiM didn't answer ({type(e).__name__})")
        if status != 200:
            return self.reply(502, error=f'the WiiM answered {status}')
        self.reply(200, ok=True)

    def log_message(self, *a):
        pass


if __name__ == '__main__':
    ThreadingHTTPServer(('127.0.0.1', PORT), Handler).serve_forever()
