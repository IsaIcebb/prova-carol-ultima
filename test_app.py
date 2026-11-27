
"""Complete os testes. Os testes pendentes devem falhar até serem escritos."""
import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app({"TESTING": True})
    with app.test_client() as client:
        yield client


@pytest.fixture
def auth_headers(client):
    resposta = client.post(
        "/login", json={"usuario": "aluno", "senha": "123456"}
    )
    assert resposta.status_code == 200
    token = resposta.get_json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_consulta_tarefas(client):
    resposta = client.get("/tarefas")

    assert resposta.status_code == 200
    assert isinstance(resposta.get_json(), list)
    assert resposta.get_json()[0]["titulo"] == "Estudar Flask"


def test_login_correto(client):
    resposta = client.post(
        "/login",
        json={"usuario": "aluno", "senha": "123456"}
    )

    assert resposta.status_code == 200

    dados = resposta.get_json()

    assert "access_token" in dados
    assert isinstance(dados["access_token"], str)
    assert dados["access_token"] != ""


def test_login_senha_incorreta(client):
    resposta = client.post(
        "/login",
        json={"usuario": "aluno", "senha": "senhaerrada"}
    )

    assert resposta.status_code == 401

    dados = resposta.get_json()

    assert "access_token" not in dados


def test_cadastro_sem_token(client):
    tarefas_antes = client.get("/tarefas").get_json()

    resposta = client.post(
        "/tarefas",
        json={"titulo": "Nova tarefa"}
    )

    assert resposta.status_code == 401

    tarefas_depois = client.get("/tarefas").get_json()

    assert tarefas_depois == tarefas_antes


def test_cadastro_com_token(client, auth_headers):
    tarefas_antes = client.get("/tarefas").get_json()
    ids_antes = [tarefa["id"] for tarefa in tarefas_antes]

    resposta = client.post(
        "/tarefas",
        json={"titulo": "Revisar os testes da API"},
        headers=auth_headers
    )

    assert resposta.status_code == 201

    nova_tarefa = resposta.get_json()

    assert nova_tarefa["titulo"] == "Revisar os testes da API"
    assert nova_tarefa["situacao"] == "pendente"
    assert nova_tarefa["id"] not in ids_antes

    tarefas_depois = client.get("/tarefas").get_json()

    assert nova_tarefa in tarefas_depois


@pytest.mark.parametrize("dados", [{}, {"titulo": ""}, {"titulo": "   "}])
def test_cadastro_titulo_vazio(client, auth_headers, dados):
    tarefas_antes = client.get("/tarefas").get_json()

    resposta = client.post(
        "/tarefas",
        json=dados,
        headers=auth_headers
    )

    assert resposta.status_code == 400

    tarefas_depois = client.get("/tarefas").get_json()

    assert tarefas_depois == tarefas_antes
