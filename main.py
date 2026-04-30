from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models import Tarefa
from schemas import TarefaCreate, TarefaResponse

app = FastAPI()

@app.post("/tarefas", response_model=TarefaResponse)
def criar_tarefa(tarefa: TarefaCreate, db: Session = Depends(get_db)):
    nova = Tarefa(titulo=tarefa.titulo, descricao=tarefa.descricao)
    db.add(nova)
    db.commit()
    db.refresh(nova)
    return nova

@app.get("/tarefas", response_model=List[TarefaResponse])
def listar_tarefas(db: Session = Depends(get_db)):
    return db.query(Tarefa).all()

@app.get("/tarefas/{id}", response_model=TarefaResponse)
def buscar_tarefa(id: int, db: Session = Depends(get_db)):
    tarefa = db.query(Tarefa).filter(Tarefa.id == id).first()
    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa

@app.put("/tarefas/{id}", response_model=TarefaResponse)
def atualizar_tarefa(id: int, dados: TarefaCreate, db: Session = Depends(get_db)):
    tarefa = db.query(Tarefa).filter(Tarefa.id == id).first()
    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    tarefa.titulo = dados.titulo
    tarefa.descricao = dados.descricao
    db.commit()
    db.refresh(tarefa)
    return tarefa

@app.delete("/tarefas/{id}")
def deletar_tarefa(id: int, db: Session = Depends(get_db)):
    tarefa = db.query(Tarefa).filter(Tarefa.id == id).first()
    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    db.delete(tarefa)
    db.commit()
    return {"msg": "Tarefa deletada"}
