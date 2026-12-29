from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.module.rbac.models.permissions import Permission
from app.module.users.models.users import User
from app.module.rbac.models.roles import Role
from uuid import UUID


async def get_user_permission(permission: tuple, db: AsyncSession , user_id: UUID):
    stmt = (

    select(Permission.name)

    .select_from(User)

    .join(User.role)

    .join(Role.permissions)

    .where(User.id == user_id)

    .where(Permission.name.in_(permission))

)
    result = await db.scalars(stmt).all()
    return result



async def get_role(role: str, db: AsyncSession) -> Role|None:
    stmt = (
        select(Role)
        .where(Role.name == role)
    )

    result = await db.execute(stmt)
    return result.scalar_one_or_none()