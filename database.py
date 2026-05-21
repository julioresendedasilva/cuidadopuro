from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
# URL de conexão (usando SQLite - banco simples em arquivo)
# SQLite é perfeito para começar porque não precisa instalar nada!
DATABASE_URL = "sqlite:///./clientes.db"


# Criando o "motor" do banco
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})


# Criando a "fábrica de sessões"
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Base para criar as tabelas
Base = declarative_base()

