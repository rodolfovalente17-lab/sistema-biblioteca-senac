Python
import pytest
# Importa a classe Biblioteca do seu arquivo principal. 
from main import Biblioteca 

def test_adicionar_livro():
    biblioteca = Biblioteca()
    resultado = biblioteca.adicionar_livro("O Hobbit", "J.R.R. Tolkien", "1937")
    
    assert resultado == "Livro adicionado com sucesso!"
    assert len(biblioteca.livros) == 1
    assert biblioteca.livros[0].titulo == "O Hobbit"

def test_remover_livro_inexistente():
    biblioteca = Biblioteca()
    # Tenta remover um livro que não foi adicionado
    resultado = biblioteca.remover_livro("Livro Fantasma")
    
    assert resultado == False

def test_ano_invalido_gera_erro():
    biblioteca = Biblioteca()
    # Verifica se o código levanta um erro ao passar um ano que não é número
    with pytest.raises(ValueError):
        biblioteca.adicionar_livro("Teste", "Autor", "AnoErrado")