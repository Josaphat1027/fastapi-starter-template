from sqlalchemy.ext.asyncio import AsyncSession
from app.module.users.schema.users import UserCreate
from app.module.users.models.users import User
from app.core.security import hash_password
from app.module.users.repositories import repositories_user
from sqlalchemy.exc import IntegrityError
from app.module.users.exceptions import UserAlreadyExistsException
async def create_user(data_user: UserCreate, db: AsyncSession) -> User:
    dict_data_user = data_user.model_dump(exclude={"password"})
    dict_data_user["password_hash"] = hash_password(data_user.password)
    dict_data_user["role"] = 1
    user = User(
        **dict_data_user
    )
    try:
     user_response = await repositories_user.create_user(user, db)
     return user_response
    except IntegrityError as exc:
     raise UserAlreadyExistsException() from exc
    
 
    

