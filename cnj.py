import re


def normalizar_cnj(numero_cnj: str) -> str:
    """Normaliza o número CNJ para o formato padrão.

    Formata o número para NNNNNNN-DD.AAAA.J.TR.OOOO e valida o
    dígito verificador conforme a Resolução CNJ n° 65/2008 (módulo 97).

    Args:
        numero_cnj: número do processo, com ou sem pontuação; espaços nas pontas são ignorados.

    Returns:
        A função devolve o número no formato NNNNNNN-DD.AAAA.J.TR.OOOO.

    Raises:
        ValueError: se o número não seguir o formato do CNJ ou se o dígito verificador for inválido.
    """
    numero = numero_cnj.strip()
    if re.fullmatch(r"\d{20}", numero):
        numero = f"{numero[0:7]}-{numero[7:9]}.{numero[9:13]}.{numero[13]}.{numero[14:16]}.{numero[16:20]}"
    if not re.fullmatch(r"\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}", numero):
        raise ValueError(
            "Número CNJ em formato inválido. Use NNNNNNN-DD.AAAA.J.TR.OOOO ou os 20 dígitos."
        )
    if int(numero[8:10]) != calcular_digito_verificador(numero):
        raise ValueError(
            "Dígito verificador do número CNJ inválido. Confira se o número foi digitado corretamente."
        )
    return numero


def calcular_digito_verificador(numero: str) -> int:
    """Calcula o dígito verificador (módulo 97, Resolução CNJ nº 65/2008).

    Recebe o número CNJ já formatado (NNNNNNN-DD.AAAA.J.TR.OOOO).
    """
    digitos = numero.replace(".", "").replace("-", "")
    numero_sequencial = digitos[0:7]
    ano_ajuizamento = digitos[9:13]
    segmento_judiciario = digitos[13]
    tribunal = digitos[14:16]
    unidade_origem = digitos[16:20]
    base_calculo = (
        numero_sequencial
        + ano_ajuizamento
        + segmento_judiciario
        + tribunal
        + unidade_origem
        + "00"
    )
    resto = int(base_calculo) % 97
    return 98 - resto
