from sqlalchemy import create_engine, event, Column, String, Integer, Float, Date, ForeignKey
from sqlalchemy.orm import declarative_base ,sessionmaker
from datetime import datetime

db = create_engine("sqlite:///encomendas.db")
Base = declarative_base()

@event.listens_for(db,"connect")
def enable_foreign_keys(dbapi_connection,connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

class Cliente(Base):
    __tablename__ = "clientes"
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    nome = Column("nome",String(75),nullable=False)
    email = Column("email",String(100),unique=True)
    telemovel = Column("telemovel",String(9))

    def __init__(self,nome,email,telemovel):
        self.nome = nome
        self.email = email
        self.telemovel = telemovel

    def __str__(self):
        return f"{self.nome} ({self.email}) - Contato: {self.telemovel}"

class Produto(Base):
    __tablename__ = "produtos"
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    produto = Column("produto",String(75),nullable=False)
    descricao = Column("descricao",String(200))
    preco = Column("preco",Float(precision=2))
    stock = Column("stock",Integer,default=100)

    def __init__(self,produto,descricao,preco,stock=100):
        self.produto = produto
        self.descricao = descricao
        self.preco = preco
        self.stock = stock

    def __str__(self):
        return f"{self.produto} - Stock Atual: {self.stock}"

class Encomenda(Base):
    __tablename__ = "encomendas"
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    data_encomenda = Column("data_encomenda",Date)
    cliente = Column("cliente",ForeignKey("clientes.id"))
    estado = Column("estado",String,default="pendente")

    def __init__(self,data_encomenda,cliente,estado="pendente"):
        self.data_encomenda = data_encomenda
        self.cliente = cliente
        self.estado = estado

    def __str__(self):
        return f"Encomenda do dia {datetime.strftime(self.data_encomenda,'%d-%m-%Y')} do cliente no.{self.cliente} encontra-se no estado {self.estado}"

    def json(self):
        return{
            "data_encomenda":self.data_encomenda
        }
    
    @classmethod
    def estado_em_execucao(cls):
        Session = sessionmaker()
        with Session(bind=db)as session:
            sql = session.query(cls).filter(cls.estado=="em execução")
            lista_encomendas = [enc.json() for enc in lista_encomendas]
            with open ("enc.json","w") as f:
                json.dump(lista_encomendas,f,indent=4)

class LinhaEncomenda(Base):
    __tablename__ = "linhas_encomendas"
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    encomenda_id = Column("encomenda_id",ForeignKey("encomendas.id"))
    produto = Column("produto",ForeignKey("produtos.id"))
    quantidade = Column("quantidade",Integer,nullable=False)
    preco_unit = Column("preco_unit",Float(precision=2))

    def __init__(self,encomenda_id,produto,quantidade,preco_unit):
        self.encomenda_id = encomenda_id
        self.produto = produto
        self.quantidade = quantidade
        self.preco_unit = preco_unit

    def __str__(self):
        return f"Linha: Encomenda no.{self.encomenda_id} de {self.quantidade} unidades do produto no.{self.produto} com preço de {self.preco_unit} euros."