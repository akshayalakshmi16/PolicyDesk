"""User data export, text erasure preserving token counts, and scheduled retention purge."""

from app import repo
from app.db import Database
from app.domain import User

ERASED = "[erased]"


def export_user_data(db: Database, user: User) -> dict[str, object]:
    """Export the signed-in user's profile, questions, feedback, and tickets."""
    with db.session() as conn:

        def rows(sql: str) -> list[dict]:
            return [dict(r) for r in conn.execute(sql, (user.id,))]

        return {
            "profile": {
                "email": user.email,
                "role": user.role,
                "departments": sorted(user.departments),
            },
            "questions": rows(
                "SELECT question_masked, status, created_at FROM interactions WHERE user_id = ?"
            ),
            "feedback": rows("SELECT interaction_id, rating FROM feedback WHERE user_id = ?"),
            "tickets": rows("SELECT id, title, body, status FROM tickets WHERE user_id = ?"),
        }


def erase_user_data(db: Database, user: User, now: float) -> dict[str, int]:
    """Erase personal text and feedback while preserving token counts and audit trail."""
    with db.session(write=True) as conn:
        feedback = conn.execute("DELETE FROM feedback WHERE user_id = ?", (user.id,)).rowcount
        questions = conn.execute(
            "UPDATE interactions SET question_masked = ?, user_id = ? WHERE user_id = ?",
            (ERASED, ERASED, user.id),
        ).rowcount
        tickets = conn.execute(
            "UPDATE tickets SET title = ?, body = ? WHERE user_id = ?",
            (ERASED, ERASED, user.id),
        ).rowcount
        conn.execute("DELETE FROM pending_actions WHERE user_id = ?", (user.id,))
        repo.add_audit(conn, user.tenant_id, user.id, "data_erased", "", now)
    return {"questions": questions, "feedback": feedback, "tickets": tickets}


def purge_old_text(db: Database, keep_days: int, now: float) -> int:
    """Replace masked question text older than `keep_days` with `[erased]`."""
    cutoff = now - keep_days * 86_400
    with db.session(write=True) as conn:
        return conn.execute(
            "UPDATE interactions SET question_masked = ? "
            "WHERE created_at < ? AND question_masked != ?",
            (ERASED, cutoff, ERASED),
        ).rowcount
