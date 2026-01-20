---

# 🏋️ Workout API

API REST desenvolvida com **FastAPI**, seguindo boas práticas de arquitetura, versionamento de rotas, validação de dados com **Pydantic**, persistência com **SQLAlchemy**, migrações com **Alembic** e suporte a **Docker**.

Este projeto tem caráter **educacional**, com foco em aprendizado e organização de APIs modernas em Python.

---

## 🚀 Tecnologias Utilizadas

* **Python 3.12+**
* **FastAPI**
* **Uvicorn**
* **SQLAlchemy**
* **Alembic**
* **Pydantic**
* **PostgreSQL**
* **Docker & Docker Compose**
* **Swagger / OpenAPI**

---

## ⚙️ Configuração do Ambiente

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

---

### 2️⃣ Criar e ativar o ambiente virtual

```bash
python -m venv venv
```

**Windows**

```bash
venv\Scripts\activate
```

**Linux/Mac**

```bash
source venv/bin/activate
```

---

### 3️⃣ Instalar as dependências

```bash
pip install -r requirements.txt
```

---

## 🐳 Executando com Docker (opcional)

```bash
docker-compose up -d
```

---

## ▶️ Executando a API localmente

Na raiz do projeto:

```bash
uvicorn workout_api.main:app --reload
```

A API estará disponível em:

* **[http://127.0.0.1:8000](http://127.0.0.1:8000)**

---

## 📚 Documentação da API (Swagger)

* **Swagger UI**
  👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

* **Redoc**
  👉 [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)


---

## 🗄️ Migrações com Alembic

Criar nova migração:

```bash
alembic revision --autogenerate -m "descricao"
```

Aplicar migrações:

```bash
alembic upgrade head
```

---

## 🧪 Status do Projeto

✔ CRUD completo
✔ Validação de dados
✔ Versionamento
✔ Documentação automática
✔ Estrutura escalável

---

## 📌 Observações

* Projeto desenvolvido para **estudo e prática**
* Não recomendado para produção sem ajustes de segurança
* Variáveis sensíveis devem ficar no `.env`

---

## 👤 Autor

**Raimundo Jr**
Estudante de Análise e Desenvolvimento de Sistemas
Apaixonado por tecnologia e esporte ⚽

---
