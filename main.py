"""Demonstração do fluxo de um pedido fictício, sem armazenamento."""
from modules.pedidos.service import ItemPedido, Pedido


def main():
    pedido = Pedido(7, (ItemPedido("Sanduíche", 2, 1290), ItemPedido("Suco", 1, 750)))
    print(f"Mesa {pedido.mesa}: {pedido.status}")
    while pedido.status != "entregue":
        print(pedido.avancar())
    reais, centavos = divmod(pedido.total_centavos, 100)
    print(f"Total: R$ {reais},{centavos:02d}")


if __name__ == "__main__":
    main()
