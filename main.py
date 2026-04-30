from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Tarefa
from schemas import TarefaCreate, TarefaResponse
from typing import List

app = FastAPI()

@app.post("/tarefas")
def criar_tarefa(tarefa: TarefaCreate, db: Session = Depends(get_db)):
    nova = Tarefa(titulo=tarefa.titulo, descricao=tarefa.descricao)
    db.add(nova)
    db.commit()
    db.refresh(nova)
    return nova

@app.get("/tarefas")
def listar_tarefas(db: Session = Depends(get_db)):
    tarefas = db.query(Tarefa).all()
    return tarefas

@app.get("/tarefas/{id}")
def buscar_tarefa(id: int, db: Session = Depends(get_db)):
    tarefa = db.query(Tarefa).filter(Tarefa.id == id).first()
    if tarefa is None:
        raise HTTPException(status_code=404, detail="não encontrada")
    return tarefa

@app.put("/tarefas/{id}")
def atualizar_tarefa(id: int, dados: TarefaCreate, db: Session = Depends(get_db)):
    tarefa = db.query(Tarefa).filter(Tarefa.id == id).first()
    tarefa.titulo = dados.titulo
    tarefa.descricao = dados.descricao
    db.commit()
    return tarefa

@app.delete("/tarefas/{id}")
def deletar_tarefa(id: int, db: Session = Depends(get_db)):
    tarefa = db.query(Tarefa).filter(Tarefa.id == id).first()
    db.delete(tarefa)
    db.commit()
    return {"msg": "deletado"}
