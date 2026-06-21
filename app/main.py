from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional


app = FastAPI(title="TODO List API", version="1.0.0")


_tarefas: dict[int, dict] = {}
_proximo_id = 1


class TarefaCreate(BaseModel):
    titulo: str


class TarefaUpdate(BaseModel):
    titulo: Optional[str] = None
    concluida: Optional[bool] = None


class Tarefa(BaseModel):
    id: int
    titulo: str
    concluida: bool


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tarefas", response_model=Tarefa, status_code=201)
def criar_tarefa(payload: TarefaCreate):
    global _proximo_id
    tarefa = {"id": _proximo_id, "titulo": payload.titulo, "concluida": False}
    _tarefas[_proximo_id] = tarefa
    _proximo_id += 1
    return tarefa


@app.get("/tarefas", response_model=list[Tarefa])
def listar_tarefas():
    return list(_tarefas.values())


@app.get("/tarefas/{tarefa_id}", response_model=Tarefa)
def obter_tarefa(tarefa_id: int):
    tarefa = _tarefas.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa


@app.put("/tarefas/{tarefa_id}", response_model=Tarefa)
def atualizar_tarefa(tarefa_id: int, payload: TarefaUpdate):
    tarefa = _tarefas.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    if payload.titulo is not None:
        tarefa["titulo"] = payload.titulo
    if payload.concluida is not None:
        tarefa["concluida"] = payload.concluida
    return tarefa


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
