# Desafio MBA Engenharia de Software com IA - Full Cycle

## 📋 Descrição do Projeto

Este projeto implementa um pipeline completo de:
1. **Ingestão (ingest.py)**: Carrega PDFs e cria embeddings usando OpenAI, armazenando no PostgreSQL com pgvector
2. **Busca (search.py)**: Realiza buscas de similaridade semântica no banco de dados
3. **Chat (chat.py)**: Interface interativa para fazer perguntas sobre os documentos ingestionados

## 🛠️ Pré-requisitos

Antes de começar, você precisa ter instalado:
- **Python 3.11 ou superior** ([download](https://www.python.org/downloads/))
- **Docker** e **Docker Compose** ([download](https://www.docker.com/products/docker-desktop))
- **OpenAI API Key** ([obtém aqui](https://platform.openai.com/api-keys))
- Um arquivo PDF para ingestionamento (copie para a raiz do projeto)

## 📦 Como Executar

### Passo 1: Clonar o repositório e navegar até o diretório

```bash
cd desafio-tecnico
```

### Passo 2: Configurar arquivo `.env`

Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

```env
# OpenAI Configuration
OPENAI_API_KEY=sk-...  # Sua chave da API OpenAI
OPENAI_MODEL=gpt-4o-mini  # ou gpt-4, gpt-3.5-turbo, etc
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

# PostgreSQL Configuration
PGVECTOR_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/rag
PGVECTOR_COLLECTION=documents

# PDF Configuration
PDF_NAME=seu_documento.pdf  # Coloque o arquivo PDF na raiz do projeto
```

### Passo 3: Iniciar o PostgreSQL com Docker Compose

```bash
docker-compose up -d
```

### Passo 4: Criar e Ativar Ambiente Virtual

```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente (Linux/macOS)
source venv/bin/activate

# Ativar ambiente (Windows)
venv\Scripts\activate
```

### Passo 5: Instalar Dependências

```bash
pip install -r requirements.txt
```

### Passo 6: Ingestionamento de PDF

Antes de fazer perguntas, você precisa ingestioná-lo:

```bash
python src/ingest.py
```

### Passo 7: Usar a Interface de Chat

Após ingestionamento, execute:

```bash
python src/chat.py
```

O programa vai solicitar sua pergunta:
```
Faça sua pergunta: [Digite sua pergunta aqui]
```

O sistema vai:
1. Procurar documentos relevantes no banco de dados
2. Enviar o contexto + pergunta ao modelo OpenAI
3. Retornar uma resposta baseada apenas no conteúdo dos documentos

## 🚀 Fluxo Completo (Quick Start)

```bash
# 1. Clone/navegue até o projeto
cd desafio-tecnico

# 2. Crie .env com suas credenciais

# 3. Inicie PostgreSQL
docker-compose up -d

# 4. Configure ambiente Python
python3 -m venv venv
source venv/bin/activate  # Linux/macOS ou venv\Scripts\activate no Windows

# 5. Instale dependências
pip install -r requirements.txt

# 6. Ingira seu PDF
python src/ingest.py

# 7. Converse com sua IA
python src/chat.py
```