import time
import logging
from .config import Config
from .rag_core import RAGCore

# Configura o logging usando o nível definido no config
logging.basicConfig(
    level=getattr(logging, Config.LOG_LEVEL.upper(), logging.INFO),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def chat_cli():
    """Inicia a interface de linha de comando para o chat."""
    print("--- Cérebro Digital FITFILM (LCEL) ---")
    print("Digite 'sair' para encerrar.")

    try:
        # Inicializa o core do RAG
        rag = RAGCore()

        while True:
            query = input("\nPergunta: ")
            if query.lower() in ['sair', 'exit', 'quit']:
                break

            start_time = time.time()
            try:
                response = rag.query(query)
                latency = time.time() - start_time

                in_tokens = len(query) // 4
                out_tokens = len(response) // 4

                print(f"\nAI: {response}")
                print(f"--- [MÉTRICAS] Latência: {latency:.2f}s | In: ~{in_tokens} tkn | Out: ~{out_tokens} tkn ---")

            except Exception as e:
                logger.error(f"Erro ao processar a pergunta: {e}")
                print("Ocorreu um erro ao processar sua pergunta. Verifique os logs.")

    except Exception as e:
        logger.critical(f"Falha crítica na inicialização: {e}")
        print(f"Não foi possível iniciar o assistente. Erro: {e}")

if __name__ == "__main__":
    chat_cli()
