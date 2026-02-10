# Simulação de LLM simples para projeto minimal
# Pode ser trocado por Bedrock/OpenAI depois

from app.logger import log

def gerar_resposta(pergunta: str, contexto: str) -> str:

    log("Gerando resposta com base no contexto")

    prompt = f"""
    Use apenas o contexto abaixo para responder.

    CONTEXTO:
    {contexto}

    PERGUNTA:
    {pergunta}

    Resposta objetiva:
    """

    # Aqui seria chamada real de LLM
    return f"[RESPOSTA SIMULADA BASEADA NO CONTEXTO]\n{contexto[:300]}"
