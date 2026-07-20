from tools.calculator import calculator
from tools.rag import RAG
from tools.web_search import WebSearch
from config import DOCUMENTS_FOLDER


rag = RAG()
rag.load_documents(DOCUMENTS_FOLDER)

web_search = WebSearch()


TOOLS = {
    "calculator": calculator,
    "rag": rag,
    "web_search": web_search
}