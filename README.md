# Cérebro Digital FITFILM

Assistente de IA baseado em RAG para responder perguntas sobre a FITFILM com base em uma base de conhecimento interna.

## Setup

1.  **Clone o repositório:**
    `git clone <URL_DO_REPOSITORIO>`
    `cd fitfilm-ai-assistant`

2.  **Crie e ative um ambiente virtual:**
    `python3 -m venv venv`
    `source venv/bin/activate`

3.  **Instale as dependências:**
    `pip install -r requirements.txt`

4.  **Configure as variáveis de ambiente:**
    `cp .env.example .env`
    `nano .env` (e adicione sua `OPENAI_API_KEY`)

## Execução

Para iniciar a interface de chat, execute:
`python src/main.py`
