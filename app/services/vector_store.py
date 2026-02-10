import os
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import CharacterTextSplitter
from app.config import DATA_DIR, EMBED_DIR, EMBED_MODEL
from app.logger import log


def carregar_documentos():
    textos = []

    for arq in os.listdir(DATA_DIR):
        if arq.endswith(".txt"):
            with open(os.path.join(DATA_DIR, arq), "r", encoding="utf-8") as f:
                textos.append(f.read())

    return textos


def criar_indice():
    log("Criando índice vetorial")

    docs = carregar_documentos()

    splitter = CharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )

    partes = splitter.create_documents(docs)

    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)

    vectorstore = FAISS.from_documents(partes, embeddings)

    vectorstore.save_local(EMBED_DIR)

    log("Índice criado com sucesso")
