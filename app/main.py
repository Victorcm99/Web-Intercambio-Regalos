from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from . import models, database, crud, utils, schemas, config

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Intercambio API")

app.mount("/static", StaticFiles(directory="app/static", html=True), name="static")

@app.get("/")
def root():
    return {"message": "Intercambio API is running"}

@app.post("/register")
def register(user_data: schemas.UserLogin, db: Session = Depends(database.get_db)):
    user = crud.get_user_by_name(db, user_data.name)
    if user:
        raise HTTPException(status_code=400, detail="Usuario ya registrado")
    crud.create_user(db, user_data.name, user_data.password)
    return {"message": "Usuario registrado correctamente"}

@app.post("/admin/run_sorteo")
def run_sorteo(admin_password: str = Query(...), db: Session = Depends(database.get_db)):
    if admin_password != config.ADMIN_PASSWORD:
        raise HTTPException(status_code=403, detail="Contraseña de administrador incorrecta")

    users = crud.get_all_users(db)
    if len(users) < 2:
        raise HTTPException(status_code=400, detail="Se necesitan al menos dos usuarios para el sorteo")

    crud.create_assignment(db, users)
    return {"message": "Sorteo realizado correctamente"}

@app.post("/recipient")
def get_recipient(user_data: schemas.UserLogin, db: Session = Depends(database.get_db)):
    user = crud.get_user_by_name(db, user_data.name)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no registrado")

    if not crud.verify_user_password(user, user_data.password):
        raise HTTPException(status_code=401, detail="Contraseña incorrecta")

    recipient = crud.get_assignment_for_user(db, user.id)
    if not recipient:
        raise HTTPException(status_code=400, detail="Sorteo no realizado aún")

    return {"recipient": recipient.name}

@app.post("/admin/reset")
def reset_database(password: str = Query(...), db: Session = Depends(database.get_db)):
    """
    Reinicia toda la base de datos si la contraseña de administrador es corecta.
    """
    if password != config.ADMIN_PASSWORD:
        raise HTTPException(status_code=403, detail="Contraseña del administrador incorrecta")

    db.query(models.Assignment).delete()
    db.query(models.User).delete()
    db.commit()

    return {"message": "✅ Sorteo y usuarios reiniciados correctamente"}

@app.get("/admin/participants")
def get_participants(password: str = Query(...), db: Session = Depends(database.get_db)):
    if password != config.ADMIN_PASSWORD:
        raise HTTPException(status_code=403, detail="Contraseña del administrador incorrecta")

    users = crud.get_all_users(db)
    participants = [
        {"id": u.id, "name": u.name}
        for u in users
    ]
    return {"participants": participants}

@app.delete("/admin/participants/{user_id}")
def delete_participant(
    user_id: int,
    password: str = Query(...),
    db: Session = Depends(database.get_db)
):
    if password != config.ADMIN_PASSWORD:
        raise HTTPException(status_code=403, detail="Contraseña del administrador incorrecta")

    user = crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    crud.delete_user(db, user)
    return {"message": "Usuario eliminado correctamente"}
