import psutil
import time
import os
from datetime import datetime


def limpar_tela():
    os.system("clear")


def uso_cpu():
    return psutil.cpu_percent(interval=1)


def uso_memoria():
    memoria = psutil.virtual_memory()
    return memoria.percent


def uso_disco():
    disco = psutil.disk_usage("/")
    return disco.percent


def salvar_relatorio(cpu, memoria, disco):
    with open("relatorio.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(
            f"{datetime.now()} | CPU: {cpu}% | Memória: {memoria}% | Disco: {disco}%\n"
        )


def main():
    while True:
        limpar_tela()

        cpu = uso_cpu()
        memoria = uso_memoria()
        disco = uso_disco()

        print("===== MONITOR DE SISTEMA (LINUX) =====\n")
        print(f"🧠 Uso da CPU: {cpu}%")
        print(f"💾 Uso da Memória: {memoria}%")
        print(f"📀 Uso do Disco: {disco}%")

        print("\nAtualizando a cada 3 segundos...")
        print("Pressione CTRL + C para sair")

        salvar_relatorio(cpu, memoria, disco)
        time.sleep(3)


if __name__ == "__main__":
    main()