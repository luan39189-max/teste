from regs import *
from mod06 import *

clientes = []
contasBancarias = []

cadastroCliente(clientes)
cadastroConta(contasBancarias,clientes)

relatorioContas(contasBancarias)