#Arquivo principal do sistema
from models.livro import Livro
from services.biblioteca_service import carregar_livros, salvar_livros

livros = carregar_livros()

print("=============================")
print("=== Sistema de Biblioteca ===") 
print("=============================")
print("== Bem-vindo à Biblioteca! ==")

print("categoria padrão:", Livro.categoria_padrao())

while True:
    print("\nEscolha uma opção:")
    print("1 - Adicionar Livro")
    print("2 - Listar Livros")
    print("3 - Atualizar Livros")
    print("4 - Sair")

    opcao = input("Opção: ")

    if opcao == "1":
        print("\nAdicionando um novo livro")

        titulo = input("Título do livro: ")
        autor = input("Autor do livro: ")
        ano = input("Ano de publicação: ")

        livro = Livro(titulo, autor, ano)
        livros.append(livro)
        salvar_livros(livros)
        print("Livro adicionado com sucesso!")

    elif opcao == "2":

        print("\nLista de Livros:")
        if len(livros) == 0:
            print("Nenhum livro cadastrado.")
        else:
            for i, livro in enumerate(livros):
                print("livro",i)
                livro.exibir()
        
    elif opcao == "3":
        for i, livro in enumerate(livros):
            print(i, "-", livro.titulo)
            pos = int(input("Escolha o número do livro para atualizar: "))
            novo = input("Novo título: ")
            livros[pos].titulo = novo
            salvar_livros(livros)