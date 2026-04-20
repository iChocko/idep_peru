"""Estado persistente para reanudación (SQLite).

Mantiene una tabla de *jobs* por ``(folder, service, layer_id, format)`` con
su estado (``pending``, ``running``, ``done``, ``failed``) y metadatos
mínimos para poder reanudar.

La lógica de reanudación es simple: si al iniciar un ``pull`` ya existe un
*job* marcado ``done`` para un destino, se salta (salvo ``--force``).
"""

from __future__ import annotations

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path

_SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    folder      TEXT NOT NULL,
    service     TEXT NOT NULL,
    layer_id    INTEGER NOT NULL,
    formats     TEXT NOT NULL,
    status      TEXT NOT NULL,
    feature_count INTEGER,
    root_dir    TEXT,
    pagination  TEXT,
    error       TEXT,
    started_at  TEXT,
    finished_at TEXT,
    UNIQUE (folder, service, layer_id, formats)
);
CREATE INDEX IF NOT EXISTS idx_jobs_status ON jobs(status);
"""


class StateStore:
    """Wrapper alrededor de ``sqlite3.Connection``."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(self.path)
        self._conn.row_factory = sqlite3.Row
        self._conn.executescript(_SCHEMA)

    def close(self) -> None:
        self._conn.close()

    def __enter__(self) -> StateStore:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    # --------------------------------------------------------------
    @contextmanager
    def _cursor(self) -> Iterator[sqlite3.Cursor]:
        cur = self._conn.cursor()
        try:
            yield cur
            self._conn.commit()
        except Exception:
            self._conn.rollback()
            raise
        finally:
            cur.close()

    # --------------------------------------------------------------
    def upsert_running(
        self,
        folder: str,
        service: str,
        layer_id: int,
        formats: list[str],
    ) -> int:
        """Marca el job como ``running`` y devuelve su ``id``."""
        now = datetime.now(UTC).isoformat()
        fmt = ",".join(sorted(formats))
        with self._cursor() as cur:
            cur.execute(
                """
                INSERT INTO jobs(folder, service, layer_id, formats, status, started_at)
                VALUES (?, ?, ?, ?, 'running', ?)
                ON CONFLICT(folder, service, layer_id, formats) DO UPDATE SET
                    status='running',
                    started_at=excluded.started_at,
                    error=NULL
                """,
                (folder, service, layer_id, fmt, now),
            )
            cur.execute(
                "SELECT id FROM jobs WHERE folder=? AND service=? AND layer_id=? AND formats=?",
                (folder, service, layer_id, fmt),
            )
            row = cur.fetchone()
            return int(row["id"]) if row else -1

    def mark_done(
        self,
        job_id: int,
        *,
        feature_count: int,
        root_dir: Path,
        pagination: str,
    ) -> None:
        now = datetime.now(UTC).isoformat()
        with self._cursor() as cur:
            cur.execute(
                """
                UPDATE jobs SET status='done', feature_count=?, root_dir=?,
                                pagination=?, finished_at=?, error=NULL
                WHERE id=?
                """,
                (feature_count, str(root_dir), pagination, now, job_id),
            )

    def mark_failed(self, job_id: int, *, error: str) -> None:
        now = datetime.now(UTC).isoformat()
        with self._cursor() as cur:
            cur.execute(
                "UPDATE jobs SET status='failed', finished_at=?, error=? WHERE id=?",
                (now, error, job_id),
            )

    def is_done(self, folder: str, service: str, layer_id: int, formats: list[str]) -> bool:
        fmt = ",".join(sorted(formats))
        with self._cursor() as cur:
            cur.execute(
                """
                SELECT status FROM jobs
                WHERE folder=? AND service=? AND layer_id=? AND formats=?
                """,
                (folder, service, layer_id, fmt),
            )
            row = cur.fetchone()
            return bool(row and row["status"] == "done")

    def pending_jobs(self) -> list[sqlite3.Row]:
        with self._cursor() as cur:
            cur.execute("SELECT * FROM jobs WHERE status IN ('pending', 'running', 'failed')")
            return list(cur.fetchall())

    def all_jobs(self) -> list[sqlite3.Row]:
        with self._cursor() as cur:
            cur.execute("SELECT * FROM jobs ORDER BY id")
            return list(cur.fetchall())
