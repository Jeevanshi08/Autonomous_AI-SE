from __future__ import annotations
 
from uuid import UUID, uuid4
 
from sqlalchemy import ForeignKey, Index, String, Uuid
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
 
from app.db.base import Base, TimestampMixin
 
 
class AgentCheckpoint(TimestampMixin, Base):
    __tablename__ = "agent_checkpoints"
 
    __table_args__ = (
        Index(
            "ix_checkpoints_session_created",
            "session_id",
            "created_at",
        ),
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
 
    checkpoint_data: Mapped[dict] = mapped_column(
        JSONB,
        nullable=False,
    )
 
    status: Mapped[str] = mapped_column(
        String(30),
        default="saved",
        nullable=False,
    )
 
    session: Mapped[AgentSession] = relationship(
        back_populates="checkpoints",
    )
 

 
