from sqlalchemy import Column, String, Integer, DateTime
from datetime import datetime
from typing import Union
from model import Base

class Documento(Base):
    __tablename__ = 'documento'

    id = Column(Integer, primary_key=True)
    numero_processo = Column(String(50), unique=True, nullable=False)
    titulo = Column(String(200), nullable=False)
    fundo = Column(String(100))
    suporte = Column(String(50))
    localizacao = Column(String(100))
    ano_inicial = Column(Integer)
    ano_final = Column(Integer)
    status = Column(String(20), default='disponivel')
    data_insercao = Column(DateTime, default=datetime.now())

    def __init__(self, numero_processo: str, titulo: str, fundo: str = None,
                 suporte: str = None, localizacao: str = None,
                 ano_inicial: int = None, ano_final: int = None,
                 data_insercao: Union[DateTime, None] = None):
        """
        Cria um Documento

        Arguments:
            numero_processo: código de referência do documento (ex: 45879/2022-5)
            titulo: título do documento
            fundo: fundo ou coleção arquivística
            suporte: tipo de suporte (papel, digital, microfilme...)
            localizacao: localização física (caixa, prateleira)
            ano_inicial: ano inicial das datas-limite
            ano_final: ano final das datas-limite
            data_insercao: data de cadastro no sistema
        """
        self.numero_processo = numero_processo
        self.titulo = titulo
        self.fundo = fundo
        self.suporte = suporte
        self.localizacao = localizacao
        self.ano_inicial = ano_inicial
        self.ano_final = ano_final

        if data_insercao:
            self.data_insercao = data_insercao