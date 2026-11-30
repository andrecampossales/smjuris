from decimal import Decimal
from enum import StrEnum

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

from cnj import normalizar_cnj

app = FastAPI()


class StatusProcesso(StrEnum):
    EM_ANDAMENTO = "EM_ANDAMENTO"
    ARQUIVADO = "ARQUIVADO"
    SUSPENSO = "SUSPENSO"
    EXTINTO = "EXTINTO"


class PoloProcessual(StrEnum):
    ATIVO = "ATIVO"
    PASSIVO = "PASSIVO"
    TERCEIRO = "TERCEIRO"


class Processo(BaseModel):
    numero_cnj: str
    vara: str
    status: StatusProcesso
    valor_da_causa: Decimal = Field(ge=0, decimal_places=2)
    escritorio_defende: PoloProcessual

    @field_validator("numero_cnj")
    @classmethod
    def validar_numero_cnj(cls, numero: str) -> str:
        return normalizar_cnj(numero)


processos = [
    {
        "numero_cnj": "0000001-11.2025.8.26.0001",
        "vara": "10ª Cível",
        "status": "ARQUIVADO",
        "valor_da_causa": "10000.00",
        "escritorio_defende": "ATIVO",
    },
    {
        "numero_cnj": "0000002-93.2025.8.26.0001",
        "vara": "10ª Cível",
        "status": "SUSPENSO",
        "valor_da_causa": "50000.00",
        "escritorio_defende": "ATIVO",
    },
    {
        "numero_cnj": "0000003-78.2025.8.26.0001",
        "vara": "10ª Cível",
        "status": "EM_ANDAMENTO",
        "valor_da_causa": "100000.00",
        "escritorio_defende": "ATIVO",
    },
]


def buscar_indice(numero_cnj: str) -> int | None:
    try:
        numero = normalizar_cnj(numero_cnj)
    except ValueError:
        return None
    for indice, processo in enumerate(processos):
        if numero == processo["numero_cnj"]:
            return indice
    return None


@app.get("/")
def saudar():
    return {"mensagem": "API do SMJuris no ar", "versao": "0.1.0"}


@app.get("/processos", response_model=list[Processo])
def listar_processos():
    return processos


@app.get("/processos/{numero_cnj}", response_model=Processo)
def consultar_processo(numero_cnj: str):
    indice = buscar_indice(numero_cnj)

    if indice is None:
        raise HTTPException(status_code=404, detail="Processo não encontrado.")
    return processos[indice]


@app.post("/processos", status_code=201, response_model=Processo)
def cadastrar_processo(processo: Processo):
    indice = buscar_indice(processo.numero_cnj)
    if indice is not None:
        raise HTTPException(status_code=409, detail="Processo já cadastrado.")
    processos.append(processo.model_dump())
    return processo


@app.put("/processos/{numero_cnj}", response_model=Processo)
def atualizar_processo(numero_cnj: str, processo: Processo):
    indice = buscar_indice(numero_cnj)
    if indice is None:
        raise HTTPException(status_code=404, detail="Processo não encontrado.")
    if processo.numero_cnj != processos[indice]["numero_cnj"]:
        raise HTTPException(
            status_code=400, detail="Não é permitido alterar o número CNJ do processo."
        )
    processos[indice] = processo.model_dump()
    return processos[indice]


@app.delete("/processos/{numero_cnj}", status_code=204)
def deletar_processo(numero_cnj: str):
    indice = buscar_indice(numero_cnj)
    if indice is None:
        raise HTTPException(status_code=404, detail="Processo não encontrado.")
    del processos[indice]
