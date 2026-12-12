from __future__ import annotations
 
from uuid import UUID, uuid4
 
from sqlalchemy import ForeignKey, String, Uuid
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
 
from app.db.base import Base, TimestampMixin
 
 
class AuditLog(TimestampMixin, Base):
    __tablename__ = "audit_logs"
 
    id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4,
    )
 
    user_id: Mapped[UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
 
    action: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
 
    details: Mapped[dict] = mapped_column(
        JSONB,
        nullable=False,
        default=dict,
    )
 
    user: Mapped[User | None] = relationship(
        back_populates="audit_logs",
    )
 
