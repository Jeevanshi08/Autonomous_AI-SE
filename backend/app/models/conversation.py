from __future__ import annotations
 
from uuid import UUID, uuid4
 
from sqlalchemy import CheckConstraint, ForeignKey, Index, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship
 
from app.db.base import Base, TimestampMixin
 
 
class ConversationMessage(TimestampMixin, Base):
    __tablename__ = "conversation_history"
 
    __table_args__ = (
        CheckConstraint(
            "role IN ('user', 'assistant', 'system', 'tool')",
            name="valid_message_role",
        ),
        Index("ix_conversation_session_created", "session_id", "created_at"),
    )
 
    id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4,
    )
 
    session_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("sessions.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
 
    role: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )
 
    content: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )
 
    session: Mapped[AgentSession] = relationship(
        back_populates="messages",
    )
 
