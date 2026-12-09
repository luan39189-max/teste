from regs import *

def linha(caractere):
    print(caractere*30)

def pesquisaCliente(lista,n): 
    # n: número do cliente, vindo da função cadastroConta
    # lista: lista de registros de clientes
    achou = False
    for i in range(len(lista)):
        if n == lista[i].numeroCliente:
            achou = False
            break
        else:
            achou = True

    return achou


def cadastroCliente(lista):
    print('########### CADASTRO DE CLIENTES ###########')

    i = len(lista)
    while True:
        numero = int(input('Número do Cliente: '))
        if numero == 0:
            break

        lista.append(CLIENTE())
        lista[i].numeroCliente = numero
        lista[i].nome = input('Nome: ')
        lista[i].telefone = input('Telefone: ')
        lista[i].endereco = input('Endereço:')
        i += 1
        linha('-')

def cadastroConta(listaContas,listaClientes):
    print('########### CADASTRO DE CONTA BANCÁRIA ###########')

    i = len(listaContas)
    while True:
        numero = int(input('Número da conta: '))
        if numero == 0:
            break
        numCliente = int(input('Número do Cliente: '))

        if pesquisaCliente(listaClientes,numCliente):
            print('Cliente não cadastrado!')
        else:
            listaContas.append(CONTA_BANCARIA())
            listaContas[i].numeroConta = numero
            listaContas[i].numeroCliente = numCliente
            listaContas[i].saldo = float(input('Saldo: R$ '))
            i += 1
        linha('-')

def relatorioContas(lista):
    
    for i in range(len(lista)):
        linha('*')
        print(f'Número da conta: {lista[i].numeroConta}')
        print(f'Número do cliente: {lista[i].numeroCliente}')
        print(f'Saldo: {lista[i].saldo}')


































































































































# =====================================================================
# EXTRAS PARA ESTUDO - LAÇOS DE REPETIÇÃO (while, for, break, continue, for/else)
# Tudo comentado de propósito, para não alterar o funcionamento do código.
# Para usar: selecione o bloco e descomente (VS Code/PyCharm: Ctrl+/).
# Linhas que começam com ## são só explicação e continuam comentário.
# Os blocos 2 a 6 usam as listas de contas/clientes deste projeto.
# O bloco 7 são exercícios clássicos que funcionam sozinhos.
# Descomente primeiro o bloco 1, pois os outros usam lerInteiro/lerNumero.
# =====================================================================

