from typing import TYPE_CHECKING
from datetime import datetime, timezone
import uuid
from sqlalchemy import DateTime,String, text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from app.module.rbac.models.permissions_roles import RolePermission
if TYPE_CHECKING:
    from app.module.users.models.users import User
    from app.module.rbac.models.permissions import Permission


class Role(Base):
    __tablename__ = "roles"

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

    users: Mapped[list["User"]] = relationship(
        "User",
        back_populates="role",
        cascade="save-update, merge"
    )

    permissions: Mapped[list["Permission"]] = relationship(
        "Permission",
        secondary=RolePermission.__table__,
        back_populates= "roles",
         cascade="save-update, merge"

)