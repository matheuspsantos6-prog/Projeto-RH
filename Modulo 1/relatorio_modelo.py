
# Projeto: Estoque Certo Ltda.
# Modulo: Recursos Humanos
# Aluno: Matheus Pinho
# Turma: Logica de Programaçao
# Data: 17/12/2026

import os
import json
from datetime import datetime


def criar_cabecalho(modulo, titulo, autores):
    """Cria o cabecalho padrao dos relatorios."""

    cabecalho = {
        "empresa": "Estoque Certo Ltda.",
        "modulo": modulo,
        "titulo": titulo,
        "data_geracao": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "autores": autores
    }

    return cabecalho

#------------------------------------------------------------------------


def gerar_txt(cabecalho, secoes):
    """Gera um relatorio no formato TXT."""

    os.makedirs("relatorios", exist_ok=True)

    nome_arquivo = datetime.now().strftime("%Y%m%d_%H%M%S")
    modulo = cabecalho["modulo"].lower().replace(" ", "_")
    caminho = f"relatorios/{modulo}_{nome_arquivo}.txt"

    with open(caminho, "w", encoding="utf-8") as arquivo:

        arquivo.write("====================================\n")
        arquivo.write(cabecalho["empresa"] + "\n")
        arquivo.write(cabecalho["titulo"] + "\n")
        arquivo.write("====================================\n")

        arquivo.write(f"Modulo: {cabecalho['modulo']}\n")
        arquivo.write(f"Data: {cabecalho['data_geracao']}\n")
        arquivo.write(f"Autores: {cabecalho['autores']}\n")

        arquivo.write("\n")

        for secao in secoes:
            titulo = secao["titulo"]
            conteudo = secao["linhas"]

            arquivo.write(f"\n{titulo}\n")
            arquivo.write("-" * 40 + "\n")

            for linha in conteudo:
                arquivo.write(str(linha) + "\n")

    return caminho

#--------------------------------------------------------------------


def gerar_json(cabecalho, dados, resumo):
    """Gera um relatorio no formato JSON."""

    os.makedirs("relatorios", exist_ok=True)

    nome_arquivo = datetime.now().strftime("%Y%m%d_%H%M%S")
    modulo = cabecalho["modulo"].lower().replace(" ", "_")
    caminho = f"relatorios/{modulo}_{nome_arquivo}.json"

    relatorio = {
        "cabecalho": cabecalho,
        "dados": dados,
        "resumo": resumo
    }

    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(relatorio, arquivo, indent=4, ensure_ascii=False)

    return caminho

#-----------------------------------------------------------------------


def salvar_relatorio(cabecalho, secoes, dados, resumo, formato):
    """Escolhe o formato e salva o relatorio."""

    if formato == "txt":
        caminho = gerar_txt(cabecalho, secoes)

    elif formato == "json":
        caminho = gerar_json(cabecalho, dados, resumo)

    else:
        raise ValueError("Formato invalido! Escolha TXT ou JSON.")

    return caminho
