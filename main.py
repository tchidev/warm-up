import json

import schemas
from pydantic import ValidationError


# checa a saúde da aplicação
def health_check():
    return {"status": "healthy", "database": "connected"}

def get_dados():
    with open("dados.json", "r") as file:
        dados = file.read()

    dados = json.loads(dados)
    usuarios_validados = []

    # Coloco o for aqui para validar cada registro do JSON com o schema Pydantic
    # Usar try/except para capturar erros de validação e exibir no terminal é boa prática.
    for registro in dados:
        try:
            usuario = schemas.Usuario(**registro)
            usuarios_validados.append(usuario)
        except ValidationError as e:
            print(f"Erro de validação para o registro {registro['id']}: {e}")
            continue  # Pula para o próximo registro em caso de erro

    return usuarios_validados

if __name__ == "__main__":
    print(health_check())
    usuarios = get_dados()
    print(f"Usuários validados: {usuarios}")    