import logging
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from .config import Config
logger = logging.getLogger(__name__)

class RAGCore:
    def __init__(self):
        self.vectorstore = None
        self.llm = None
        self.chain = None
        self.initialize_rag()
    
    def initialize_rag(self):
        try:
            # Carrega a base de conhecimento
            loader = TextLoader('data/knowledge_base.txt')
            documents = loader.load()
            
            # Divide o texto
            text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
            docs = text_splitter.split_documents(documents)
            
            # Cria Embeddings e Vetores
            embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
            self.vectorstore = FAISS.from_documents(docs, embeddings)
            
            # Configura o Modelo de Chat
            self.llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
            
            # Cria a Chain de Recuperação usando RunnableSequence (compatível com LangChain 1.2.8)
            template = """Use the following pieces of context to answer the question at the end. If you don't know the answer, just say that you don't know, don't try to make up an answer.

{context}

Question: {question}

Answer:"""
            prompt = PromptTemplate.from_template(template)
            
            def format_docs(docs):
                return "\n\n".join(doc.page_content for doc in docs)
            
            self.chain = (
                {"context": self.vectorstore.as_retriever() | format_docs, "question": RunnablePassthrough()}
                | prompt
                | self.llm
                | StrOutputParser()
            )
            
            logger.info("RAG inicializado com sucesso")
        except Exception as e:
            logger.error(f"Erro na inicialização do RAG: {e}")
            raise
    
    def query(self, question):
        if not self.chain:
            raise RuntimeError("RAG não inicializado")
        
        return self.chain.invoke(question)
