# TODO List API — Exercício 4.1

API REST simples de gerenciamento de tarefas (TODO list) em memória.

## Requisitos

- Python 3.10+
- pip

## Instalação

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Execução

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Endpoints

| Método | Rota            | Descrição                          | Corpo (JSON)                                        |
|--------|-----------------|------------------------------------|------------------------------------------------------|
| GET    | `/health`       | Health check                       | —                                                    |
| POST   | `/tarefas`      | Criar nova tarefa                  | `{"titulo": "estudar APIs"}`                         |
| GET    | `/tarefas`      | Listar todas as tarefas            | —                                                    |
| GET    | `/tarefas/{id}` | Obter tarefa por ID                | —                                                    |
| PUT    | `/tarefas/{id}` | Atualizar título e/ou conclusão    | `{"titulo": "...", "concluida": true}`               |

## Teste com curl

```bash
# Health check
curl -s localhost:8000/health

# Criar tarefa
curl -s -X POST localhost:8000/tarefas \
  -H "Content-Type: application/json" \
  -d '{"titulo":"estudar APIs"}'

# Obter tarefa
curl -s localhost:8000/tarefas/1

# Atualizar tarefa
curl -s -X PUT localhost:8000/tarefas/1 \
  -H "Content-Type: application/json" \
  -d '{"titulo":"estudar APIs REST","concluida":true}'
```
