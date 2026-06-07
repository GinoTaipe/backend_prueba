import pyodbc


def create(
    conn: pyodbc.Connection,
    docIdentidad: str,
    nombre: str,
    apellido: str,
    edad: int,
    email: str,
) -> dict:
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Persona (docIdentidad, nombre, apellido, edad, email) "
        "OUTPUT INSERTED.* "
        "VALUES (?, ?, ?, ?, ?)",
        docIdentidad,
        nombre,
        apellido,
        edad,
        email,
    )
    row = cursor.fetchone()
    return _row_to_dict(row)


def get_all(conn: pyodbc.Connection) -> list[dict]:
    cursor = conn.cursor()
    cursor.execute("SELECT docIdentidad, nombre, apellido, edad, email FROM Persona")
    return [_row_to_dict(row) for row in cursor.fetchall()]


def get_by_docIdentidad(conn: pyodbc.Connection, docIdentidad: str) -> dict | None:
    cursor = conn.cursor()
    cursor.execute(
        "SELECT docIdentidad, nombre, apellido, edad, email FROM Persona WHERE docIdentidad = ?",
        docIdentidad,
    )
    row = cursor.fetchone()
    return _row_to_dict(row) if row else None


def update(
    conn: pyodbc.Connection,
    docIdentidad: str,
    nombre: str,
    apellido: str,
    edad: int,
    email: str,
) -> dict | None:
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE Persona SET nombre = ?, apellido = ?, edad = ?, email = ? "
        "OUTPUT INSERTED.* "
        "WHERE docIdentidad = ?",
        nombre,
        apellido,
        edad,
        email,
        docIdentidad,
    )
    row = cursor.fetchone()
    return _row_to_dict(row) if row else None


def delete(conn: pyodbc.Connection, docIdentidad: str) -> bool:
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM Persona WHERE docIdentidad = ?",
        docIdentidad,
    )
    return cursor.rowcount > 0


def _row_to_dict(row: pyodbc.Row) -> dict:
    return {
        "docIdentidad": row.docIdentidad,
        "nombre": row.nombre,
        "apellido": row.apellido,
        "edad": row.edad,
        "email": row.email,
    }
