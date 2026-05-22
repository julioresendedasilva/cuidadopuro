from fastapi import FastAPI, HTTPException, Depends # type: ignore
from sqlalchemy.orm import Session
from typing import List

from database import SessionLocal, engine, Base

import models
import schemas

# Criar tabelas
Base.metadata.create_all(bind=engine)

# Criar aplicação
app = FastAPI(
    title="API do Projeto Cuidado Puro",
    description="Sistema completo para controlar clientes",
    version="1.0.0"
)

# Sessão do banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ================= HOME =================

@app.get("/")
def home():
    return {
        "mensagem": "Bem-vindo à API do Cuidado Puro!",
    }


# ================= CREATE =================

@app.post("/clientes", response_model=schemas.ClienteResponse, status_code=201)
def cadastro_cliente(
    cliente: schemas.ClienteCreate,
    db: Session = Depends(get_db)
):

    db_cliente = models.Cliente(**cliente.model_dump())

    try:
        db.add(db_cliente)
        db.commit()
        db.refresh(db_cliente)
        return db_cliente

    except Exception as e:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=f"Erro ao salvar cliente: {str(e)}"
        )


# ================= READ ALL =================

@app.get("/clientes", response_model=List[schemas.ClienteResponse])
def listar_clientes(db: Session = Depends(get_db)):

    clientes = db.query(models.Cliente).all()

    return clientes


# ================= READ BY ID =================

@app.get("/clientes/{cliente_id}", response_model=schemas.ClienteResponse)
def buscar_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):

    cliente = db.query(models.Cliente).filter(
        models.Cliente.id_cliente == cliente_id
    ).first()

    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado!"
        )

    return cliente


# ================= SEARCH BY NAME =================

@app.get("/clientes/busca/{nome_cliente}")
def buscar_por_nome(
    nome_cliente: str,
    db: Session = Depends(get_db)
):

    clientes = db.query(models.Cliente).filter(
        models.Cliente.nome_cliente.ilike(f"%{nome_cliente}%")
    ).all()

    return clientes


# ================= UPDATE =================

@app.put("/clientes/{cliente_id}", response_model=schemas.ClienteResponse)
def atualizar_cliente(
    cliente_id: int,
    cliente_update: schemas.ClienteUpdate,
    db: Session = Depends(get_db)
):

    cliente = db.query(models.Cliente).filter(
        models.Cliente.id_cliente == cliente_id
    ).first()

    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado!"
        )

    update_data = cliente_update.model_dump(exclude_unset=True)

    for campo, valor in update_data.items():
        setattr(cliente, campo, valor)

    db.commit()
    db.refresh(cliente)

    return cliente


# ================= DELETE =================

@app.delete("/clientes/{cliente_id}")
def deletar_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):

    cliente = db.query(models.Cliente).filter(
        models.Cliente.id_cliente == cliente_id
    ).first()

    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado!"
        )

    nome_cliente = cliente.nome_cliente

    db.delete(cliente)
    db.commit()

    return {
        "mensagem": f"Cliente '{nome_cliente}' removido com sucesso!"
    }