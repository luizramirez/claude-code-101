import pytest

from descuento import aplicar_descuento


def test_diez_por_ciento_sobre_200():
    assert aplicar_descuento(200, 10) == 180


def test_cero_por_ciento_no_cambia_el_precio():
    assert aplicar_descuento(50, 0) == 50


def test_cien_por_ciento_deja_precio_en_cero():
    assert aplicar_descuento(80, 100) == 0


def test_porcentaje_mayor_a_cien_falla():
    with pytest.raises(ValueError):
        aplicar_descuento(100, 150)


def test_porcentaje_negativo_falla():
    with pytest.raises(ValueError):
        aplicar_descuento(100, -5)
