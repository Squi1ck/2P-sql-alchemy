from resources import *
from models import *

c1 = Cliente("Ana Mendes","ana.mendes@gmail.com","932953233")
c2 = Cliente("Rui Mendes","rui.mendes@gmail.com","932953234")
c3 = Cliente("Sandra Mendes","sandra.mendes@gmail.com","932953235")

lista_clientes=[c1,c2,c3]

for cliente in lista_clientes:
    registar_cliente(cliente)

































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