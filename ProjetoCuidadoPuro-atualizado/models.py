from sqlalchemy import Column, Integer, String, DateTime
from database import Base
from datetime import datetime


class Cliente(Base):
    __tablename__ = "clientes"

    id_cliente = Column(Integer, primary_key=True, index=True, autoincrement=True)

    nome_cliente = Column(String(100), nullable=False)
    rg_cliente = Column(String(20), nullable=False)
    cpf_cliente = Column(String(14), nullable=False, unique=True)
    endereco_cliente = Column(String(150), nullable=False)
    telefone_cliente = Column(String(20), nullable=False)
    idade_cliente = Column(Integer, nullable=False)
    
    data_cadastro = Column(DateTime, default=datetime.utcnow)  # utcnow é melhor

    email_cliente = Column(String(100), nullable=False, unique=True)
    senha_cliente = Column(String(100), nullable=False)

    def __repr__(self):
        return f"<Cliente {self.nome_cliente}>"