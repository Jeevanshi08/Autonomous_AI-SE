from __future__ import annotations
 
from uuid import UUID, uuid4
 
from sqlalchemy import ForeignKey, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship
 
from app.db.base import Base, TimestampMixin
 
 
class AgentSession(TimestampMixin, Base):
    __tablename__ = "sessions"
 
    id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4,
    )
 
    user_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
 
    title: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )
 
    status: Mapped[str] = mapped_column(
        String(30),
        default="active",
        nullable=False,
    )
 
    user: Mapped[User] = relationship(back_populates="sessions")
 
    messages: Mapped[list[ConversationMessage]] = relationship(
        back_populates="session",
        cascade="all, delete-orphan",
    )
 
    checkpoints: Mapped[list[AgentCheckpoint]] = relationship(
        back_populates="session",
        cascade="all, delete-orphan",
    )
 
