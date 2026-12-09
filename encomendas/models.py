from sqlalchemy import create_engine, Column, Intenger, String,event,Foreing_key ,Float, Boolean, Date
from sqlalchemy.orm import sessionmaker, declarative_base

db = create_engine("sqlite:///encomendas.db")
Base = declarative_base()

@event.listens_for(db,"connect")
def enable_foreign_keys(dbapi_connection,connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

class Cliente(Base):
    __tablename__ = "clientes"
    id = Column ("id",Intenger,primary_key = True,autoincrement= True)
    nome = Column("nome",String(75),nullable=False)#prenchimento obrigatorio
    email = Column("email",String(100),unique=True)
    telemovel = Column("telemovel",String(9))

    def __init__(self,nome,email,telemovel):
        self.nome = nome
        self.email = email
        self.telemovel = telemovel

    def __str__(self):
        return f"{self.nome}({self.email}) - Contato {self.telemovel}"

class Produto(Base):
    __tablename__ = "cleintes"
    id = Column("id",Intenger,primary_key=True,autoincrement=True)
    Produto = Column("produto", String (75),nullable=False )
    descricao = Column ("descricao",String(100))
    preco = Column ("preco",Float(precision=2))
    stock = Column ("stock",Float(default=100))

    def __init__(self,produto,descricao,preco,stock):
            self.Produto = Produto
            self.descricao = descricao
            self.preco = preco
            self.stock = stock

class Encomenda(Base):
    __tablename__ = "encomenda"
    cliente = Column("cliente",Foreing_key("clientes.id"))


class LinhaEncomenda(Base):
     __tablename__ ="linhas da encomenda"
     id = Column ("id",Intenger,primary_key=True,autoincrements = True)
     encomenda_id =