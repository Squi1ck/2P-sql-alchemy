from sqlalchemy.orm import sessionmaker
from models import *

Session = sessionmaker

def registar_cliente(c: Cliente):
    session = Session(bind =db)
    Cliente = session.query(Cliente.filter(Cliente.email==c.email).first())# linha ou nome

    if Cliente:
        raise ValueError("Cliente ja existe com este email")
    session.add(c)
    session.commit()
    