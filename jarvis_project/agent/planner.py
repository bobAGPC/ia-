from openai import OpenAI
import json

client = OpenAI(api_key="SUA_API_KEY")

def criar_plano(objetivo):
    prompt = f"""
    Você é um agente que cria planos de execução para um computador.

    Objetivo: {objetivo}

    Retorne um JSON com passos.
    """

    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    texto = resposta.choices[0].message.content

    try:
        return json.loads(texto)
    except:
        return {"passos": []}
