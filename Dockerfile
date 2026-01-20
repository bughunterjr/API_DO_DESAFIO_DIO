# Imagem base estável (recomendada para FastAPI)
FROM python:3.11-slim

# Evita arquivos .pyc e ativa logs diretos
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Diretório de trabalho dentro do container
WORKDIR /app

# Copia apenas os arquivos de dependências primeiro (boas práticas)
COPY requirements.txt .

# Atualiza pip e instala dependências
RUN pip install --upgrade pip \
    && pip install -r requirements.txt

# Copia o restante do projeto
COPY . .

# Expor a porta da aplicação
EXPOSE 8000

# Comando para subir a API
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
