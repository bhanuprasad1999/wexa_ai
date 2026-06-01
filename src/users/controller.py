from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from src.core.db import get_db
from src.core.security import hash_password, verify_password
from src.users.models import Organization, User
from src.users.schemas import UserLogin, UserOrgCreate


user_router = APIRouter(prefix="/users", tags=["users"])


@user_router.post('/user')
async def create_user(user_data: UserOrgCreate, db: Session=Depends(get_db)):
    organization = db.query(Organization).filter(Organization.name == user_data.organization).first()
    if organization:
        return JSONResponse(content={"message": "Organization already exists"}, status_code=400)
    user = db.query(User).filter(User.email == user_data.email).first()
    if user:
        return JSONResponse(content={"message": "User already exists"}, status_code=400)
    try:
        new_org = Organization(name=user_data.organization)
        db.add(new_org)
        
        secure_hash = hash_password(user_data.password)
        new_user = User(name=user_data.name, email=user_data.email, password=secure_hash, organization=new_org.name)
        
        
        db.add(new_user)
        db.commit()
        db.refresh(new_org)
        db.refresh(new_user)
        
        return JSONResponse(content={"message": f"User created successfully: {new_user.id} - {new_user.name} with email {new_user.email} in organization {new_user.organization}"}, status_code=201)
    except Exception as e:
        db.rollback()
        return JSONResponse(content={"message": f"Error creating user: {str(e)}"}, status_code=500)



@user_router.post('/login')
async def login_user(payload: UserLogin, db: Session=Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    is_valid = user and verify_password(payload.password, user.password)
    if not is_valid:
        return JSONResponse(content={"message": "Invalid email or password"}, status_code=401)
    return JSONResponse(content={"message": "User logged in successfully"}, status_code=200)