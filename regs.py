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