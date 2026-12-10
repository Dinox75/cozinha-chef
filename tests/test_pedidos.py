import io
import unittest
from contextlib import redirect_stdout

from main import main
from modules.pedidos.service import ItemPedido, Pedido


class PedidoTests(unittest.TestCase):
    def test_total_em_centavos(self):
        pedido = Pedido(1, [ItemPedido("A", 3, 199), ItemPedido("B", 2, 75)])
        self.assertEqual(pedido.total_centavos, 747)

    def test_avanca_ate_entregue_e_para(self):
        pedido = Pedido(1, [ItemPedido("A", 1, 123)])
        self.assertEqual(pedido.status, "recebido")
        self.assertEqual([pedido.avancar() for _ in range(3)], ["em preparo", "pronto", "entregue"])
        with self.assertRaisesRegex(ValueError, "já foi entregue"):
            pedido.avancar()
        self.assertEqual(pedido.status, "entregue")

    def test_valida_mesa_e_itens(self):
        for mesa, itens in ((0, [ItemPedido("A", 1, 10)]), (1, []), (1, ["A"])):
            with self.subTest(mesa=mesa, itens=itens), self.assertRaises(ValueError):
                Pedido(mesa, itens)

    def test_valida_quantidade_e_preco(self):
        for quantidade, preco in ((0, 1), (True, 1), (1, -1), (1, 1.25)):
            with self.subTest(quantidade=quantidade, preco=preco), self.assertRaises(ValueError):
                ItemPedido("A", quantidade, preco)

    def test_demonstracao(self):
        saida = io.StringIO()
        with redirect_stdout(saida):
            main()
        self.assertEqual(saida.getvalue().splitlines(), [
            "Mesa 7: recebido", "em preparo", "pronto", "entregue", "Total: R$ 33,30",
        ])
