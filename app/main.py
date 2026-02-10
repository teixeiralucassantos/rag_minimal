from app.services.vector_store import criar_indice
from app.services.retriever import buscar_contexto
from app.services.llm import gerar_resposta
from app.logger import log
import os


def menu():

    print("""
1 - Criar índice dos documentos
2 - Fazer pergunta (RAG)
0 - Sair
""")


def executar():

    log("==== RAG MINIMAL INICIADO ====")

    while True:

        menu()
        op = input("Opção: ")

        if op == "1":
            criar_indice()

        elif op == "2":
            pergunta = input("Pergunta: ")

            contexto = buscar_contexto(pergunta)

            resposta = gerar_resposta(pergunta, contexto)

            print("\nRESPOSTA:\n")
            print(resposta)
            print("\n")

        elif op == "0":
            break


if __name__ == "__main__":
    executar()
