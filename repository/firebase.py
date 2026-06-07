from google.cloud.firestore import Client, DocumentSnapshot


COLLECTION = "personas"


def create(db: Client, docIdentidad: str, nombre: str, apellido: str, edad: int, email: str) -> dict:
    doc_ref = db.collection(COLLECTION).document(docIdentidad)
    if doc_ref.get().exists:
        raise ValueError("docIdentidad already exists")
    data = {"docIdentidad": docIdentidad, "nombre": nombre, "apellido": apellido, "edad": edad, "email": email}
    doc_ref.set(data)
    return data


def get_all(db: Client) -> list[dict]:
    docs = db.collection(COLLECTION).stream()
    return [_doc_to_dict(doc) for doc in docs]


def get_by_docIdentidad(db: Client, docIdentidad: str) -> dict | None:
    doc = db.collection(COLLECTION).document(docIdentidad).get()
    if not doc.exists:
        return None
    return _doc_to_dict(doc)


def update(db: Client, docIdentidad: str, nombre: str, apellido: str, edad: int, email: str) -> dict | None:
    doc_ref = db.collection(COLLECTION).document(docIdentidad)
    if not doc_ref.get().exists:
        return None
    data = {"docIdentidad": docIdentidad, "nombre": nombre, "apellido": apellido, "edad": edad, "email": email}
    doc_ref.set(data)
    return data


def delete(db: Client, docIdentidad: str) -> bool:
    doc_ref = db.collection(COLLECTION).document(docIdentidad)
    doc = doc_ref.get()
    if not doc.exists:
        return False
    doc_ref.delete()
    return True


def _doc_to_dict(doc: DocumentSnapshot) -> dict:
    data = doc.to_dict() or {}
    return {
        "docIdentidad": data.get("docIdentidad", doc.id),
        "nombre": data.get("nombre", ""),
        "apellido": data.get("apellido", ""),
        "edad": data.get("edad", 0),
        "email": data.get("email", ""),
    }
