# API de Tarefas — Avaliação Prática SW II

## Descrição

API desenvolvida em Python utilizando Flask, com autenticação JWT para permitir o cadastro de tarefas protegidas por token.

Os dados são armazenados em memória, sem utilização de banco de dados.

## Tecnologias utilizadas

- Python
- Flask
- Flask-JWT-Extended
- Pytest

## Instalação

Clone ou baixe o projeto e acesse sua pasta.

Crie o ambiente virtual:

```bash
py -m venv .venv
```

Instale as dependências:

```bash
./.venv/Scripts/python.exe -m pip install -r requirements.txt
```

## Execução da API

Execute:

```bash
./.venv/Scripts/python.exe app.py
```

A API estará disponível em:

`http://127.0.0.1:5000`

## Credenciais de demonstração

- Usuário: `aluno`
- Senha: `123456`

## Rotas disponíveis

| Método | Rota | Descrição |
|---|---|---|
| POST | `/login` | Realiza autenticação e retorna um token JWT. |
| GET | `/tarefas` | Lista as tarefas cadastradas. |
| POST | `/tarefas` | Cadastra uma tarefa mediante autenticação JWT. |

## Testes automatizados

Para executar os testes:

```bash
./.venv/Scripts/python.exe -m pytest -v
```

Os testes verificam:

- Login com credenciais corretas.
- Login com senha incorreta.
- Consulta de tarefas.
- Cadastro sem token.
- Cadastro com token válido.
- Validação de título vazio, ausente ou contendo apenas espaços.
