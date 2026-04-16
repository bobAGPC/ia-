import subprocess

def abrir_app(nome):
    subprocess.Popen(nome)

def fechar_app(nome):
    subprocess.call(f"taskkill /f /im {nome}.exe", shell=True)
