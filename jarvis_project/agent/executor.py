import time
import webbrowser
from actions.apps import abrir_app, fechar_app

def executar_plano(plano):
    for passo in plano.get("passos", []):
        acao = passo.get("acao")

        if acao == "abrir_app":
            abrir_app(passo.get("app"))

        elif acao == "fechar_app":
            fechar_app(passo.get("app"))

        elif acao == "abrir_site":
            webbrowser.open(passo.get("url"))

        elif acao == "esperar":
            time.sleep(passo.get("tempo", 1))
