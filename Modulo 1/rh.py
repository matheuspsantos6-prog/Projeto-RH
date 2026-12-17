# Projeto: Estoque Certo Ltda.
# Modulo: Recursos Humanos
# Aluno: Matheus Pinho
# Turma: Logica de Programaçao
# Data: 17/12/2026


import utils
import rh_cadastro
import rh_relatorios


def menu_rh(dados_sistema):
    """Executa o menu do modulo de Recursos Humanos."""

    funcionarios = dados_sistema["funcionarios"]
    
    while True:

        print("\n===== MODULO DE RECURSOS HUMANOS =====")
        print("1 - Cadastrar funcionario")
        print("2 - Listar funcionarios")
        print("3 - Gerar folha de pagamento")
        print("0 - Voltar ao menu principal")

        opcao = utils.ler_opcao(
            "Escolha uma opcao: ",
            ["1", "2", "3", "0"]
        )

        if opcao == "1":
            rh_cadastro.cadastrar_funcionario(funcionarios)

        elif opcao == "2":
            rh_cadastro.listar_funcionarios(funcionarios)

        elif opcao == "3":
            formato = utils.ler_opcao(
                "Escolha o formato (txt/json): ",
                ["txt", "json"]
            )

            autores = utils.ler_texto(
                "Digite o nome dos autores: "
            )

            try:
                rh_relatorios.gerar_relatorio_folha(
                    funcionarios,
                    autores,
                    formato
                )

            except OSError:
                print("Erro: nao foi possivel salvar o relatorio.")

        elif opcao == "0":
            print("Voltando ao menu principal...")
            break


if __name__ == "__main__":
    dados_sistema = {
        "funcionarios": []
    }

    try:
        menu_rh(dados_sistema)

    except KeyboardInterrupt:
        print("\nExecucao interrompida pelo usuario.")