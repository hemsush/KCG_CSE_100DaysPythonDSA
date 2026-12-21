"""Classroom placement practice portal. Run: uvicorn app:create_app --factory."""
from contextlib import closing
from pathlib import Path
from time import perf_counter
from typing import Literal
import heapq
import logging
import os
import sqlite3
from fastapi import FastAPI, HTTPException, Query, Response
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field

logger = logging.getLogger("placement_portal")
Status = Literal["attempted", "solved", "revised"]

class Submission(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    student: str = Field(min_length=1, max_length=40)
    day: int = Field(ge=1, le=100)
    topic: str = Field(min_length=1, max_length=60)
    problem: str = Field(min_length=1, max_length=120)
    status: Status = "attempted"
    minutes: int = Field(ge=0, le=1440)
    notes: str = Field(default="", max_length=4000)

class StatusUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    status: Status


def create_app(db_path=None):
    database = Path(db_path or os.environ.get("PORTAL_DB", "data/portal.db"))
    database.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(database)) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student TEXT NOT NULL,
            day INTEGER NOT NULL CHECK(day BETWEEN 1 AND 100),
            topic TEXT NOT NULL,
            problem TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('attempted','solved','revised')),
            minutes INTEGER NOT NULL CHECK(minutes BETWEEN 0 AND 1440),
            notes TEXT NOT NULL DEFAULT '',
            UNIQUE(student, day, problem))""")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_student ON submissions(student)")
        conn.commit()
    app = FastAPI(title="Placement Readiness Portal", version="1.0.0")

    def read_rows(student=None):
        with closing(sqlite3.connect(database)) as conn:
            conn.row_factory = sqlite3.Row
            if student is None:
                rows = conn.execute("SELECT * FROM submissions ORDER BY day,id").fetchall()
            else:
                rows = conn.execute("SELECT * FROM submissions WHERE student=? ORDER BY day,id", (student,)).fetchall()
            return [dict(row) for row in rows]

    @app.middleware("http")
    async def request_log(request, call_next):
        start = perf_counter()
        response = await call_next(request)
        logger.info("method=%s path=%s status=%s duration_ms=%.2f",
                    request.method, request.url.path, response.status_code,
                    (perf_counter() - start) * 1000)
        return response

    @app.get("/", include_in_schema=False)
    def index():
        return FileResponse(Path(__file__).parent / "static" / "index.html")

    @app.get("/health")
    def health():
        with closing(sqlite3.connect(database)) as conn:
            conn.execute("SELECT COUNT(*) FROM submissions").fetchone()
        return {"status": "ok"}

    @app.get("/api/submissions")
    def list_submissions(student: str | None = None):
        return read_rows(student)

    @app.get("/api/submissions/{identifier}")
    def get_submission(identifier: int):
        with closing(sqlite3.connect(database)) as conn:
            conn.row_factory = sqlite3.Row
            row = conn.execute("SELECT * FROM submissions WHERE id=?", (identifier,)).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Submission not found")
        return dict(row)

    @app.post("/api/submissions", status_code=201)
    def create_submission(payload: Submission):
        try:
            with closing(sqlite3.connect(database)) as conn:
                cursor = conn.execute("""INSERT INTO submissions
                    (student,day,topic,problem,status,minutes,notes)
                    VALUES (?,?,?,?,?,?,?)""", tuple(payload.model_dump().values()))
                conn.commit()
                identifier = cursor.lastrowid
        except sqlite3.IntegrityError as error:
            raise HTTPException(status_code=409, detail="This student/day/problem entry already exists") from error
        return get_submission(identifier)

    @app.patch("/api/submissions/{identifier}")
    def update_submission(identifier: int, payload: StatusUpdate):
        with closing(sqlite3.connect(database)) as conn:
            cursor = conn.execute("UPDATE submissions SET status=? WHERE id=?", (payload.status, identifier))
            conn.commit()
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Submission not found")
        return get_submission(identifier)

    @app.delete("/api/submissions/{identifier}", status_code=204)
    def delete_submission(identifier: int):
        with closing(sqlite3.connect(database)) as conn:
            cursor = conn.execute("DELETE FROM submissions WHERE id=?", (identifier,))
            conn.commit()
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Submission not found")
        return Response(status_code=204)

    @app.get("/api/summary")
    def summary(student: str | None = None):
        rows = read_rows(student)
        by_topic = {}
        statuses = {"attempted": 0, "solved": 0, "revised": 0}
        days = set()
        for row in rows:
            statuses[row["status"]] += 1
            by_topic[row["topic"]] = by_topic.get(row["topic"], 0) + 1
            days.add(row["day"])
        return {"total": len(rows), **statuses, "distinct_days": len(days),
                "minutes": sum(row["minutes"] for row in rows), "by_topic": by_topic}

    @app.get("/api/revisions")
    def revisions(student: str | None = None, limit: int = Query(default=5, ge=1, le=100)):
        rows = read_rows(student)
        rank = {"attempted": 0, "revised": 1, "solved": 2}
        return heapq.nsmallest(limit, rows, key=lambda row: (rank[row["status"]], row["day"], row["id"]))

    return app
