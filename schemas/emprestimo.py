from pydantic import BaseModel
from typing import Optional, List


class EmprestimoSchema(BaseModel):
    """ Define como um novo empréstimo a ser registrado deve ser representado """
    documento_id: int = 1
    solicitante: str = "Maria Paula Santos"
    setor: Optional[str] = "Setor de Pesquisa"
    prazo_dias: Optional[int] = 7


class EmprestimoBuscaSchema(BaseModel):
    """ Define como deve ser a busca por um empréstimo (pelo id) """
    id: int = 1


class DevolucaoSchema(BaseModel):
    """ Define como deve ser registrada uma devolução """
    id: int = 1


class EmprestimoViewSchema(BaseModel):
    """ Define como um empréstimo será retornado """
    id: int = 1
    documento_id: int = 1
    documento_titulo: str = "Processo de contratação nº 045/2023"
    documento_numero_processo: str = "45879/2022-5"
    solicitante: str = "Maria Paula Santos"
    setor: Optional[str] = "Setor de Pesquisa"
    data_saida: str = "25/06/2026"
    data_prevista: str = "02/07/2026"
    prazo_dias: int = 7
    atrasado: bool = False
    dias_restantes: int = 7

class ListagemEmprestimosSchema(BaseModel):
    """ Define como uma listagem de empréstimos será retornada """
    emprestimos: List[EmprestimoViewSchema]

class EmprestimoDelSchema(BaseModel):
    """ Define como será a resposta após encerrar um empréstimo """
    message: str
    id: int


def apresenta_emprestimo(emprestimo):
    """ Retorna a representação de um empréstimo """
    from datetime import datetime
    hoje = datetime.now()
    atrasado = hoje > emprestimo.data_prevista
    dias_restantes = (emprestimo.data_prevista - hoje).days
    return {
        "id": emprestimo.id,
        "documento_id": emprestimo.documento_id,
        "documento_titulo": emprestimo.documento.titulo,
        "documento_numero_processo": emprestimo.documento.numero_processo,
        "solicitante": emprestimo.solicitante,
        "setor": emprestimo.setor,
        "data_saida": emprestimo.data_saida.strftime('%d/%m/%Y'),
        "data_prevista": emprestimo.data_prevista.strftime('%d/%m/%Y'),
        "prazo_dias": emprestimo.prazo_dias,
        "atrasado": atrasado,
        "dias_restantes": dias_restantes
    }


def apresenta_emprestimos(emprestimos):
    """ Retorna a representação de uma lista de empréstimos """
    result = []
    for emprestimo in emprestimos:
        result.append(apresenta_emprestimo(emprestimo))
    return {"emprestimos": result}