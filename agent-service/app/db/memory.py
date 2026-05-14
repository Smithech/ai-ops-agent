from sqlalchemy.orm import Session

from app.db.models import ConversationMemory
from app.db.session import SessionLocal


class MemoryService:

    def save_message(
        self,
        session_id: str,
        role: str,
        message: str,
    ) -> None:
        db: Session = SessionLocal()

        memory = ConversationMemory(
            session_id=session_id,
            role=role,
            message=message,
        )

        db.add(memory)
        db.commit()
        db.close()

    def get_recent_messages(
        self,
        session_id: str,
        limit: int = 6,
    ) -> list[dict]:

        db: Session = SessionLocal()

        messages = (
            db.query(ConversationMemory)
            .filter(
                ConversationMemory.session_id == session_id
            )
            .order_by(ConversationMemory.created_at.desc())
            .limit(limit)
            .all()
        )

        db.close()

        messages.reverse()

        return [
            {
                "role": msg.role,
                "content": msg.message,
            }
            for msg in messages
        ]


memory_service = MemoryService()