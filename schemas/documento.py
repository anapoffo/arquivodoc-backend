from pydantic import BaseModel
from typing import Optional, List


class DocumentoSchema(BaseModel):
    """ Define como um novo documento a ser inserido deve ser representado """
    numero_processo: str = "45879/2022-5"
    titulo: str = "Processo de contratação nº 045/2023"
    fundo: Optional[str] = "Administração"
    suporte: Optional[str] = "Papel"
    localizacao: Optional[str] = "Caixa 12, Prateleira B"
    ano_inicial: Optional[int] = 2023
    ano_final: Optional[int] = 2023


class DocumentoBuscaSchema(BaseModel):
    """ Define como deve ser a busca por um documento (pelo id) """
    id: int = 1


class DocumentoViewSchema(BaseModel):
    """ Define como um documento será retornado """
    id: int = 1
    numero_processo: str = "45879/2022-5"
    titulo: str = "Processo de contratação nº 045/2023"
    fundo: Optional[str] = "Administração"
    suporte: Optional[str] = "Papel"
    localizacao: Optional[str] = "Caixa 12, Prateleira B"
    ano_inicial: Optional[int] = 2023
    ano_final: Optional[int] = 2023
    status: str = "disponivel"


class ListagemDocumentosSchema(BaseModel):
    """ Define como uma listagem de documentos será retornada """
    documentos: List[DocumentoViewSchema]


class DocumentoDelSchema(BaseModel):
    """ Define como será a resposta após deletar um documento """
    message: str
    id: int


def apresenta_documento(documento):
    """ Retorna a representação de um documento """
    return {
        "id": documento.id,
        "numero_processo": documento.numero_processo,
        "titulo": documento.titulo,
        "fundo": documento.fundo,
        "suporte": documento.suporte,
        "localizacao": documento.localizacao,
        "ano_inicial": documento.ano_inicial,
        "ano_final": documento.ano_final,
        "status": documento.status
    }


def apresenta_documentos(documentos):
    """ Retorna a representação de uma lista de documentos """
    result = []
    for documento in documentos:
        result.append(apresenta_documento(documento))
    return {"documentos": result}