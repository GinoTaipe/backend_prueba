from database_firebase import get_firestore
from repository.firebase import create, delete, get_all, get_by_docIdentidad, update


def _get_db():
    db = get_firestore()
    if db is None:
        raise RuntimeError("Firebase not initialized")
    return db


def crear_persona(docIdentidad: str, nombre: str, apellido: str, edad: int, email: str) -> dict:
    return create(_get_db(), docIdentidad, nombre, apellido, edad, email)


def listar_personas() -> list[dict]:
    return get_all(_get_db())


def obtener_persona(docIdentidad: str) -> dict | None:
    return get_by_docIdentidad(_get_db(), docIdentidad)


def actualizar_persona(docIdentidad: str, nombre: str, apellido: str, edad: int, email: str) -> dict | None:
    return update(_get_db(), docIdentidad, nombre, apellido, edad, email)


def eliminar_persona(docIdentidad: str) -> bool:
    return delete(_get_db(), docIdentidad)
