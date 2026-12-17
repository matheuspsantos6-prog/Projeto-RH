
# Projeto: Estoque Certo Ltda.
# Modulo: Recursos Humanos
# Aluno: Matheus Pinho
# Turma: Logica de Programaçao
# Data: 17/12/2026

# Quantidade de horas padrao por mes
HORAS_PADRAO = 160

# Quantidade de meses do ano
MESES_ANO = 12

# Desconto mensal por filho
DESCONTO_POR_FILHO = 190.00


# Valores dos cargos e regras de horas extras
CARGOS = {
    "Operário": {"valor_hora": 15.00, "hora_extra": True},
    "Supervisor": {"valor_hora": 40.00, "hora_extra": True},
    "Gerente": {"valor_hora": 60.00, "hora_extra": False},
    "Diretor": {"valor_hora": 80.00, "hora_extra": False}
}


# Tabela progressiva do INSS
TABELA_INSS = [
    (1500.00, 0.075),
    (3000.00, 0.09),
    (4500.00, 0.12),
    (8000.00, 0.14)
]

# Limite maximo de desconto do INSS
LIMITE_INSS = 917.50


# Tabela do Imposto de Renda (IRRF)
TABELA_IRRF = [
    (2500.00, 0.00, 0.00),
    (3500.00, 0.075, 187.50),
    (4500.00, 0.15, 450.00),
    (5500.00, 0.225, 787.50),
    (float("inf"), 0.275, 1062.50)
]
