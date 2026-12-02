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

# FUNÇÃO PARA SALVAR OS DADOS DOS CLIENTES NO ARQUIVO GESAO_CLIENTES.CSV
def salvar_cliente():
    print('\n== CADASTRA CLIENTE ==')
    try:
        cadastrar = Clientes(
        nome = input('Digite seu nome: '),
        email = input('Digite seu e-mail: '),
        telefone = input('Digite seu telefone: ')
    )
    except ValueError:
        print('Algum dos dados informados não está correto, tente novamente!')
    with open (ARQUIVO, 'a') as arquivo_clientes:
        arquivo_clientes.write(f'{cadastrar.nome}, {cadastrar.email}, {cadastrar.telefone}')
    print('Cliente cadastrado com sucesso!')

# FUNÇÃO PARA ACESSAR OS DADOS DE TODOS OS CLIENTES NO ARQUIVO GESAO_CLIENTES.CSV
def mostrar_todos_clientes():
    try:
        print('\n== TODOS OS CLIENTES ==')
        lista_clientes = []
        with open(ARQUIVO, 'r') as arquivo_clientes:
            for linha in arquivo_clientes:
                nome, email, telefone = linha.strip().split(',')
                lista_clientes.append(Clientes(nome, email, telefone))
        for cliente in lista_clientes:
            print(f'Nome: {cliente.nome}')
            print(f'E-mail: {cliente.email}')
            print(f'Telefone: {cliente.telefone}')
            print('===============================')
    except FileNotFoundError:
        print('Não foram inseridos dados.')
    input('Pressione uma tecla para continuar...')
    os.system('cls')

while True:
    print('''
=== GESTÃO DE CLIENTES ===
1 - CADASTRAR CLIENTE
2 - EXIBIR TODOS OS CLIENTES
3 - SAIR
''')
    try:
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
    except ValueError:
        print('Formato errado de resposta, tente novamente...')
    input('Pressione uma tecla para continuar...')
    os.system('cls')