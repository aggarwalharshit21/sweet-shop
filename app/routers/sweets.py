from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional

from ..database import SessionLocal
from ..models import Sweet
from ..schemas import SweetCreate, SweetUpdate
from ..dependencies import get_current_user, admin_only

router = APIRouter(prefix="/api/sweets", tags=["Sweets"])


# -------------------- DB DEPENDENCY --------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -------------------- CREATE SWEET --------------------
@router.post("")
def add_sweet(
    sweet: SweetCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    new_sweet = Sweet(**sweet.dict())
    db.add(new_sweet)
    db.commit()
    db.refresh(new_sweet)
    return new_sweet


# -------------------- LIST SWEETS --------------------
@router.get("")
def list_sweets(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return db.query(Sweet).all()


# -------------------- SEARCH SWEETS --------------------
@router.get("/search")
def search_sweets(
    name: Optional[str] = None,
    category: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    query = db.query(Sweet)

    if name:
        query = query.filter(Sweet.name.ilike(f"%{name}%"))

    if category:
        query = query.filter(Sweet.category.ilike(f"%{category}%"))

    if min_price is not None:
        query = query.filter(Sweet.price >= min_price)

    if max_price is not None:
        query = query.filter(Sweet.price <= max_price)

    return query.all()


# -------------------- UPDATE SWEET --------------------
@router.put("/{sweet_id}")
def update_sweet(
    sweet_id: int,
    data: SweetUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    sweet = db.query(Sweet).filter(Sweet.id == sweet_id).first()

    if not sweet:
        raise HTTPException(status_code=404, detail="Sweet not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(sweet, key, value)

    db.commit()
    db.refresh(sweet)
    return sweet


# -------------------- DELETE SWEET (ADMIN ONLY) --------------------
@router.delete("/{sweet_id}")
def delete_sweet(
    sweet_id: int,
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    sweet = db.query(Sweet).filter(Sweet.id == sweet_id).first()

    if not sweet:
        raise HTTPException(status_code=404, detail="Sweet not found")

    db.delete(sweet)
    db.commit()
    return {"message": "Sweet deleted successfully"}


# -------------------- PURCHASE SWEET --------------------
@router.post("/{sweet_id}/purchase")
def purchase_sweet(
    sweet_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    sweet = db.query(Sweet).filter(Sweet.id == sweet_id).first()

    if not sweet or sweet.quantity <= 0:
        raise HTTPException(status_code=400, detail="Out of stock")

    sweet.quantity -= 1
    db.commit()
    return {"message": "Purchase successful"}


# -------------------- RESTOCK SWEET (ADMIN ONLY) --------------------
@router.post("/{sweet_id}/restock")
def restock_sweet(
    sweet_id: int,
    amount: int,
    db: Session = Depends(get_db),
    admin=Depends(admin_only)
):
    if amount <= 0:
        raise HTTPException(status_code=400, detail="Invalid restock amount")

    sweet = db.query(Sweet).filter(Sweet.id == sweet_id).first()

    if not sweet:
        raise HTTPException(status_code=404, detail="Sweet not found")

    sweet.quantity += amount
    db.commit()
    return {"message": "Restocked successfully"}
