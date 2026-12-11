from resources import *
from models import *
from datetime import datetime

# c1 = Cliente("Ana Mendes","ana.mendes@gmail.com","932953233")
# c2 = Cliente("Rui Mendes","rui.mendes@gmail.com","932953234")
# c3 = Cliente("Sandra Mendes","sandra.mendes@gmail.com","932953235")

# lista_clientes=[c1,c2,c3]

# for cliente in lista_clientes:
#     registar_cliente(cliente)


p1 = Produto ("Martelo","cabo de 30x10",12.25)
p2 = Produto ("alicate","cabo de Inox",39.99)
p3 = Produto ("chave de fendas","cabo de madeira",28.99,50)
lista_produtos = [p1,p2,p3]

for produto in lista_produtos:
    registrar_produto(produto)

e1 = Encomenda(datetime(2026,12,10),1)
e2 = Encomenda(datetime(2026,12,10),2)
e3 = Encomenda(datetime(2026,12,11),3,"em execução")
lista_encomendas = [e1,e2,e3]

for encomenda in lista_encomendas:
    registar_encomenda(encomenda)

e4= Encomenda (datetime(2026,12,11),5,"em execução")
registar_encomenda(e4)



























# # Criar cliente
# Cliente1 = Cliente(nome="Dinis", email="a14833@oficina.pt", telemovel=932953233)

# print(Cliente1)

# #Criar produto
# Produto1 = Produto(nome="Computador Gaming", descricao="Ryzen 7 5700X3d , gtx 1660super", preco=800, stock=67)

# print(Produto1)

# #Criar encomenda
# Encomenda1 = Encomenda(data="08-10-2010", cliente_id=1, estado="Em execucao")
# Encomenda2 = Encomenda(data="06-07-1967", cliente_id=1, estado="Em execucao")

# print(Encomenda1)

# listaEncomendas = [Encomenda1, Encomenda2]

# Encomenda.criarJson(listaEncomendas)