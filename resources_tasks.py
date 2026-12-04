from models import Task, db
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from functools import wraps

Session = sessionmaker(bind=db, autocommit=False) # Variável que permita criar uma conexão com o banco de dados

# Decorador
def manage_session(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        with Session() as session:
            try:
                result = func(session,*args, **kwargs)
                return result
            except Exception as e:
                session.rollback() # Desfaz as alterações caso ocorra algum erro
                print(f"Error: {e}")
                return None
    return wrapper

@manage_session
def register_task(session,tsk: Task):
    tsk.save_task()
    print("Task created with success")

@manage_session
def edit_task(session,update_data_tsk: Task):
    pass

@manage_session
def delete_task(session,id_tsk: int):
    pass