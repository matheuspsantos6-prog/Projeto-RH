# Projeto: Estoque Certo Ltda.
# Modulo: Recursos Humanos
# Aluno: Matheus Pinho
# Turma: Logica de Programaçao
# Data: 17/12/2026

import utils
import rh


def menu_principal():
    """Exibe o menu principal do sistema."""

    dados_sistema = {
        "funcionarios": []
    }

    while True:

        print("\n===== ESTOQUE CERTO LTDA. =====")
        print("1 - Recursos Humanos")
        print("0 - Sair do sistema")

        opcao = utils.ler_opcao(
            "Escolha uma opcao: ",
            ["1", "0"]
        )

        if opcao == "1":
            rh.menu_rh(dados_sistema)

        elif opcao == "0":
            print("\nEncerrando o sistema...")
            break


if __name__ == "__main__":
    try:
        menu_principal()

    except KeyboardInterrupt:
        print("\nExecucao interrompida pelo usuario.")
