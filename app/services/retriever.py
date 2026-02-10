from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from app.config import EMBED_DIR, EMBED_MODEL
from app.logger import log


def carregar_retriever():

    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)

    vectorstore = FAISS.load_local(
        EMBED_DIR,
        embeddings
    )

    return vectorstore.as_retriever()


def buscar_contexto(pergunta: str, k=3):

    log(f"Buscando contexto para: {pergunta}")

    retriever = carregar_retriever()

    docs = retriever.get_relevant_documents(pergunta)

    contexto = "\n\n".join([d.page_content for d in docs])

    return contexto
