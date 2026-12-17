# Projeto: Estoque Certo Ltda.
# Modulo: Recursos Humanos
# Aluno: Matheus Pinho
# Turma: Logica de Programaçao
# Data: 17/12/2026

import utils
import config


def cadastrar_funcionario(funcionarios):
    """Cadastra um novo funcionario no sistema."""

    print("\n===== CADASTRO DE FUNCIONARIO =====")

    cpf = utils.ler_cpf("Digite o CPF: ")

    for funcionario in funcionarios:
        if funcionario["cpf"] == cpf:
            print("Este CPF ja esta cadastrado!")
            return

    nome = utils.ler_texto("Digite o nome: ")
    rg = utils.ler_rg("Digite o RG: ")
    endereco = utils.ler_texto("Digite o endereco: ")
    telefone = utils.ler_texto("Digite o telefone: ")

    filhos = utils.ler_inteiro(
        "Quantidade de filhos: ",
        minimo=0
    )

    print("\nCARGOS DISPONIVEIS:")
    print("1 - Operário")
    print("2 - Supervisor")
    print("3 - Gerente")
    print("4 - Diretor")

    opcao_cargo = utils.ler_opcao(
        "Escolha o cargo: ",
        ["1", "2", "3", "4"]
    )

    cargos = {
        "1": "Operário",
        "2": "Supervisor",
        "3": "Gerente",
        "4": "Diretor"
    }

    cargo = cargos[opcao_cargo]

    horas = utils.ler_inteiro(
        "Digite as horas trabalhadas no mes: ",
        minimo=0,
        maximo=300
    )

    novo_funcionario = {
        "cpf": cpf,
        "nome": nome,
        "rg": rg,
        "endereco": endereco,
        "telefone": telefone,
        "filhos": filhos,
        "cargo": cargo,
        "horas": horas
    }

    funcionarios.append(novo_funcionario)

    print("\nFuncionario cadastrado com sucesso!")


# ---------------------------------------------------------------------

def listar_funcionarios(funcionarios):
    """Exibe todos os funcionarios em ordem alfabetica."""

    print("\n===== LISTA DE FUNCIONARIOS =====")

    if len(funcionarios) == 0:
        print("Nenhum funcionario cadastrado!")
        return

    funcionarios_ordenados = sorted(
        funcionarios,
        key=lambda funcionario: funcionario["nome"].casefold()
    )

    for funcionario in funcionarios_ordenados:
        print("\n--------------------------------")
        print(f"Nome: {funcionario['nome']}")
        print(f"CPF: {funcionario['cpf']}")
        print(f"RG: {funcionario['rg']}")
        print(f"Endereco: {funcionario['endereco']}")
        print(f"Telefone: {funcionario['telefone']}")
        print(f"Quantidade de filhos: {funcionario['filhos']}")
        print(f"Cargo: {funcionario['cargo']}")
        print(f"Horas trabalhadas: {funcionario['horas']}")
        print("--------------------------------")
