from cupom import aplicar_cupom


def test_cupom_de_dez_reais():
    assert aplicar_cupom(50.0) == 40.0, "50.00 menos 10.00 de cupom dá 40.00"


def test_pedido_de_vinte_e_cinco():
    assert aplicar_cupom(25.0) == 15.0, "25.00 menos 10.00 de cupom dá 15.00"


def test_pedido_de_doze_e_meio():
    assert aplicar_cupom(12.5) == 2.5, "12.50 menos 10.00 de cupom dá 2.50"