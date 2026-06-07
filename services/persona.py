from database import get_connection
from repository.persona import create, delete, get_all, get_by_docIdentidad, update


def crear_persona(
    docIdentidad: str,
    nombre: str,
    apellido: str,
    edad: int,
    email: str,
) -> dict:
    with get_connection() as conn:
        return create(conn, docIdentidad, nombre, apellido, edad, email)


def listar_personas() -> list[dict]:
    with get_connection() as conn:
        return get_all(conn)


def obtener_persona(docIdentidad: str) -> dict | None:
    with get_connection() as conn:
        return get_by_docIdentidad(conn, docIdentidad)


def actualizar_persona(
    docIdentidad: str,
    nombre: str,
    apellido: str,
    edad: int,
    email: str,
) -> dict | None:
    with get_connection() as conn:
        return update(conn, docIdentidad, nombre, apellido, edad, email)


def eliminar_persona(docIdentidad: str) -> bool:
    with get_connection() as conn:
        return delete(conn, docIdentidad)
