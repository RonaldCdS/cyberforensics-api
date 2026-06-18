from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db

# IMPORT DO MODEL: Pasta models -> Arquivo models.py -> Classe ForensicAnalyst
from app.models.models import ForensicAnalyst 

# IMPORT DO SCHEMA: Pasta schemas -> Arquivo analyst.py -> Classes de validação
from app.schemas.analist import AnalystCreate, AnalystResponse

app = FastAPI(title="CyberForensics API")

@app.get("/")
def read_root():
    return {"status": "Online", "message": "CyberForensics OS - Ativo"}

@app.post("/analysts/", response_model=AnalystResponse, status_code=201)
def create_analyst(analyst: AnalystCreate, db: Session = Depends(get_db)):
    # Verifica se a matrícula já existe
    db_analyst = db.query(ForensicAnalyst).filter(ForensicAnalyst.badge_number == analyst.badge_number).first()
    if db_analyst:
        raise HTTPException(status_code=400, detail="Matrícula/Badge já cadastrado.")
    
    # Monta o objeto com os dados recebidos
    new_analyst = ForensicAnalyst(
        name=analyst.name,
        badge_number=analyst.badge_number,
        role=analyst.role
    )
    
    db.add(new_analyst)
    db.commit()
    db.refresh(new_analyst)
    return new_analyst