## ---------- 1) LEITURA COM VALIDAÇÃO: while True + try/except ----------
## Repete a pergunta até o usuário digitar um valor válido.
## Uso: troque int(input('Número da conta: ')) por lerInteiro('Número da conta: ')
# def lerInteiro(msg):
#     while True:
#         try:
#             return int(input(msg))
#         except ValueError:
#             print('Valor inválido! Digite apenas números inteiros.')
#
# def lerNumero(msg):
#     # aceita qualquer número real (inclusive 0 e negativos)
#     while True:
#         try:
#             return float(input(msg))
#         except ValueError:
#             print('Valor inválido! Digite um número.')
#
# def lerValorPositivo(msg):
#     # só aceita valores maiores que zero
#     while True:
#         valor = lerNumero(msg)
#         if valor > 0:
#             return valor
#         print('O valor deve ser maior que zero!')
#
# def linhaTam(caractere, tamanho=30):
#     # versão da linha() em que você escolhe o tamanho
#     print(caractere * tamanho)
#
#
## ---------- 2) MAIOR, MENOR, SOMA, MÉDIA, CONTAGEM (acumulador/contador) ----------
# def maiorSaldo(lista):
#     if len(lista) == 0:
#         return None
#     maior = lista[0]
#     for conta in lista:
#         if conta.saldo > maior.saldo:
#             maior = conta
#     return maior
#
# def menorSaldo(lista):
#     if len(lista) == 0:
#         return None
#     menor = lista[0]
#     for conta in lista:
#         if conta.saldo < menor.saldo:
#             menor = conta
#     return menor
#
# def somaSaldos(lista):
#     total = 0                      # acumulador
#     for conta in lista:
#         total += conta.saldo
#     return total
#
# def mediaSaldos(lista):
#     if len(lista) == 0:
#         return 0
#     return somaSaldos(lista) / len(lista)
#
# def contaSaldosAcimaDe(lista, valor):
#     cont = 0                       # contador
#     for conta in lista:
#         if conta.saldo > valor:
#             cont += 1
#     return cont
#
# def relatorioResumo(lista):
#     maior = maiorSaldo(lista)
#     menor = menorSaldo(lista)
#     linha('=')
#     print(f'Quantidade de contas: {len(lista)}')
#     print(f'Soma dos saldos: R$ {somaSaldos(lista):.2f}')
#     print(f'Média dos saldos: R$ {mediaSaldos(lista):.2f}')
#     if maior is not None:
#         print(f'Maior saldo: R$ {maior.saldo:.2f} (conta {maior.numeroConta})')
#         print(f'Menor saldo: R$ {menor.saldo:.2f} (conta {menor.numeroConta})')
#     linha('=')
#
#
## ---------- 3) PESQUISA (for com return / break) ----------
# def pesquisaConta(lista, numero):
#     for i in range(len(lista)):
#         if lista[i].numeroConta == numero:
#             return i               # devolve a posição na lista
#     return -1                      # -1 = não achou
#
## OBS: o pesquisaCliente original devolve True quando NÃO acha e False quando acha
## (e com a lista vazia devolve False, aceitando cliente que não existe).
## Esta versão devolve True quando ACHA, que é mais natural de ler:
# def pesquisaClienteCorrigida(lista, n):
#     for cliente in lista:
#         if cliente.numeroCliente == n:
#             return True
#     return False
#
#
## ---------- 4) RELATÓRIOS (for, enumerate, laço dentro de laço) ----------
# def relatorioClientes(lista):
#     for i, cli in enumerate(lista, start=1):      # i começa em 1
#         linha('*')
#         print(f'{i}º cliente')
#         print(f'Número: {cli.numeroCliente}')
#         print(f'Nome: {cli.nome}')
#         print(f'Telefone: {cli.telefone}')
#         print(f'Endereço: {cli.endereco}')
#
# def contasDoCliente(listaContas, numCliente):
#     achou = False                  # flag (bandeira)
#     for conta in listaContas:
#         if conta.numeroCliente == numCliente:
#             print(f'Conta {conta.numeroConta} - Saldo: R$ {conta.saldo:.2f}')
#             achou = True
#     if not achou:
#         print('Esse cliente não possui contas.')
#
# def saldoPorCliente(clientes, contas):
#     # para cada cliente, percorre todas as contas (laço dentro de laço)
#     for cli in clientes:
#         total = 0
#         qtd = 0
#         for conta in contas:
#             if conta.numeroCliente == cli.numeroCliente:
#                 total += conta.saldo
#                 qtd += 1
#         print(f'{cli.nome}: {qtd} conta(s) - Total R$ {total:.2f}')
#
#
## ---------- 5) OPERAÇÕES NA CONTA (validação + tentativas com for/else) ----------
# def depositar(lista):
#     numero = lerInteiro('Número da conta: ')
#     pos = pesquisaConta(lista, numero)
#     if pos == -1:
#         print('Conta não encontrada!')
#     else:
#         valor = lerValorPositivo('Valor do depósito: R$ ')
#         lista[pos].saldo += valor
#         print(f'Novo saldo: R$ {lista[pos].saldo:.2f}')
#
# def sacar(lista):
#     numero = lerInteiro('Número da conta: ')
#     pos = pesquisaConta(lista, numero)
#     if pos == -1:
#         print('Conta não encontrada!')
#         return
#     for tentativa in range(1, 4):                 # 3 tentativas
#         valor = lerValorPositivo('Valor do saque: R$ ')
#         if valor <= lista[pos].saldo:
#             lista[pos].saldo -= valor
#             print(f'Novo saldo: R$ {lista[pos].saldo:.2f}')
#             break
#         print(f'Saldo insuficiente! Tentativa {tentativa} de 3.')
#     else:
#         # o else do for só roda se o laço terminou SEM break
#         print('Número máximo de tentativas atingido.')
#
#
## ---------- 6) ORDENAÇÃO (bubble sort: dois for aninhados) ----------
# def ordenarPorSaldo(lista):
#     # do maior para o menor saldo
#     n = len(lista)
#     for i in range(n - 1):
#         for j in range(n - 1 - i):
#             if lista[j].saldo < lista[j + 1].saldo:
#                 lista[j], lista[j + 1] = lista[j + 1], lista[j]
## Atalho do Python: lista.sort(key=lambda c: c.saldo, reverse=True)
#
#
## ---------- 7) EXERCÍCIOS CLÁSSICOS DE LAÇO (não dependem do banco) ----------
# def maiorMenorDigitados():
#     # lê números até digitar 0 e mostra maior, menor, soma, média e quantidade
#     maior = None
#     menor = None
#     soma = 0
#     cont = 0
#     while True:
#         n = lerInteiro('Digite um número (0 para parar): ')
#         if n == 0:
#             break
#         if maior is None or n > maior:
#             maior = n
#         if menor is None or n < menor:
#             menor = n
#         soma += n
#         cont += 1
#     if cont == 0:
#         print('Nenhum número foi digitado.')
#     else:
#         print(f'Maior: {maior} | Menor: {menor}')
#         print(f'Soma: {soma} | Média: {soma / cont:.2f} | Quantidade: {cont}')
#
# def contaParesImpares(qtd):
#     pares = 0
#     impares = 0
#     for i in range(1, qtd + 1):
#         n = lerInteiro(f'Número {i}: ')
#         if n % 2 == 0:
#             pares += 1
#         else:
#             impares += 1
#     print(f'Pares: {pares} | Ímpares: {impares}')
#
# def mediaNotas():
#     qtd = 0
#     while qtd <= 0:                # repete até digitar uma quantidade válida
#         qtd = lerInteiro('Quantas notas? ')
#     soma = 0
#     for i in range(1, qtd + 1):
#         soma += lerNumero(f'Nota {i}: ')
#     print(f'Média: {soma / qtd:.2f}')
#
# def somaApenasPositivos(qtd):
#     # continue = pula para a próxima volta do laço
#     soma = 0
#     for i in range(qtd):
#         n = lerNumero('Número: ')
#         if n < 0:
#             continue
#         soma += n
#     return soma
#
# def somaAte(n):
#     # 1 + 2 + 3 + ... + n
#     soma = 0
#     for i in range(1, n + 1):
#         soma += i
#     return soma
#
# def tabuada(n):
#     for i in range(1, 11):
#         print(f'{n} x {i:2} = {n * i}')
#
# def fatorial(n):
#     f = 1
#     for i in range(2, n + 1):
#         f *= i
#     return f
#
# def fibonacci(qtd):
#     a, b = 0, 1
#     for _ in range(qtd):
#         print(a, end=' ')
#         a, b = b, a + b
#     print()
#
# def ehPrimo(n):
#     if n < 2:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
#
# def primosAte(limite):
#     for n in range(2, limite + 1):
#         if ehPrimo(n):
#             print(n, end=' ')
#     print()
#
# def somaDigitos(n):
#     # while com divisão inteira: 123 -> 1 + 2 + 3
#     n = abs(n)
#     soma = 0
#     while n > 0:
#         soma += n % 10
#         n //= 10
#     return soma
#
# def inverterNumero(n):
#     # 123 -> 321
#     inv = 0
#     while n > 0:
#         inv = inv * 10 + n % 10
#         n //= 10
#     return inv
#
# def contagemRegressiva(n):
#     while n >= 0:
#         print(n)
#         n -= 1
#
# def trianguloAsteriscos(altura):
#     for i in range(1, altura + 1):
#         print('*' * i)
#
# def contaVogais(texto):
#     # for percorrendo cada letra de uma string
#     cont = 0
#     for letra in texto.lower():
#         if letra in 'aeiou':
#             cont += 1
#     return cont
#
# def adivinheNumero(secreto=7):
#     tentativas = 0
#     while True:
#         palpite = lerInteiro('Seu palpite: ')
#         tentativas += 1
#         if palpite == secreto:
#             print(f'Acertou em {tentativas} tentativa(s)!')
#             break
#         elif palpite < secreto:
#             print('Maior!')
#         else:
#             print('Menor!')
