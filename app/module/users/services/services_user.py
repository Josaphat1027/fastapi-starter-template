from sqlalchemy.ext.asyncio import AsyncSession
from app.module.users.schema.users import UserCreate
from app.module.users.models.users import User
from app.core.security import hash_password
from app.module.users.repositories import repositories_user
from app.module.rbac import repository_rbac
from sqlalchemy.exc import IntegrityError
from app.module.users.exceptions import UserAlreadyExistsException
from app.module.authentication.schema.authentication import DefaultRole
from app.module.rbac.models.roles import Role


async def create_user(data_user: UserCreate, db: AsyncSession) -> User:
    dict_data_user = data_user.model_dump(exclude={"password"})
    dict_data_user["password_hash"] = hash_password(data_user.password)
    role = await repository_rbac.get_role(DefaultRole.ROLE, db)
    if not role:
      raise RuntimeError(f"le role obligatoire {role} est introuvable")
    
    user = User(
        **dict_data_user
    )
    user.role = role
    try:
     user_response = await repositories_user.create_user(user, db)
     return user_response
    except IntegrityError as exc:
     raise UserAlreadyExistsException() from exc
    
 
    

