from openai import OpenAI
import json

client = OpenAI(api_key="SUA_API_KEY")

def pensar(comando):
    prompt = f"""
    Você é um assistente que transforma comandos em ações JSON.

    Comando: {comando}
    """

    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    texto = resposta.choices[0].message.content

    try:
        return json.loads(texto)
    except:
        return {"acao": "desconhecido"}
