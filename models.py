from sqlalchemy import Column, Integer, String, Float, DateTime
from database import Base
from datetime import datetime


class Cliente(Base):
    """Modelo de Produto - Representa um produto na mercearia"""
   
    # Nome da tabela no banco
    __tablename__ = "Clientes"
   
    # Colunas da tabela (campos da ficha)
    id_cliente = Column(Integer, primary_key=True, index=True)
    nome_cliente = Column(String(100), nullable=False)  # Não pode ser vazio
    rg_cliente = Column(Float, nullable=False)
    cpf_cliente = Column(Float, nullable=False)
    endereco_cliente = Column(String(150), nullable=False) 
    telefone_cliente = Column(Float, nullable=False)
    idade_cliente = Column(Float, nullable=False) 
    data_cadastro = Column(DateTime, default=datetime.now)
    email_cliente = Column(String(100), nullable=False, unique=True)
    senha_cliente = Column(String(100), nullable=False) 
   
    def __repr__(self):
        """Como o produto aparece quando printado"""
        return f"<Cliente {self.nome}>"
