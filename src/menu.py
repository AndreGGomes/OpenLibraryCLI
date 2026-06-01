from service import buscar_por_titulo, buscar_por_autor, buscar_por_assunto, buscar_por_titulo_e_autor
from cache import carregar_livros_lidos, ja_foi_lido, marcar_como_lido, remover_livro_lido


def _extrair_info(livro: dict, tipo_busca: str) -> tuple[str, str, str]:
    """Extrai título, autores e ano de um livro, independente do tipo de busca."""
    if tipo_busca == "assunto":
        titulo = livro.get("title", "Sem título")
        autores_lista = livro.get("authors", [])
        autores = ", ".join([a.get("name") for a in autores_lista]) if autores_lista else "Desconhecido"
        ano = livro.get("first_publish_year", "N/A")
    else:
        titulo = livro.get("title", "Sem título")
        autores = ", ".join(livro.get("author_name", ["Desconhecido"]))
        ano = livro.get("first_publish_year", "N/A")
    return titulo, autores, str(ano)


def exibir_resultados(livros: list, tipo_busca: str):
    if not livros:
        print("\n[!] Nenhum livro encontrado ou ocorreu um erro na busca.")
        return

    print(f"\n--- RESULTADOS DA BUSCA ({len(livros)} encontrados) ---")

    for i, livro in enumerate(livros, 1):
        titulo, autores, ano = _extrair_info(livro, tipo_busca)
        tag_lido = " \033[92m[já lido]\033[0m" if ja_foi_lido(titulo, autores, ano) else ""

        print(f"{i}. Livro: {titulo}{tag_lido}")
        print(f"   Autor(es): {autores}")
        print(f"   Ano de Lançamento: {ano}")
        print("-" * 30)

    _oferecer_marcacao(livros, tipo_busca)


def _oferecer_marcacao(livros: list, tipo_busca: str):
    """Após exibir resultados, pergunta se o usuário quer marcar algum como lido."""
    print("\nDeseja marcar algum livro como já lido?")
    print("  Digite o número do livro, ou ENTER para voltar ao menu.")
    escolha = input("Opção: ").strip()

    if not escolha:
        return

    try:
        idx = int(escolha) - 1
        if idx < 0 or idx >= len(livros):
            print("[!] Número inválido.")
            return
        livro = livros[idx]
        titulo, autores, ano = _extrair_info(livro, tipo_busca)
        adicionado = marcar_como_lido(titulo, autores, ano)
        if adicionado:
            print(f"[✓] '{titulo}' marcado como já lido e salvo no cache!")
        else:
            print(f"[!] '{titulo}' já estava marcado como lido.")
    except ValueError:
        print("[!] Entrada inválida.")


def exibir_livros_lidos():
    """Exibe todos os livros salvos no cache."""
    livros = carregar_livros_lidos()
    print("\n======= LIVROS JÁ LIDOS =======")
    if not livros:
        print("  Nenhum livro marcado como lido ainda.")
        print("  Faça uma busca e marque um livro como lido!")
        return

    for i, livro in enumerate(livros, 1):
        print(f"{i}. {livro['titulo']}")
        print(f"   Autor(es): {livro['autores']}")
        print(f"   Ano: {livro['ano']}")
        print("-" * 30)

    print(f"\nTotal: {len(livros)} livro(s) lido(s).")
    print("\nDeseja remover algum livro da lista? (Digite o número ou ENTER para voltar)")
    escolha = input("Opção: ").strip()
    if not escolha:
        return
    try:
        idx = int(escolha) - 1
        if idx < 0 or idx >= len(livros):
            print("[!] Número inválido.")
            return
        titulo  = livros[idx]["titulo"]
        autores = livros[idx]["autores"]
        ano     = livros[idx]["ano"]
        removido = remover_livro_lido(titulo, autores, ano)
        if removido:
            print(f"[⨯] '{titulo}' removido da lista de lidos.")
        else:
            print(f"[!] Não foi possível remover '{titulo}'.")
    except ValueError:
        print("[!] Entrada inválida.")


def menu():
    while True:
        print("\n======= BIBLIOTECA DIGITAL (CLIENTE API) =======")
        print("1. Buscar por Título")
        print("2. Buscar por Autor")
        print("3. Buscar por Assunto/Tema")
        print("4. Buscar por Título E Autor")
        print("5. Ver livros já lidos")
        print("0. Sair do Programa")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            print("Encerrando o programa. Até logo!")
            break

        elif opcao == "1":
            termo = input("Digite o título do livro: ")
            limite = int(input("Quantos resultados deseja ver? (Padrão 5): ") or 5)
            resultados = buscar_por_titulo(termo, limite=limite)
            exibir_resultados(resultados, "titulo")

        elif opcao == "2":
            termo = input("Digite o nome do autor: ")
            limite = int(input("Quantos resultados deseja ver? (Padrão 5): ") or 5)
            resultados = buscar_por_autor(termo, limite=limite)
            exibir_resultados(resultados, "autor")

        elif opcao == "3":
            termo = input("Digite o assunto (ex: horror, philosophy): ")
            limite = int(input("Quantos resultados deseja ver? (Padrão 5): ") or 5)
            resultados = buscar_por_assunto(termo, limite=limite)
            exibir_resultados(resultados, "assunto")

        elif opcao == "4":
            titulo = input("Digite o título: ")
            autor = input("Digite o nome do autor: ")
            limite = int(input("Quantos resultados deseja ver? (Padrão 5): ") or 5)
            resultados = buscar_por_titulo_e_autor(titulo, autor, limite=limite)
            exibir_resultados(resultados, "titulo_autor")

        elif opcao == "5":
            exibir_livros_lidos()

        else:
            print("[!] Opção inválida. Tente novamente.")


# rode esse arquivo pra rodar a aplicação
if __name__ == "__main__":
    menu()