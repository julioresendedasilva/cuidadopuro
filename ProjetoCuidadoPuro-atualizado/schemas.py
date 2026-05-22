from pydantic import BaseModel, Field, ConfigDict # type: ignore
from datetime import datetime
from typing import Optional


# ================= BASE =================
class ClienteBase(BaseModel):
    nome_cliente: str = Field(..., min_length=1, max_length=100)
    rg_cliente: str = Field(..., min_length=1, max_length=20)
    cpf_cliente: str = Field(..., min_length=1, max_length=14)
    endereco_cliente: str = Field(..., min_length=1, max_length=150)
    telefone_cliente: str = Field(..., min_length=1, max_length=20)
    idade_cliente: int = Field(..., ge=18)
    email_cliente: str = Field(..., min_length=1, max_length=100)
    senha_cliente: str = Field(..., min_length=6, max_length=100)


# ================= CREATE =================
class ClienteCreate(ClienteBase):
    pass


# ================= UPDATE =================
class ClienteUpdate(BaseModel):
    nome_cliente: Optional[str] = None
    rg_cliente: Optional[str] = None
    cpf_cliente: Optional[str] = None
    endereco_cliente: Optional[str] = None
    telefone_cliente: Optional[str] = None
    idade_cliente: Optional[int] = None
    email_cliente: Optional[str] = None
    senha_cliente: Optional[str] = None


# ================= RESPONSE =================
class ClienteResponse(ClienteBase):
    id_cliente: int
    data_cadastro: datetime

    model_config = ConfigDict(from_attributes=True)