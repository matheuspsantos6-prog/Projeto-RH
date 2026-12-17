
# Projeto: Estoque Certo Ltda.
# Modulo: Recursos Humanos
# Aluno: Matheus Pinho
# Turma: Logica de Programaçao
# Data: 17/12/2026

import config


def calcular_salario_bruto(cargo, horas):
    """Calcula o salario bruto de um funcionario."""

    dados_cargo = config.CARGOS[cargo]

    valor_hora = dados_cargo["valor_hora"]

    horas_normais = min(horas, config.HORAS_PADRAO)

    salario_base = horas_normais * valor_hora

    horas_extras = max(0, horas - config.HORAS_PADRAO)

    if dados_cargo["hora_extra"]:
        valor_horas_extras = horas_extras * valor_hora * 2
    else:
        valor_horas_extras = 0

    salario_bruto = salario_base + valor_horas_extras

    return salario_bruto, valor_horas_extras


#-------------------------------------------------------------------
def calcular_inss(salario_bruto):
    """Calcula o desconto do INSS."""

    inss = 0
    limite_anterior = 0

    for limite, aliquota in config.TABELA_INSS:

        if salario_bruto > limite_anterior:

            faixa = min(salario_bruto, limite) - limite_anterior

            inss += faixa * aliquota

            limite_anterior = limite

    return min(inss, config.LIMITE_INSS)


#------------------------------------------------------------------------------
def calcular_irrf(salario_bruto, inss, filhos):
    """Calcula o desconto mensal do Imposto de Renda."""

    base_irrf = salario_bruto - inss - (
        config.DESCONTO_POR_FILHO * filhos
    )

    if base_irrf <= 0:
        return 0

    for limite, aliquota, deducao in config.TABELA_IRRF:

        if base_irrf <= limite:

            irrf = (base_irrf * aliquota) - deducao

            return max(0, irrf)

    return 0

#--------------------------------------------------------------------------

def calcular_salario_liquido(salario_bruto, inss, irrf):
    """Calcula o salario liquido do funcionario."""

    salario_liquido = salario_bruto - inss - irrf

    return salario_liquido

#--------------------------------------------------------------------
def calcular_folha_funcionario(funcionario):
    """Calcula todos os valores da folha de um funcionario."""

    salario_bruto, valor_horas_extras = calcular_salario_bruto(
        funcionario["cargo"],
        funcionario["horas"]
    )

    inss = calcular_inss(salario_bruto)

    irrf = calcular_irrf(
        salario_bruto,
        inss,
        funcionario["filhos"]
    )

    salario_liquido = calcular_salario_liquido(
        salario_bruto,
        inss,
        irrf
    )

    ir_anual = irrf * config.MESES_ANO

    resultado = {
        "nome": funcionario["nome"],
        "cargo": funcionario["cargo"],
        "salario_bruto": salario_bruto,
        "horas_extras": valor_horas_extras,
        "inss": inss,
        "irrf": irrf,
        "ir_anual": ir_anual,
        "salario_liquido": salario_liquido,
        "paga_ir": "Sim" if irrf > 0 else "Não"
    }

    return resultado
