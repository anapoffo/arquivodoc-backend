from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect
from flask_cors import CORS
from sqlalchemy.exc import IntegrityError
from datetime import datetime, timedelta

from model import Session, Documento, Emprestimo
from logger import logger
from schemas import *

info = Info(title="ArquivoDoc API", version="1.0.0",
            description="API para controle de empréstimo de documentos arquivísticos")
app = OpenAPI(__name__, info=info)
CORS(app)

home_tag = Tag(name="Documentação", description="Seleção de documentação: Swagger, Redoc ou RapiDoc")
documento_tag = Tag(name="Documento", description="Cadastro, visualização e remoção de documentos do acervo")
emprestimo_tag = Tag(name="Empréstimo", description="Registro de empréstimos e devoluções de documentos")


@app.get('/', tags=[home_tag])
def home():
    """Redireciona para /openapi, tela que permite a escolha do estilo de documentação."""
    return redirect('/openapi')


@app.post('/documento', tags=[documento_tag],
          responses={"201": DocumentoViewSchema, "409": ErrorSchema, "400": ErrorSchema})
def add_documento(form: DocumentoSchema):
    """Cadastra um novo documento no acervo."""
    documento = Documento(
        numero_processo=form.numero_processo,
        titulo=form.titulo,
        fundo=form.fundo,
        suporte=form.suporte,
        localizacao=form.localizacao,
        ano_inicial=form.ano_inicial,
        ano_final=form.ano_final
    )
    logger.debug(f"Cadastrando documento com código: '{documento.numero_processo}'")
    try:
        session = Session()
        session.add(documento)
        session.commit()
        logger.debug(f"Cadastrado documento: '{documento.numero_processo}'")
        return apresenta_documento(documento), 201
    except IntegrityError:
        error_msg = "Documento com esse código já cadastrado na base."
        logger.warning(f"Erro ao cadastrar documento '{documento.numero_processo}': {error_msg}")
        return {"message": error_msg}, 409
    except Exception as e:
        error_msg = "Não foi possível cadastrar o documento."
        logger.warning(f"Erro ao cadastrar documento '{documento.numero_processo}': {e}")
        return {"message": error_msg}, 400


@app.get('/documentos', tags=[documento_tag],
         responses={"200": ListagemDocumentosSchema, "404": ErrorSchema})
def get_documentos():
    """Lista todos os documentos do acervo."""
    logger.debug("Buscando todos os documentos")
    session = Session()
    documentos = session.query(Documento).all()
    if not documentos:
        return {"documentos": []}, 200
    return apresenta_documentos(documentos), 200


@app.delete('/documento', tags=[documento_tag],
            responses={"200": DocumentoDelSchema, "404": ErrorSchema, "409": ErrorSchema})
def del_documento(query: DocumentoBuscaSchema):
    """Remove um documento do acervo pelo id."""
    logger.debug(f"Deletando documento id: #{query.id}")
    session = Session()
    documento = session.query(Documento).filter(Documento.id == query.id).first()
    if not documento:
        error_msg = "Documento não encontrado na base."
        logger.warning(f"Erro ao deletar documento id '{query.id}': {error_msg}")
        return {"message": error_msg}, 404
    if documento.status == 'emprestado':
        error_msg = "Não é possível deletar um documento que está emprestado."
        logger.warning(f"Erro ao deletar documento id '{query.id}': {error_msg}")
        return {"message": error_msg}, 409
    session.delete(documento)
    session.commit()
    logger.debug(f"Deletado documento id: #{query.id}")
    return {"message": "Documento removido com sucesso.", "id": query.id}, 200


@app.post('/emprestimo', tags=[emprestimo_tag],
          responses={"201": EmprestimoViewSchema, "404": ErrorSchema, "409": ErrorSchema, "400": ErrorSchema})
def add_emprestimo(form: EmprestimoSchema):
    """Registra a saída de um documento para empréstimo."""
    logger.debug(f"Registrando empréstimo do documento id: '{form.documento_id}'")
    session = Session()
    documento = session.query(Documento).filter(Documento.id == form.documento_id).first()
    if not documento:
        error_msg = "Documento não encontrado na base."
        logger.warning(f"Erro ao registrar empréstimo: {error_msg}")
        return {"message": error_msg}, 404
    if documento.status != 'disponivel':
        error_msg = "Documento não está disponível para empréstimo."
        logger.warning(f"Erro ao registrar empréstimo: {error_msg}")
        return {"message": error_msg}, 409
    try:
        prazo = form.prazo_dias if form.prazo_dias else 7
        data_saida = datetime.now()
        data_prevista = data_saida + timedelta(days=prazo)
        emprestimo = Emprestimo(
            documento_id=form.documento_id,
            solicitante=form.solicitante,
            setor=form.setor,
            prazo_dias=prazo,
            data_saida=data_saida,
            data_prevista=data_prevista
        )
        documento.status = 'emprestado'
        session.add(emprestimo)
        session.commit()
        logger.debug(f"Empréstimo registrado id: '{emprestimo.id}'")
        return apresenta_emprestimo(emprestimo), 201
    except Exception as e:
        error_msg = "Não foi possível registrar o empréstimo."
        logger.warning(f"Erro ao registrar empréstimo: {e}")
        return {"message": error_msg}, 400


@app.get('/emprestimos', tags=[emprestimo_tag],
         responses={"200": ListagemEmprestimosSchema, "404": ErrorSchema})
def get_emprestimos():
    """Lista todos os empréstimos ativos."""
    logger.debug("Buscando empréstimos ativos")
    session = Session()
    emprestimos = session.query(Emprestimo).filter(Emprestimo.status == 'ativo').all()
    if not emprestimos:
        return {"emprestimos": []}, 200
    return apresenta_emprestimos(emprestimos), 200


@app.put('/devolucao', tags=[emprestimo_tag],
         responses={"200": EmprestimoDelSchema, "404": ErrorSchema, "409": ErrorSchema})
def registrar_devolucao(form: DevolucaoSchema):
    """Registra a devolução de um documento emprestado."""
    logger.debug(f"Registrando devolução do empréstimo id: #{form.id}")
    session = Session()
    emprestimo = session.query(Emprestimo).filter(Emprestimo.id == form.id).first()
    if not emprestimo:
        error_msg = "Empréstimo não encontrado na base."
        logger.warning(f"Erro ao registrar devolução id '{form.id}': {error_msg}")
        return {"message": error_msg}, 404
    if emprestimo.status == 'devolvido':
        error_msg = "Este empréstimo já foi encerrado."
        logger.warning(f"Erro ao registrar devolução id '{form.id}': {error_msg}")
        return {"message": error_msg}, 409
    emprestimo.data_devolucao = datetime.now()
    emprestimo.status = 'devolvido'
    emprestimo.documento.status = 'disponivel'
    session.commit()
    logger.debug(f"Devolucao registrada para emprestimo id: #{form.id}")
    return {"message": "Devolucao registrada com sucesso.", "id": form.id}, 200


if __name__ == '__main__':
    app.run(debug=True)