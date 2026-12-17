# Projeto: Estoque Certo Ltda.
# Modulo: Recursos Humanos
# Aluno: Matheus Pinho
# Turma: Logica de Programaçao
# Data: 17/12/2026

import rh_calculos
import relatorio_modelo


def formatar_moeda(valor):
    """Formata um valor monetario no padrao brasileiro."""

    valor_formatado = f"{valor:,.2f}"
    valor_formatado = valor_formatado.replace(",", "X")
    valor_formatado = valor_formatado.replace(".", ",")
    valor_formatado = valor_formatado.replace("X", ".")

    return f"R$ {valor_formatado}"

#--------------------------------------------------------------------
def gerar_dados_folha(funcionarios):
    """Gera os dados calculados de todos os funcionarios."""

    resultados = []

    for funcionario in funcionarios:
        resultado = rh_calculos.calcular_folha_funcionario(funcionario)
        resultados.append(resultado)

    return resultados

#--------------------------------------------------------------------
def calcular_total_folha(resultados):
    """Calcula o valor total da folha de pagamento."""

    total = 0

    for funcionario in resultados:
        total += funcionario["salario_liquido"]

    return total

#--------------------------------------------------------------------
def ordenar_funcionarios(resultados):
    """Ordena os funcionarios pelo nome."""

    resultados_ordenados = sorted(
        resultados,
        key=lambda funcionario: funcionario["nome"].casefold()
    )

    return resultados_ordenados

#---------------------------------------------------------------------------------------

def montar_relatorio_folha(resultados, total_folha):
    """Monta o conteudo textual da folha de pagamento."""

    secoes = []

    for funcionario in resultados:

        nome = funcionario["nome"]

        linhas = [
            f"Cargo: {funcionario['cargo']}",
            f"Salario bruto: {formatar_moeda(funcionario['salario_bruto'])}",
            f"Horas extras: {formatar_moeda(funcionario['horas_extras'])}",
            f"INSS: {formatar_moeda(funcionario['inss'])}",
            f"IRRF: {formatar_moeda(funcionario['irrf'])}",
            f"IR anual: {formatar_moeda(funcionario['ir_anual'])}",
            f"Salario liquido: {formatar_moeda(funcionario['salario_liquido'])}",
            f"Paga IR: {funcionario['paga_ir']}"
        ]

        secoes.append({
            "titulo": f"Funcionario: {nome}",
            "linhas": linhas
        })

    secoes.append({
        "titulo": "TOTAL DA FOLHA",
        "linhas": [
            f"Total liquido a pagar: {formatar_moeda(total_folha)}"
        ]
    })

    return secoes


#---------------------------------------------------------------------------

def gerar_relatorio_folha(funcionarios, autores, formato):
    """Gera o relatorio completo da folha de pagamento."""

    if len(funcionarios) == 0:
        print("Nenhum funcionario cadastrado!")
        return

    resultados = gerar_dados_folha(funcionarios)

    resultados = ordenar_funcionarios(resultados)

    total_folha = calcular_total_folha(resultados)

    secoes = montar_relatorio_folha(
        resultados,
        total_folha
    )

    cabecalho = relatorio_modelo.criar_cabecalho(
        "Recursos Humanos",
        "Folha de Pagamento",
        autores
    )

    resumo = {
        "quantidade_funcionarios": len(resultados),
        "total_folha": total_folha
    }

    dados_json = []

    for funcionario in resultados:
        funcionario_json = funcionario.copy()

        campos_monetarios = [
            "salario_bruto",
            "horas_extras",
            "inss",
            "irrf",
            "ir_anual",
            "salario_liquido"
        ]

        for campo in campos_monetarios:
            funcionario_json[campo] = round(
                funcionario_json[campo], 2
            )

        dados_json.append(funcionario_json)

    resumo_json = resumo.copy()
    resumo_json["total_folha"] = round(total_folha, 2)
    



    caminho = relatorio_modelo.salvar_relatorio(
        cabecalho,
        secoes,
        dados_json,
        resumo_json,
        formato
    )

    print("\nRelatorio gerado com sucesso!")
    print("Arquivo:", caminho)

    return caminho
