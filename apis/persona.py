from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from services.persona import (
    actualizar_persona,
    crear_persona,
    eliminar_persona,
    listar_personas,
    obtener_persona,
)

router = APIRouter(prefix="/personas", tags=["personas"])


class PersonaCreate(BaseModel):
    docIdentidad: str = Field(min_length=1)
    nombre: str
    apellido: str
    edad: int = Field(gt=0)
    email: str


class PersonaUpdate(BaseModel):
    nombre: str
    apellido: str
    edad: int = Field(gt=0)
    email: str


class PersonaResponse(BaseModel):
    docIdentidad: str
    nombre: str
    apellido: str
    edad: int
    email: str


@router.post("", response_model=PersonaResponse, status_code=201)
def post_persona(body: PersonaCreate):
    try:
        return crear_persona(
            body.docIdentidad,
            body.nombre,
            body.apellido,
            body.edad,
            body.email,
        )
    except Exception:
        raise HTTPException(status_code=409, detail="docIdentidad already exists")


@router.get("", response_model=list[PersonaResponse])
def get_personas():
    return listar_personas()


@router.get("/{docIdentidad}", response_model=PersonaResponse)
def get_persona(docIdentidad: str):
    persona = obtener_persona(docIdentidad)
    if not persona:
        raise HTTPException(status_code=404, detail="Persona not found")
    return persona


@router.put("/{docIdentidad}", response_model=PersonaResponse)
def put_persona(docIdentidad: str, body: PersonaUpdate):
    persona = actualizar_persona(
        docIdentidad,
        body.nombre,
        body.apellido,
        body.edad,
        body.email,
    )
    if not persona:
        raise HTTPException(status_code=404, detail="Persona not found")
    return persona


@router.delete("/{docIdentidad}", status_code=204)
def delete_persona(docIdentidad: str):
    if not eliminar_persona(docIdentidad):
        raise HTTPException(status_code=404, detail="Persona not found")
