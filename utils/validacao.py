def codigo_valido(codigo: str) -> bool:
    """
    Função para validar um código textual.
    Regras:
    1. Deve ser uma string.
    2. O tamanho deve ser de 5 ou 6 caracteres.
    3. Os primeiros 4 caracteres devem ser letras maiúsculas.
    4. Os caracteres restantes devem ser números.
    """
    # Verifica se o código é uma string e se o tamanho está entre 5 e 6 caracteres
    if not (isinstance(codigo, str) and 5 <= len(codigo) <= 6):
        return False

    # Separa o prefixo (primeiros 4 caracteres) e o sufixo (o restante)
    prefixo = codigo[:4]
    sufixo = codigo[4:]
    
    # prefixo.isalpha(): verifica se são apenas letras
    # prefixo.isupper(): verifica se todas as letras são maiúsculas
    # sufixo.isdigit(): verifica se todos os caracteres do sufixo são números
    return prefixo.isalpha() and prefixo.isupper() and sufixo.isdigit()