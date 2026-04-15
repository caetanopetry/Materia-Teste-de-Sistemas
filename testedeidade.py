import unittest

def maioridade(idade):
    if idade < 0:
        return False
    return idade >= 18


def test_maioridade():
    assert maioridade(18) == True
    assert maioridade(25) == True
    assert maioridade(17) == False
    assert maioridade(0) == False
    
    print("Todos os testes passaram!")

test_maioridade()
