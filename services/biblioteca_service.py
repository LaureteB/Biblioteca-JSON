#Arquivo que contem funções responsaveis por salvar e carregar os livros do arquivo json
import json
from models.livro import Livro

def carregar_livros():
    livros = []
    try:
        with open("livros.json", "r") as arquivos:
            dados = json.load(arquivos)
            livro = Livro(
                item["titulo"],
                item["autor"],
                item["ano"]
            )

            livros.append(livro)
    except:
        pass
    return livros

#Função para salvar os livros em um arquivo json
def salvar_livros(lista_livros):
    dados = []

    for livro in lista_livros:
        dados.append(livro.para_dict())
    with open("livros.json", "w") as arquivo:
        json.dump(dados, arquivo, indent=4)