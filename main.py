import html
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import psycopg


def load_env_file(path=".env"):
    env_path = Path(path)
    if not env_path.is_file():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


load_env_file()


def addition(a, b):
    return a + b


def connect_db():
    timeout = int(os.environ.get("PGCONNECT_TIMEOUT", "10"))
    database_url = os.environ.get("DATABASE_URL")
    if database_url:
        return psycopg.connect(database_url, connect_timeout=timeout)

    return psycopg.connect(
        host=os.environ.get("PGHOST", "pfe-postgres"),
        port=int(os.environ.get("PGPORT", "5432")),
        user=os.environ.get("PGUSER", "pfe"),
        password=os.environ.get("PGPASSWORD", "Pfe@@2026"),
        dbname=os.environ.get("PGDATABASE", "pfe"),
        sslmode=os.environ.get("PGSSLMODE", "prefer"),
        connect_timeout=timeout,
    )


def get_users():
    with connect_db() as connection:
        return connection.execute("SELECT id, name FROM users ORDER BY id").fetchall()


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
