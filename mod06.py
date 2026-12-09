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


