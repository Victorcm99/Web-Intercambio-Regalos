import random
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

MAX_BCRYPT_LEN = 72

def hash_password(password: str) -> str:
    truncated = password[:MAX_BCRYPT_LEN]
    return pwd_context.hash(truncated)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    truncated = plain_password[:MAX_BCRYPT_LEN]
    return pwd_context.verify(truncated, hashed_password)


def generate_assignments(users):
    """
    Genera una lista con las asignaciones para a quien se va a regalar, con las siguientes reglas
     - Nadie se regala a si mismo
     - Nadie recibe mas de un regalo
     - Si hay conflicto, se reintenta automaticamente
    """

    if len(users) < 2:
        raise ValueError("Se necesitan al menos dos participantes.")

    max_attempts = 1000
    for i in range(max_attempts):
        recipients = users.copy()
        random.shuffle(recipients)

        valid = True
        assignments = []

        for giver, recipient in zip(users, recipients):
            if giver.id == recipient.id:
                valid = False
                break
            assignments.append((giver, recipient))

        if valid:
            return assignments

    raise RuntimeError("No se pudo generar una asignacion valida.")

def assign_recipient_for_user(db,user ,users, assignments_table):
    """
    Si el usuario ya tiene un destinatario lo devuelve, sino genera el sorteo global y guarda todas las partes.
    """
    from . import crud

    existing = crud.get_assignment_for_user(db, user.id)
    if existing:
        recipient = db.query(crud.models.User).get(existing.recipient_id)
        return recipient

    existing_pairs = db.query(crud.models.Assignment).all()
    if existing_pairs:
        assignment = crud.get_assignment_for_user(db, user.id)
        if assignment:
            return db.query(crud.models.User).get(assignment.recipient_id)
        else:
            raise RuntimeError("El sorteo ya se realizo y este usuario no fue incluido.")

    new_assignments = generate_assignments(users)
    for giver, recipient in new_assignments:
        crud.create_assignment(db, giver.id, recipient.id)

    return next(r for g, r in new_assignments if g.id == user.id)