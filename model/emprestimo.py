from sqlalchemy import Column, String, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship, backref
from datetime import datetime
from typing import Union
from model import Base

class Emprestimo(Base):
    __tablename__ = 'emprestimo'

    id = Column(Integer, primary_key=True)
    solicitante = Column(String(100), nullable=False)
    setor = Column(String(100))
    data_saida = Column(DateTime, default=datetime.now())
    prazo_dias = Column(Integer, default=7)
    data_prevista = Column(DateTime)
    data_devolucao = Column(DateTime)
    status = Column(String(20), default='ativo')

    # chave estrangeira que liga o empréstimo ao documento
    documento_id = Column(Integer, ForeignKey("documento.id"), nullable=False)

    # relacionamento: permite acessar o documento a partir do empréstimo
    documento = relationship("Documento", backref=backref("emprestimos", cascade="all, delete-orphan"))

    def __init__(self, solicitante: str, documento_id: int,
                 prazo_dias: int = 7, setor: str = None,
                 data_saida: Union[DateTime, None] = None,
                 data_prevista: Union[DateTime, None] = None):
        """
        Cria um Empréstimo

        Arguments:
            solicitante: nome de quem está retirando o documento
            documento_id: id do documento a ser emprestado
            prazo_dias: prazo em dias para devolução (padrão: 7)
            setor: setor ou instituição do solicitante
            data_saida: data de saída do documento
            data_prevista: data prevista para devolução
        """
        self.solicitante = solicitante
        self.documento_id = documento_id
        self.prazo_dias = prazo_dias
        self.setor = setor

        if data_saida:
            self.data_saida = data_saida

        if data_prevista:
            self.data_prevista = data_prevista