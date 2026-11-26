from datetime import date, datetime

from pydantic import BaseModel


class DadosPessoais(BaseModel):
    nome_completo: str
    cpf: str
    data_nascimento: date 
    genero: str
    estado_civil: str

class Contato(BaseModel):
    email: str
    telefone_celular: str
    preferencia_contato: str

class Endereco(BaseModel):
    logradouro: str
    numero: str
    complemento: str
    bairro: str
    cidade: str
    estado: str
    cep: str
    pais: str
    coordenadas: dict[str, float]  # Exemplo: {"latitude": -23.5505, "longitude": -46.6333}

class Profissional(BaseModel):
    cargo: str
    empresa: str
    salario_mensal: float
    moeda: str
    habilidades: list[str]

class Pedido(BaseModel): 
    pedido_id: str
    data: datetime
    valor_total: float
    status: str

# Classe pai
class Usuario(BaseModel):
    id: str
    ativo: bool
    dados_pessoais: DadosPessoais
    contato: Contato
    endereco: Endereco
    profissional: Profissional
    historico_pedidos: list[Pedido]


    