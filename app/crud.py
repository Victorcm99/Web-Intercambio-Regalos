from sqlalchemy.orm import Session
from . import models, utils
import random

def get_user_by_name(db: Session, name: str):
    return db.query(models.User).filter(models.User.name == name).first()

def create_user(db: Session, name: str, password: str):
    hashed = utils.hash_password(password)
    user = models.User(name=name, password_hash=hashed)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def verify_user_password(user: models.User, password: str) -> bool:
    return utils.verify_password(password, user.password_hash)

def get_all_users(db: Session):
    return db.query(models.User).all()

def get_assignment_for_user(db: Session, giver_id: int):
    assign = db.query(models.Assignment).filter(models.Assignment.giver_id == giver_id).first()
    if assign:
        return db.query(models.User).filter(models.User.id == assign.recipient_id).first()
    return None

def create_assignment(db: Session, users: list):
    ids = [u.id for u in users]
    shuffled = ids.copy()
    random.shuffle(shuffled)

    # Evitar que alguien se toque a sí mismo
    for i in range(len(ids)):
        if ids[i] == shuffled[i]:
            # intercambio simple para evitar coincidencia
            shuffled[i], shuffled[(i + 1) % len(ids)] = shuffled[(i + 1) % len(ids)], shuffled[i]

    for giver_id, recipient_id in zip(ids, shuffled):
        assignment = models.Assignment(giver_id=giver_id, recipient_id=recipient_id)
        db.add(assignment)
    db.commit()

def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def delete_user(db: Session, user):
    db.delete(user)
    db.commit()




