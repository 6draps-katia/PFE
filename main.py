import html
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import psycopg


def addition(a, b):
    return a + b


def get_users():
    database_url = os.environ.get("DATABASE_URL")
    if database_url:
        connection = psycopg.connect(database_url)
    else:
        connection = psycopg.connect(
            host=os.environ.get("PGHOST", "pfe-postgres"),
            port=int(os.environ.get("PGPORT", "5432")),
            user=os.environ.get("PGUSER", "pfe"),
            password=os.environ.get("PGPASSWORD", "Pfe@@2026"),
            dbname=os.environ.get("PGDATABASE", "pfe"),
        )
    with connection:
        return connection.execute(
            "SELECT id, name FROM users ORDER BY id"
        ).fetchall()


def render_users(users):
    rows = "\n".join(
        f"<tr><td>{user_id}</td><td>{html.escape(name)}</td></tr>"
        for user_id, name in users
    )
    if not rows:
        rows = '<tr><td colspan="2">Aucun utilisateur</td></tr>'
    return f"""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>Utilisateurs</title>
</head>
<body>
  <h1>Utilisateurs</h1>
  <table border="1" cellpadding="6">
    <thead><tr><th>ID</th><th>Nom</th></tr></thead>
    <tbody>
      {rows}
    </tbody>
  </table>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self._send(200, "text/plain; charset=utf-8", b"ok")
            return

        try:
            users = get_users()
        except psycopg.Error as error:
            message = f"Erreur base de donnees : {error}"
            self._send(503, "text/plain; charset=utf-8", message.encode())
            return

        page = render_users(users).encode()
        self._send(200, "text/html; charset=utf-8", page)

    def _send(self, status, content_type, body):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    print(f"Serveur demarre sur le port {port}", flush=True)
    server.serve_forever()
