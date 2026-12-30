from fastapi import APIRouter,Depends, Response, Cookie, Request
from app.module.users.schema.users import UserCreate, UserResponse
from app.database.dependance import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from app.module.users.services import services_user
from app.module.authentication.schema.authentication import UserLogin, TokenResponse
from app.module.authentication.services import authentications_service
from datetime import timedelta
from app.core.config import settings
from app.module.authentication.dependance.authentication import get_current_user
from app.module.users.models.users import User
from app.core import token


router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/registration",response_model=UserResponse, status_code= 201)
async def create_user(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    user_response = await services_user.create_user(user_data,db)
    return user_response


@router.post("/login", response_model=TokenResponse,status_code=200)
async def login(data: UserLogin, response: Response, db: AsyncSession =Depends(get_db)):
    token_response = await authentications_service.login(data,db)
    response.set_cookie(
        key= "refresh_token",
        value= token_response["refresh_token"],
        httponly= True,
        secure= False,
        samesite= "lax",
        max_age= int(timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS).total_seconds()),
        path="/auth"
    )

    return TokenResponse(access_token= token_response["access_token"])

@router.post("/logout",status_code=204)
async def logout(response: Response,request: Request,  current_user: User = Depends(get_current_user), db: AsyncSession= Depends(get_db)):
    refresh_token = request.cookies.get("refresh_token")
    await authentications_service.logout(current_user,refresh_token, db)
    response.delete_cookie(
        key= "refresh_token",
        httponly= True,
        secure= False,
        samesite= "lax",
        path="/auth"

    )


@router.post("/refresh", response_model=TokenResponse, status_code=201)
async def renew_token(request : Request, db: AsyncSession = Depends(get_db)):
    refresh_token = request.cookies.get("refresh_token")
    token = await authentications_service.renew_token(refresh_token,db)
    return TokenResponse(access_token=token)