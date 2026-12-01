from embalagem import calcular_embalagem


def test_pedido_sem_itens():
    assert calcular_embalagem(0) == 2.5, "0 itens: só a parte fixa, 2.50"

def test_pedido_com_tres_itens():
    assert calcular_embalagem(3) == 4.0, "3 itens: 2.50 fixos mais 3 x 0.50 dá 4.00"


def test_pedido_com_quatro_itens():
    assert calcular_embalagem(4) == 4.5, "4 itens: 2.50 fixos mais 4 x 0.50 dá 4.50"
