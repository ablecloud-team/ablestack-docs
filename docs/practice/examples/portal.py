"""Disposable lab. Run on a private application VM with an inbound allowlist."""
import getpass
from http.server import BaseHTTPRequestHandler, HTTPServer
from html import escape
from urllib.parse import parse_qs

import psycopg2


class Portal(BaseHTTPRequestHandler):
    def reply(self, body, code=200):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path != "/":
            return self.send_error(404)
        with db, db.cursor() as query:
            query.execute("SELECT id, msg FROM lab_check ORDER BY id DESC LIMIT 10")
            items = "".join(f"<li>{key} · {escape(text)}</li>" for key, text in query)
        self.reply(
            '<!doctype html><html lang="ko"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>Europa 업무 접수 실습</title>'
            '<style>body{background:#edf3fa;color:#1a3654;font:20px/1.7 sans-serif;'
            'max-width:740px;margin:8vh auto;padding:30px}main{background:white;'
            'border-radius:16px;padding:36px}input,button{padding:10px;font:inherit}'
            'button{background:#1553a1;color:white;border:none;border-radius:6px}'
            'form{display:flex;flex-wrap:wrap;gap:10px}input{min-width:0;flex:1 1 12em}'
            'ol{padding:0;list-style:none}li{overflow-wrap:anywhere;border-top:1px solid #dce6f0;'
            'padding:10px 0}li::before{content:"접수 ";color:#1553a1}</style>'
            '<main><small>ABLESTACK　/　EUROPA</small><h1>시험 업무 접수</h1>'
            '<form method="post"><input name="msg" aria-label="업무명" maxlength="80" required>'
            ' <button>등록</button></form><h2>최근 접수 내역</h2>'
            f'<ol>{items}</ol></main></html>'
        )

    def do_POST(self):
        if self.path != "/" or self.headers.get_content_type() != "application/x-www-form-urlencoded":
            return self.send_error(400)
        size = int(self.headers.get("Content-Length", "0"))
        if not 0 < size <= 2048:
            return self.send_error(413)
        msg = parse_qs(self.rfile.read(size).decode()).get("msg", [""])[0].strip()
        if not 0 < len(msg) <= 80:
            return self.send_error(400)
        with db, db.cursor() as query:
            query.execute("INSERT INTO lab_check(msg) VALUES (%s)", (msg,))
        self.send_response(303)
        self.send_header("Location", "/")
        self.end_headers()


if __name__ == "__main__":
    db = psycopg2.connect(
        host=input("DB host: ").strip(), port=5432, user="labuser", dbname="lab",
        password=getpass.getpass("DB password: "), connect_timeout=8,
    )
    try:
        HTTPServer(("0.0.0.0", 8081), Portal).serve_forever()
    finally:
        db.close()
