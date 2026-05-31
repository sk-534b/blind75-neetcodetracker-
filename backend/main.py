from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import get_connection, create_tables
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_headers=["*"]
)


class ProblemUpdate(BaseModel):
    solved: int
    notes: str = ""


@app.on_event("startup")
def startup():
    create_tables()


@app.get("/problems")
def get_problems():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM problems ORDER BY id")
    rows = cur.fetchall()
    cols = [desc[0] for desc in cur.description]

    cur.close()
    conn.close()

    return [dict(zip(cols, row)) for row in rows]


@app.get("/progress")
def get_progress():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM problems")
    total = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM problems WHERE solved = 1")
    solved = cur.fetchone()[0]

    cur.close()
    conn.close()

    return {
        "total": total,
        "solved": solved,
        "remaining": total - solved
    }


@app.put("/problems/{problem_id}")
def update_problem(problem_id: int, update: ProblemUpdate):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "UPDATE problems SET solved = %s, notes = %s WHERE id = %s",
        (update.solved, update.notes, problem_id)
    )

    conn.commit()
    cur.close()
    conn.close()

    return {"message": "Updated"}
