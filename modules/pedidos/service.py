"""Regras de pedidos para a demonstração local do Cozinha Chef."""

from dataclasses import dataclass, field


ETAPAS = ("recebido", "em preparo", "pronto", "entregue")


@dataclass(frozen=True)
class ItemPedido:
    nome: str
    quantidade: int
    preco_unitario_centavos: int

    def __post_init__(self):
        if not isinstance(self.nome, str) or not self.nome.strip():
            raise ValueError("Informe o nome do item.")
        if type(self.quantidade) is not int or self.quantidade <= 0:
            raise ValueError("A quantidade deve ser um inteiro positivo.")
        if type(self.preco_unitario_centavos) is not int or self.preco_unitario_centavos < 0:
            raise ValueError("O preço deve ser um inteiro não negativo em centavos.")

    @property
    def subtotal_centavos(self):
        return self.quantidade * self.preco_unitario_centavos


@dataclass
class Pedido:
    mesa: int
    itens: tuple[ItemPedido, ...]
    _etapa: int = field(default=0, init=False, repr=False)

    def __post_init__(self):
        if type(self.mesa) is not int or self.mesa <= 0:
            raise ValueError("Informe um número de mesa positivo.")
        self.itens = tuple(self.itens)
        if not self.itens or not all(isinstance(item, ItemPedido) for item in self.itens):
            raise ValueError("O pedido deve conter ao menos um item válido.")

    @property
    def status(self):
        return ETAPAS[self._etapa]

    @property
    def total_centavos(self):
        return sum(item.subtotal_centavos for item in self.itens)

    def avancar(self):
        if self._etapa + 1 == len(ETAPAS):
            raise ValueError("O pedido já foi entregue.")
        self._etapa += 1
        return self.status
