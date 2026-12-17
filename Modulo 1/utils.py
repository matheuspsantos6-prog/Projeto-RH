
# Projeto: Estoque Certo Ltda.
# Modulo: Recursos Humanos
# Aluno: Matheus Pinho
# Turma: Logica de Programaçao
# Data: 17/12/2026

from datetime import datetime
import math


def ler_inteiro(mensagem, minimo=None, maximo=None):
    """Solicita um numero inteiro e valida os limites informados."""

    while True:
        try:
            numero = int(input(mensagem))

            if minimo is not None and numero < minimo:
                print(f"Digite um valor maior ou igual a {minimo}!")
                continue

            if maximo is not None and numero > maximo:
                print(f"Digite um valor menor ou igual a {maximo}!")
                continue

            return numero

        except ValueError:
            print("Erro! Digite apenas numeros inteiros.")

#-----------------------------------------------------------------------------------

def ler_float(mensagem, minimo=None, maximo=None):
    """Solicita um numero decimal e valida os limites informados."""

    while True:
        try:
            numero = float(input(mensagem).replace(",", "."))

            if not math.isfinite(numero):
                print("Erro! Digite um numero decimal valido.")
                continue

            if minimo is not None and numero < minimo:
                print(f"Digite um valor maior ou igual a {minimo}!")
                continue

            if maximo is not None and numero > maximo:
                print(f"Digite um valor menor ou igual a {maximo}!")
                continue

            return numero

        except ValueError:
            print("Erro! Digite um numero decimal valido.")

#-----------------------------------------------------------------------------------

def ler_texto(mensagem):
    """Solicita um texto e impede que o campo fique vazio."""

    while True:
        texto = input(mensagem).strip()

        if texto:
            return texto

        print("Erro! Este campo nao pode ficar vazio.")

#-----------------------------------------------------------------------------------

def ler_cpf(mensagem):
    """Solicita um CPF com exatamente 11 digitos."""

    while True:
        cpf = input(mensagem).strip()

        cpf_limpo = cpf.replace(".", "").replace("-", "")

        if len(cpf_limpo) == 11 and cpf_limpo.isdigit():
            return cpf_limpo

        print("Erro! Digite um CPF valido com 11 numeros.")

#-----------------------------------------------------------------------------------

def ler_rg(mensagem):
    """Solicita um RG com numeros, pontos e tracos."""

    while True:
        try:
            rg = input(mensagem).strip()

            rg_limpo = rg.replace(".", "").replace("-", "")

            if not rg_limpo.isdigit() or not rg_limpo:
                raise ValueError

            return rg

        except ValueError:
            print("Erro! Digite um RG valido, utilizando apenas numeros, pontos e tracos.")


#-----------------------------------------------------------------------------------

def ler_opcao(mensagem, opcoes):
    """Solicita uma opcao e verifica se ela existe no menu."""

    while True:
        opcao = input(mensagem).strip()

        if opcao in opcoes:
            return opcao

        print("Opcao invalida! Escolha uma das opcoes disponiveis.")

#-----------------------------------------------------------------------------------
def ler_data(mensagem):
    """Solicita uma data valida no formato DD/MM/AAAA."""

    while True:
        try:
            data = input(mensagem).strip()
            data_convertida = datetime.strptime(data, "%d/%m/%Y")
            return data_convertida

        except ValueError:
            print("Data invalida! Digite no formato DD/MM/AAAA.")
