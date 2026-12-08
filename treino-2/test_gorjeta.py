from gorjeta import calcular_gorjeta


def test_gorjeta_de_cinquenta():
    assert calcular_gorjeta(50.0) == 5.0, "10% de 50.00 é 5.00"


def test_pedido_zerado():
    assert calcular_gorjeta(0.0) == 0.0, "10% de 0.00 é 0.00"


def test_gorjeta_de_trinta_e_cinco():
    assert calcular_gorjeta(35.0) == 3.5, "10% de 35.00 é 3.50"
    