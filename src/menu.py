from service import buscar_por_titulo, buscar_por_autor, buscar_por_assunto, buscar_por_titulo_e_autor

def exibir_resultados(livros, tipo_busca):
    if not livros:
        print("\n[!] Nenhum livro encontrado ou ocorreu um erro na busca.")
        return

    print(f"\n--- RESULTADOS DA BUSCA ({len(livros)} encontrados) ---")
    
    for i, livro in enumerate(livros, 1):
        if tipo_busca == "assunto":
            titulo = livro.get("title", "Sem título")
            autores_lista = livro.get("authors", [])
            autores = ", ".join([a.get("name") for a in autores_lista]) if autores_lista else "Desconhecido"
            ano = livro.get("first_publish_year", "N/A")
        else:
            titulo = livro.get("title", "Sem título")
            autores = ", ".join(livro.get("author_name", ["Desconhecido"]))
            ano = livro.get("first_publish_year", "N/A")

        print(f"{i}. Livro: {titulo}")
        print(f"   Autor(es): {autores}")
        print(f"   Ano de Lançamento: {ano}")
        print("-" * 30)

def menu():
    while True:
        print("\n======= BIBLIOTECA DIGITAL (CLIENTE API) =======")
        print("1. Buscar por Título")
        print("2. Buscar por Autor")
        print("3. Buscar por Assunto/Tema")
        print("4. Buscar por Título E Autor")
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
            
        else:
            print("[!] Opção inválida. Tente novamente.")

#rode esse arquivo pra rodar a aplicação
if __name__ == "__main__":
    menu()