# RAG Minimal com Embeddings

Implementação simples de Retrieval-Augmented Generation.

## O que faz

- Indexa documentos TXT
- Cria embeddings semânticos
- Busca por similaridade
- Responde usando contexto recuperado

## Estrutura

- FAISS como vector store  
- HuggingFace embeddings  
- Retriever simples  
- Simulação de LLM

## Como usar

1. Coloque arquivos TXT em:

app/data/

2. Instalar:

pip install -r requirements.txt

3. Executar:

python -m app.main

4. Opções:

- Criar índice  
- Fazer perguntas
