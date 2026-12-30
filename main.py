import os
from time import sleep
wish_list=[{'titulo':'Farenheit451','autor':'Ray BradBury','categoria':'Romance'},
           {'titulo':'Admiravel Mundo Novo','autor':'Aldous Huxley','categoria':'Romance'},
           {'titulo':'Revolução Dos Bichos','autor':'Geroge Orwell','categoria':'Romance'}]

livros_lidos=[{'titulo':'Capitães da Areia','autor':'Jorge Amado','categoria':'Romance'},
              {'titulo':'Hamlet','autor':'William Shakespeare','categoria':'Tragédia'},
              {'titulo':'Virando Séculos','autor':'Nicolau Schevchenko','categoria':'Análise'}]


def imprime_nome():
    os.system('cls')
    print('''
    ██████╗░██╗██████╗░██╗░░░░░██╗░█████╗░████████╗███████╗░█████╗░░█████╗░  ██████╗░██████╗░░█████╗░████████╗░█████╗░
    ██╔══██╗██║██╔══██╗██║░░░░░██║██╔══██╗╚══██╔══╝██╔════╝██╔══██╗██╔══██╗  ██╔══██╗██╔══██╗██╔══██╗╚══██╔══╝██╔══██╗
    ██████╦╝██║██████╦╝██║░░░░░██║██║░░██║░░░██║░░░█████╗░░██║░░╚═╝███████║  ██████╔╝██████╔╝███████║░░░██║░░░███████║
    ██╔══██╗██║██╔══██╗██║░░░░░██║██║░░██║░░░██║░░░██╔══╝░░██║░░██╗██╔══██║  ██╔═══╝░██╔══██╗██╔══██║░░░██║░░░██╔══██║
    ██████╦╝██║██████╦╝███████╗██║╚█████╔╝░░░██║░░░███████╗╚█████╔╝██║░░██║  ██║░░░░░██║░░██║██║░░██║░░░██║░░░██║░░██║
    ╚═════╝░╚═╝╚═════╝░╚══════╝╚═╝░╚════╝░░░░╚═╝░░░╚══════╝░╚════╝░╚═╝░░╚═╝  ╚═╝░░░░░╚═╝░░╚═╝╚═╝░░╚═╝░░░╚═╝░░░╚═╝░░╚═╝
    ''')

def opções():
    print("Opções Disponíveis:")
    print("1-CADASTRO DE NOVO LIVRO")
    print("2-REMOVER UM LIVRO")
    print("3-LISTAR LIVROS")
    print("4-SAIR")
    
def escolhido():
    try:
        escolha=int(input("Informe o número da ação desejada: "))
        if escolha==1:
            cadastro()
        elif escolha==2:
            remove()
        elif escolha==3:
            listagem()
        elif escolha==4:
            encerramento()
        else:
            opção_invalida()
    except:
        opção_invalida()

def encerramento():
    print("Encerrando programa....")

def remove():
    os.system('cls')
    print("De qual lista você deseja remover um livro?")
    print("1-WISH LIST")
    print("2-Livro Lidos")
    escolha=int(input("Informe o número da alternativa desejada: "))
    try:
        if escolha==1:
            remove_wish_list()
        elif escolha==2:
            remove_livros_lidos()
        else:
            opção_invalida()
    except:
        opção_invalida()

def remove_wish_list():
    os.system('cls')
    print("\tRemovendo um livro da Wish List:")
    desejado=input("Informe o título do livro que você quer remover: ")
    for i,livro in enumerate(wish_list):
        if livro['titulo'].lower()==desejado.lower():
            wish_list.pop(i)
            print("Livro Removido com sucesso")
            print("Retornando ao menu, agurde...")
            sleep(3)
            main()
    print("Livro não encontrado... Retornando ao Menu")
    sleep(3)
    main()
    

