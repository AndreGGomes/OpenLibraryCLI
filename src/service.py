import requests

URL_BASE = "https://openlibrary.org"

"""
O campo ordenação aceita as seguintes possibilidades:
'new', 'old', 'rating asc', 'rating desc', 'want_to_read', 'currently_reading', 'already_read'

A ordenação padrão da API é por relevância, e ocorre quando ordenacao == ""
"""


"""
@param titulo: titulo do livro a ser buscado
@param limite: quantidade máxima de resultados a serem retornados pela função
@param ordenacao: tipo de ordenação dos resultados da saida de função
@return: lista de livros ordenados pelo parametro de ordenacao
"""
def buscar_por_titulo(titulo: str, limite: int = 5, ordenacao: str = "") -> list:
    url = f"{URL_BASE}/search.json"

    if (ordenacao == ""):
        parametros = {
            "title": titulo,
            "limit": limite,
        }
    else:
        parametros = {
            "title": titulo,
            "limit": limite,
            "sort" : ordenacao
        }

    resposta = requests.get(url, parametros)
    resposta.raise_for_status()
    return resposta.json().get("docs", [])

"""
@param autor: autor dos livros a serem buscados
@param limite: quantidade máxima de resultados a serem retornados pela função
@param ordenacao: tipo de ordenação dos resultados da saida de função
@return: lista de livros ordenados pelo parametro de ordenacao
"""
def buscar_por_autor(autor: str, limite: int = 5, ordenacao: str = "") -> list:
    url = f"{URL_BASE}/search.json"
    
    if (ordenacao == ""):
        parametros = {
            "author": autor,
            "limit": limite,
        }
    else:
        parametros = {
            "author": autor,
            "limit": limite,
            "sort" : ordenacao
        }

    resposta = requests.get(url, parametros)
    resposta.raise_for_status()
    return resposta.json().get("docs", [])

"""
@param titulo: titulo do livro a ser buscado
@param autor: autor do livro a ser buscado
@param limite: quantidade máxima de resultados
@param ordenacao: tipo de ordenação
@return: lista de livros que combinam o titulo E o autor
"""
def buscar_por_titulo_e_autor(titulo: str, autor: str, limite: int = 5, ordenacao: str = "") -> list:
    url = f"{URL_BASE}/search.json"
    
    # Montamos os parâmetros combinando 'title' e 'author'
    parametros = {
        "title": titulo,
        "author": autor,
        "limit": limite
    }
    
    if ordenacao != "":
        parametros["sort"] = ordenacao

    resposta = requests.get(url, parametros)
    resposta.raise_for_status()
    return resposta.json().get("docs", [])


def buscar_por_assunto(assunto: str, limite: int = 5) -> list:
    
    assunto_formatado = assunto.lower().strip().replace(" ", "_")
    url = f"{URL_BASE}/subjects/{assunto_formatado}.json"
    
    parametros = {
        "limit": limite,
    }

    resposta = requests.get(url, parametros)
    resposta.raise_for_status()
    return resposta.json().get("works", [])
