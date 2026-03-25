from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session,joinedload
from src.dependencies import get_db
from src.models.users import User
from src.schemas.users import UserCreate,UserRead,UserUpdate
router = APIRouter(prefix="/users", tags=["users"])
@router.get("/",response_model=list[UserRead])
def read_users(db: Session = Depends(get_db)):
    return db.query(User).options(joinedload(User.book)).all()
@router.get("/{user_id}",response_model=UserRead)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).options(joinedload(User.book)).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
@router.post("/")
def create_user(user:UserCreate,db: Session = Depends(get_db)):
    db_user = User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"message": f"User {user_id} deleted"}
@router.patch("/{user_id}",response_model=UserRead)
def update_user(user_id: int,user_update:UserUpdate, db: Session = Depends(get_db)):
    user = db.query(User).options(joinedload(User.book)).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    update_data = user_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(user, key, value)
    db.commit()
    db.refresh(user)
    return user