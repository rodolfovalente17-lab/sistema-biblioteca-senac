import os

# Classe que define a estrutura de um Livro
class Livro:
    def __init__(self, titulo, autor, ano):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano

    # Define como o livro aparece quando damos um print
    def __str__(self):
        return f"{self.titulo} | {self.autor} | Ano: {self.ano}"

# Classe responsável por gerenciar a lista de livros
class Biblioteca:
    def __init__(self):
        # Lista que armazenará os objetos da classe Livro
        self.livros = []

    def adicionar_livro(self, titulo, autor, ano):
        # Validação para garantir que o ano seja um número
        if not ano.isdigit():
            raise ValueError("O ano deve ser um número inteiro.")
        
        # Cria um novo objeto Livro e adiciona à lista
        novo_livro = Livro(titulo, autor, int(ano))
        self.livros.append(novo_livro)
        return "Livro adicionado com sucesso!"

    def listar_livros(self):
        # Retorna a lista de livros ou None se estiv2er vazia
        return self.livros if self.livros else None

    def remover_livro(self, titulo):
        # Procura o livro pelo título (ignorando maiúsculas/minúsculas)
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower():
                self.livros.remove(livro)
                return True # Retorna verdadeiro se achou e removeu
        return False # Retorna falso se não encontrou o livro

# Função principal que exibe o menu e interage com o usuário
def menu():
    biblioteca = Biblioteca()
    
    # Laço de repetição infinito para manter o sistema rodando
    while True:
        print("\n--- Sistema de Biblioteca PRO ---")
        print("1 - Adicionar Livro")
        print("2 - Listar Livros")
        print("3 - Remover Livro")
        print("0 - Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            try:
                # Captura os dados e tenta adicionar
                titulo = input("Título: ")
                autor = input("Autor: ")
                ano = input("Ano: ")
                print(biblioteca.adicionar_livro(titulo, autor, ano))
            except ValueError as e:
                # Caso o usuário digite algo errado (ex: ano como texto)
                print(f"Erro: {e}")
                
        elif opcao == "2":
            # Exibe todos os livros cadastrados
            livros = biblioteca.listar_livros()
            if livros:
                for l in livros: print(l)
            else:
                print("Biblioteca vazia.")
                
        elif opcao == "3":
            # Remove um livro baseado na entrada do usuário
            titulo = input("Qual livro deseja remover? ")
            if biblioteca.remover_livro(titulo):
                print("Removido com sucesso.")
            else:
                print("Livro não encontrado.")
                
        elif opcao == "0":
            # Encerra o laço e finaliza o programa
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida.")

# Garante que o menu só execute se o arquivo for rodado diretamente
if __name__ == "__main__":
    menu()