import pytest

from cnj import calcular_digito_verificador, normalizar_cnj


def test_aceita_numero_ja_formatado():
    assert normalizar_cnj("0000004-63.2025.8.26.0001") == "0000004-63.2025.8.26.0001"


def test_aceita_numero_so_com_digitos():
    assert normalizar_cnj("00000046320258260001") == "0000004-63.2025.8.26.0001"


def test_ignora_espacos_nas_pontas():
    assert (
        normalizar_cnj("  0000004-63.2025.8.26.0001    ") == "0000004-63.2025.8.26.0001"
    )


def test_recusa_numero_com_digito_a_mais():
    with pytest.raises(ValueError):
        normalizar_cnj("0000004-63.2025.8.26.00011")


def test_recusa_numero_com_digito_a_menos():
    with pytest.raises(ValueError):
        normalizar_cnj("0000004-63.2025.8.26.000")


def test_recusa_numero_com_letra():
    with pytest.raises(ValueError):
        normalizar_cnj("0000004-63.2025.8.26.000A")


def test_recusa_texto_sem_numero():
    with pytest.raises(ValueError):
        normalizar_cnj("abc")


def test_recusa_digito_verificador_errado():
    with pytest.raises(ValueError):
        normalizar_cnj("0000004-64.2025.8.26.0001")


def test_calcula_digito_do_processo_1():
    assert calcular_digito_verificador("0000001-11.2025.8.26.0001") == 11


def test_calcula_digito_do_processo_2():
    assert calcular_digito_verificador("0000002-93.2025.8.26.0001") == 93


def test_calcula_digito_do_processo_3():
    assert calcular_digito_verificador("0000003-78.2025.8.26.0001") == 78


def test_calcula_digito_do_processo_4():
    assert calcular_digito_verificador("0000004-63.2025.8.26.0001") == 63
