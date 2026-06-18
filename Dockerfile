FROM python:3.11-slim

# Define o diretório de trabalho dentro do container
WORKDIR /app

# Desabilita o buffer do Python para vermos os logs em tempo real
ENV PYTHONUNBUFFERED=1

# Instala as dependências do sistema necessárias para o PostgreSQL (psycopg2)
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copia o arquivo de requisitos e instala as bibliotecas
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante do código do projeto para dentro do container
COPY . .

# Expõe a porta que a API vai rodar
EXPOSE 8000

# Comando para rodar o servidor Uvicorn apontando para o main do FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]