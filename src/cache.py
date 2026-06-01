import os

_DIR_ATUAL = os.path.dirname(os.path.abspath(__file__))
CAMINHO_CACHE = os.path.join(_DIR_ATUAL, "livros_lidos.txt")


def _normalizar(texto: str) -> str:
    return texto.strip().lower()


def carregar_livros_lidos() -> list[dict]:
    """Lê o .txt e retorna uma lista de dicts com 'titulo', 'autores' e 'ano'."""
    livros = []
    if not os.path.exists(CAMINHO_CACHE):
        return livros
    with open(CAMINHO_CACHE, "r", encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if not linha:
                continue
            # Formato salvo: "Titulo | Autor(es) | Ano"
            partes = linha.split("|")
            titulo  = partes[0].strip() if len(partes) > 0 else "Sem título"
            autores = partes[1].strip() if len(partes) > 1 else "Desconhecido"
            ano     = partes[2].strip() if len(partes) > 2 else "N/A"
            livros.append({"titulo": titulo, "autores": autores, "ano": ano})
    return livros


def ja_foi_lido(titulo: str, autores: str, ano: str) -> bool:
    """Verifica se um livro com esse título, autores E ano já está no cache."""
    livros = carregar_livros_lidos()
    titulo_norm  = _normalizar(titulo)
    autores_norm = _normalizar(autores)
    ano_norm     = _normalizar(ano)
    return any(
        _normalizar(l["titulo"])  == titulo_norm  and
        _normalizar(l["autores"]) == autores_norm and
        _normalizar(l["ano"])     == ano_norm
        for l in livros
    )


def marcar_como_lido(titulo: str, autores: str, ano: str) -> bool:
    """Adiciona o livro ao .txt. Retorna True se adicionou, False se já existia."""
    if ja_foi_lido(titulo, autores, ano):
        return False
    with open(CAMINHO_CACHE, "a", encoding="utf-8") as f:
        f.write(f"{titulo.strip()} | {autores.strip()} | {ano.strip()}\n")
    return True


def remover_livro_lido(titulo: str, autores: str, ano: str) -> bool:
    """Remove um livro do cache pelo título, autores E ano. Retorna True se removeu."""
    livros = carregar_livros_lidos()
    titulo_norm  = _normalizar(titulo)
    autores_norm = _normalizar(autores)
    ano_norm     = _normalizar(ano)
    novos = [
        l for l in livros
        if not (
            _normalizar(l["titulo"])  == titulo_norm  and
            _normalizar(l["autores"]) == autores_norm and
            _normalizar(l["ano"])     == ano_norm
        )
    ]
    if len(novos) == len(livros):
        return False
    with open(CAMINHO_CACHE, "w", encoding="utf-8") as f:
        for l in novos:
            f.write(f"{l['titulo']} | {l['autores']} | {l['ano']}\n")
    return True