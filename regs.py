from dataclasses import dataclass

@dataclass
class CLIENTE:
    numeroCliente: int = 0
    nome: str = ''
    telefone: str = ''
    endereco: str = ''

@dataclass
class CONTA_BANCARIA:
    numeroConta: int = 0
    numeroCliente: int = 0
    saldo: float = 0









































































# =====================================================================
# EXTRAS PARA ESTUDO - REGISTROS (dataclass)
# Tudo comentado de propósito, para não alterar o funcionamento do código.
# Para usar: selecione o bloco e descomente (VS Code/PyCharm: Ctrl+/).
# Linhas que começam com ## são só explicação e continuam comentário.
# Blocos A, B e C: podem ser descomentados direto.
# Bloco D (métodos): cole dentro da classe CONTA_BANCARIA, não no fim do arquivo.
# =====================================================================

## ---------- A) Registro com LISTA dentro (para percorrer com for) ----------
# from dataclasses import field
#
# @dataclass
# class ALUNO:
#     matricula: int = 0
#     nome: str = ''
#     notas: list = field(default_factory=list)   # cada aluno tem a sua própria lista
#
#     def media(self):
#         soma = 0
#         for nota in self.notas:
#             soma += nota
#         return soma / len(self.notas) if self.notas else 0
#
## Uso:  a = ALUNO(1, 'Ana'); a.notas.append(8.5); a.notas.append(7); print(a.media())
#
#
## ---------- B) Registro de produto/estoque (soma, maior preço, busca) ----------
# @dataclass
# class PRODUTO:
#     codigo: int = 0
#     descricao: str = ''
#     preco: float = 0
#     estoque: int = 0
#
#
## ---------- C) Registro de movimentação (extrato: for somando D e S) ----------
# @dataclass
# class MOVIMENTACAO:
#     numeroConta: int = 0
#     tipo: str = ''        # 'D' = depósito, 'S' = saque
#     valor: float = 0

#     # ---------- D) MÉTODOS PARA A CONTA ----------
#     # Cole estas linhas DENTRO da classe CONTA_BANCARIA (mesma indentação das variáveis)
#     def depositar(self, valor):
#         if valor > 0:
#             self.saldo += valor
#             return True
#         return False
#
#     def sacar(self, valor):
#         if 0 < valor <= self.saldo:
#             self.saldo -= valor
#             return True
#         return False
