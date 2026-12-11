from sqlalchemy.orm import sessionmaker
from models import *

Session = sessionmaker()

def registar_cliente(c: Cliente):
    session = Session(bind =db)
    cliente = session.query(Cliente).filter(Cliente.email==c.email).first()# linha ou nome

    if cliente:
        raise ValueError("Cliente ja existe com este email")
    session.add(c)
    session.commit()
    print("Cliente regitrado com sucesso!")
    session.close()


def registrar_produto(p:Produto):
    with Session(bind=db) as session:
        session.add(p)
        session.commit()
        print ("produto registrado com sucesso")

def registar_encomenda(e:Encomenda):
    with Session(bind=db) as session:
        cliente = session.query(Cliente).filter(Cliente.id==e.cliente).first()
        if not cliente:
            raise ValueError("nao ha nengum cliente com o id indicado!")
        session.add(e)
        session.commit()
        print("Encomenda registrada com sucesso")

def registar_linha_encomenda(le: LinhaEncomenda):
    with Session(bind=db) as session:
        encomenda = session.query(Encomenda).filter(Encomenda.id==le.encomenda_id).first()
        if not encomenda:
            raise ValueError("Não há nenhuma encomenda com este id")
        produto = session.query(Produto).filter(Produto.id==le.produto).first()
        if not produto:
            raise ValueError("Não há nenhum produto com este id")
        preco_compra = produto.preco
        if le.preco_unit < preco_compra:
            raise ValueError("Preço de venda inferior a preço de compra")
        session.add(le)
        session.commit()
        print("Linha inserida com sucesso!")