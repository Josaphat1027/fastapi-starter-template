from typing import TYPE_CHECKING
from datetime import datetime
import uuid
from sqlalchemy import Boolean, DateTime, String, func,text, ForeignKey
import uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
if TYPE_CHECKING:
    from app.module.authentication.models.users_sessions import UserSession
    from app.module.rbac.models.roles import Role
class User(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        server_default=text("gen_random_uuid()") 
    )
    role_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey("roles.id", ondelete="RESTRICT"), 
        nullable=False
    )
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False,
    )
    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default="true",
        nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at: Mapped[datetime|None] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=True,
    )


    sessions: Mapped[list["UserSession"]] = relationship(
    "UserSession",
    back_populates="user",
    cascade="all, delete-orphan",
)

    role : Mapped["Role"] = relationship(
        "Role",
        back_populates="users"
    )