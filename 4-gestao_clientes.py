from dataclasses import dataclass
import os
os.system('cls')


# ONDE OS DADOS SERÃO SALVOS.
ARQUIVO = 'gestao_clientes.csv'

@dataclass
class Clientes:
    nome : str
    email : str
    telefone : str

def salvar_cliente():
    print('\n== CADASTRA CLIENTE ==')

def mostrar_todos_clientes():
    print('\n== TODOS OS CLIENTES ==')

while True:
    print('''
=== GESTÃO DE CLIENTES ===
1 - CADASTRAR CLIENTE
2 - EXIBIR TODOS OS CLIENTES
3 - SAIR
''')
    opcao = int(input('Digite a opção desejada: '))
    match opcao:
        case 1:
            salvar_cliente()
        case 2:
            mostrar_todos_clientes()
        case 3:
            exit()
        case _:
            print('\nOpção inválida, tente novamente!')
    input('Pressione uma tecla para continuar...')
    os.system('cls')