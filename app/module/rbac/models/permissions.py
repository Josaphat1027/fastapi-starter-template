
from typing import TYPE_CHECKING
from datetime import datetime, timezone
import uuid
from sqlalchemy import DateTime,String, text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from app.module.rbac.models.permissions_roles import RolePermission
if TYPE_CHECKING:
    from app.module.rbac.models.roles import Role



class Permission(Base):
    __tablename__ = "permissions"

    id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        server_default=text("gen_random_uuid()") 
    )
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default= func.now(),
        default= lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    roles: Mapped[list["Role"]] = relationship(
        "Role",
        secondary=RolePermission.__table__,
        back_populates="permissions",
         cascade="save-update, merge"
        
    )