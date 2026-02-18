
from app.schemas.auth_schemas import (SignUp, 
                                      UserResponse, 
                                      LoggedUser, 
                                      LoginResponse, 
                                      Login)
from app.schemas.auth_schemas import SignUp
from fastapi import APIRouter
from app.services import auth_services
from app.dependencies.db import DBDep


router = APIRouter(tags=['Auth'])


@router.post("/signup", response_model=UserResponse)
async def sign_up(data: SignUp, db: DBDep):
    result = await auth_services.handle_signup(data, db)
    return result 


@router.post("/login", response_model=LoginResponse)
async def login(data: Login, db: DBDep):
    result = await auth_services.handle_login(data, db)
    return result