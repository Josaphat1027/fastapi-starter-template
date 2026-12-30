from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.module.rbac.repository_rbac import get_user_permission
from app.module.authentication.exceptions  import ForbiddenException
from app.database.dependance import get_db
from app.module.authentication.dependance.authentication import get_current_user
from app.module.users.models.users import User



async def require_permission(*permissions: str, require_all: bool = True):

    async def permission_checker(
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
    ):
      
        user_permissions = await get_user_permission(permissions,db,current_user.id)
        
        
        granted_permissions = {permission for permission in user_permissions}

        if require_all:
            authorized = set(permissions).issubset(granted_permissions)
        else:
            authorized = bool(granted_permissions)

        if not authorized:
            raise ForbiddenException()
        return current_user

    return permission_checker