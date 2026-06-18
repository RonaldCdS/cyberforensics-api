import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Pega a URL do banco de dados configurada no Docker
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://perito_user:perito_password@db:5432/cyberforensics_dev")

# Cria o motor de conexão do banco
engine = create_engine(DATABASE_URL)

# Cria a fábrica de sessões para abrir/fechar conexões
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Classe base para os modelos
Base = declarative_base()

# Função utilitária para as rotas
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()