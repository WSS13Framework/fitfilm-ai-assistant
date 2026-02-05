import os
from dotenv import load_dotenv

# Carrega variáveis do arquivo .env para o ambiente
load_dotenv()

class Config:
    """Classe para centralizar as configurações do projeto."""
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

    @classmethod
    def validate(cls):
        """Valida se as configurações essenciais foram definidas."""
        if not cls.OPENAI_API_KEY:
            raise ValueError("ERRO: OPENAI_API_KEY não encontrada. Verifique seu arquivo .env.")
