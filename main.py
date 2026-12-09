from regs import *
from mod06 import *

clientes = []
contasBancarias = []

cadastroCliente(clientes)
cadastroConta(contasBancarias,clientes)

relatorioContas(contasBancarias)





































































































































# =====================================================================
# EXTRAS PARA ESTUDO - MENU E TESTES
# Tudo comentado de propósito, para não alterar o funcionamento do código.
# Para usar: selecione o bloco e descomente (VS Code/PyCharm: Ctrl+/).
# Linhas que começam com ## são só explicação e continuam comentário.
# Para o menu funcionar, descomente também os blocos do mod06.py.
# =====================================================================

## ---------- MENU COM while True ----------
## (se usar o menu, comente as 3 chamadas do começo para não cadastrar duas vezes)
# while True:
#     linha('=')
#     print('1 - Cadastrar cliente')
#     print('2 - Cadastrar conta')
#     print('3 - Relatório de contas')
#     print('4 - Relatório de clientes')
#     print('5 - Resumo (soma, média, maior e menor saldo)')
#     print('6 - Depositar')
#     print('7 - Sacar')
#     print('8 - Ordenar contas por saldo (maior primeiro)')
#     print('9 - Saldo total por cliente')
#     print('0 - Sair')
#     opcao = input('Escolha: ')
#
#     if opcao == '1':
#         cadastroCliente(clientes)
#     elif opcao == '2':
#         cadastroConta(contasBancarias, clientes)
#     elif opcao == '3':
#         relatorioContas(contasBancarias)
#     elif opcao == '4':
#         relatorioClientes(clientes)
#     elif opcao == '5':
#         relatorioResumo(contasBancarias)
#     elif opcao == '6':
#         depositar(contasBancarias)
#     elif opcao == '7':
#         sacar(contasBancarias)
#     elif opcao == '8':
#         ordenarPorSaldo(contasBancarias)
#         relatorioContas(contasBancarias)
#     elif opcao == '9':
#         saldoPorCliente(clientes, contasBancarias)
#     elif opcao == '0':
#         print('Encerrando...')
#         break
#     else:
#         print('Opção inválida!')
#
#
## ---------- TESTES RÁPIDOS DOS EXERCÍCIOS CLÁSSICOS (descomente um por vez) ----------
# maiorMenorDigitados()
# contaParesImpares(5)
# mediaNotas()
# print(somaApenasPositivos(5))
# print(somaAte(10))
# tabuada(lerInteiro('Tabuada de: '))
# print(fatorial(5))
# fibonacci(10)
# primosAte(50)
# print(somaDigitos(1234))
# print(inverterNumero(1234))
# contagemRegressiva(5)
# trianguloAsteriscos(5)
# print(contaVogais('Laços de repetição'))
# adivinheNumero(7)
