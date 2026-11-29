import re


def normalizar_cnj(numero_cnj: str) -> str:
    numero = numero_cnj.strip()
    if re.fullmatch(r"\d{20}", numero):
        # 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19
        # 0 0 0 0 0 0 1 1 1 2 0  2  5  8  2  6  0  0  0  1
        numero = f"{numero[0:7]}-{numero[7:9]}.{numero[9:13]}.{numero[13]}.{numero[14:16]}.{numero[16:20]}"
    if not re.fullmatch(r"\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}", numero):
        raise ValueError(
            "Número CNJ em formato inválido. Use NNNNNNN-DD.AAAA.J.TR.OOOO ou os 20 dígitos."
        )
    return numero
