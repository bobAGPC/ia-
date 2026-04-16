from agent.planner import criar_plano
from agent.executor import executar_plano
from voice.input import ouvir
from voice.output import falar

while True:
    comando = ouvir()

    if comando:
        falar("Analisando objetivo")

        plano = criar_plano(comando)

        falar("Executando plano")
        executar_plano(plano)

        falar("Tarefa concluída")