def remove_livros_lidos():
    os.system('cls')
    print("\tRemovendo um livro de Livros Lidos:")
    desejado=input("Informe o título do livro que você quer remover: ")
    for i,livro in enumerate(livros_lidos):
        if livro['titulo'].lower()==desejado.lower():
            livros_lidos.pop(i)
            print("Livro Removido com sucesso")
            print("Retornando ao menu, agurde...")
            sleep(3)
            main()
    print("Livro não encontrado")
    sleep(3)
    print("Retornando ao menu... Aguarde")
    main()

def listagem():
    os.system('cls')
    print("\tLISTAGEM DE LIVROS")
    print("Qual lista você deseja ver?")
    print("1-Wish List")
    print("2-Livros Lidos")
    escolha=int(input("Informe o número da opção desejada: "))
    try:
        if escolha==1:
            lista_wish_list()
        elif escolha==2:
            lista_livros_lidos()
        else:
            opção_invalida()
    except:
        opção_invalida()

def lista_wish_list():
    os.system('cls')
    print("\tListando os livros da WISH LIST...")
    print(f'{"   TÍTULO".ljust(20)}{'   AUTOR'.ljust(20)}{'   CATEGORIA'.ljust(20)}\n')
    for livro in wish_list:
        titulo_livro=livro['titulo']
        nome_autor=livro['autor']
        categoria_livro=livro['categoria']
        print(f"{titulo_livro.upper().ljust(20)}|{nome_autor.upper().ljust(20)}|{categoria_livro.upper().ljust(20)}")
    print("Voltando ao menu, aguarde...")
    sleep(10)
    main()

def lista_livros_lidos():
    os.system('cls')
    print("\tListando os livros da WISH LIST...")
    print(f'{"   TÍTULO".ljust(20)}{'   AUTOR'.ljust(20)}{'   CATEGORIA'.ljust(20)}')
    for livro in livros_lidos:
        titulo_livro=livro['titulo']
        nome_autor=livro['autor']
        categoria_livro=livro['categoria']
        print(f"{titulo_livro.upper().ljust(20)}|{nome_autor.upper().ljust(20)}|{categoria_livro.upper().ljust(20)}")
    print("Voltando ao menu, aguarde...")
    sleep(10)
    main()

def cadastro():
    os.system('cls')
    print("Onde você deseja cadastrar um novo livro?")
    print("1-WISH LIST")
    print("2-LIVROS LIDOS")
    novo=int(input("informe o número da alternativa desejada: "))
    try:
        if novo==1:
            adiciona_wish_list()
        elif novo==2:
            adiciona_livros_lidos()
        else:
            opção_invalida()
    except:
        opção_invalida()

def adiciona_wish_list():
    os.system('cls')
    print("\tAdicionando Novo Livro à WISH LIST:")
    nome=input("Informe o título do livro: ")
    autor=input(f'Infome o autor de "{nome}": ')
    categoria=input(f'Informe a categoria de "{nome}": ')
    dados_livro={'titulo':nome,'autor':autor,'categoria':categoria}
    wish_list.append(dados_livro)
    print(f'"{nome}" Adicionado com sucesso na Wish List')
    print("Retornando ao Menu...")
    sleep(3)
    main()

def adiciona_livros_lidos():
    os.system('cls')
    print("\tAdicionando novo livro lido:")
    nome=input("Informe o nome do livro: ")
    autor=input(f'Informe o nome do autor de "{nome}": ')
    categoria=input(f'Infome a categoria de "{nome}": ')
    novo_livro={'titulo':nome,'autor':autor,'categoria':categoria}
    livros_lidos.append(novo_livro)
    print(f'"{nome}" Adicionado á livros lidos')
    print('Voltando ao menu...')
    sleep(3)
    main()

def opção_invalida():
    os.system('cls')
    print("Opção invalida, tente novamente...")
    sleep(3)
    main()

def main():
    os.system('cls')
    imprime_nome()
    opções()
    escolhido()

if __name__=='__main__':
    main()