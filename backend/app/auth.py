import jwt
from datetime import datetime, timedelta
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from .models import User, APIKey
from .schemas import UserCreate, UserLogin
import bcrypt
import hashlib
import secrets

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

SECRET_KEY = "your-secret-key-change-this-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def create_user(user_data: UserCreate, db: Session):
    existing = db.query(User).filter(User.email == user_data.email).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    password_hash = get_password_hash(user_data.password)
    db_user = User(
        email=user_data.email,
        password_hash=password_hash,
        full_name=user_data.full_name
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def authenticate_user(user_data: UserLogin, db: Session):
    user = db.query(User).filter(User.email == user_data.email).first()
    if not user:
        return False
    if not verify_password(user_data.password, user.password_hash):
        return False
    return user


def hash_api_key(api_key: str) -> str:
    return hashlib.sha256(api_key.encode()).hexdigest()


def create_api_key(db: Session, user_id: int, name: str):
    plain_key = f"cogniops_{secrets.token_urlsafe(32)}"
    key_hash = hash_api_key(plain_key)
    key_prefix = plain_key[:8]

    db_key = APIKey(
        user_id=user_id,
        key_hash=key_hash,
        key_prefix=key_prefix,
        name=name
    )
    db.add(db_key)
    db.commit()
    db.refresh(db_key)
    return db_key, plain_key


def validate_api_key(db: Session, api_key: str) -> APIKey:
    key_hash = hash_api_key(api_key)
    return db.query(APIKey).filter(APIKey.key_hash == key_hash, APIKey.is_active == True).first()


def revoke_api_key(db: Session, key_id: int, user_id: int) -> bool:
    key = db.query(APIKey).filter(APIKey.id == key_id, APIKey.user_id == user_id).first()
    if not key:
        return False
    key.is_active = False
    db.commit()
    return True