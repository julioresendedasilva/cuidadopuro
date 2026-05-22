from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

# ================= CONFIGURAÇÃO MYSQL =================
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME")

# URL de conexão MySQL
DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# Criando o motor do banco
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,          # evita erros de conexão perdida
    pool_recycle=3600,           # recicla conexões a cada 1h
    echo=False                   # mude para True se quiser ver as queries SQL
)

# Fábrica de sessões
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para os modelos
Base = declarative_base()

print(f"✅ Conectado ao MySQL: {DB_NAME} em {DB_HOST}:{DB_PORT}")