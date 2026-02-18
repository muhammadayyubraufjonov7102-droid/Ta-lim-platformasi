from passlib.hash import pbkdf2_sha256
from jose import jwt, JWTError
from datetime import timedelta, datetime, timezone
from app.core.config import settings
from app.schemas.auth_schemas import LoggedUser
from fastapi import HTTPException

def hash_password(plain_password):
    return pbkdf2_sha256.hash(plain_password)

def verify_password(plain_password, hashed_password):
    return pbkdf2_sha256.verify(plain_password, hashed_password)


def create_access_token(user_id, telegram_id):
    expire_at = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode = {
        "user_id": user_id,
        "telegram_id": telegram_id,
        "exp": expire_at 
    }
    return jwt.encode(to_encode, settings.SECRET_KEY, settings.ALGORITHM)


def validate_token(token):
    try: 
        payload = jwt.decode(token, settings.SECRET_KEY, settings.ALGORITHM)
        return LoggedUser(user_id=payload.get("user_id"), telegram_id=payload.get("telegram_id"))
    except JWTError:
        raise HTTPException(detail="Token is not valid", status_code=401)
    
    
    
    # bu file evos proyekti bilan bir xil 