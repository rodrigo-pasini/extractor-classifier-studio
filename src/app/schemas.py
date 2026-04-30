from typing import Literal

from pydantic import BaseModel, Field


class ExtractRequest(BaseModel):
    """Entrada do endpoint /extract.

    Esta primeira versão aceita texto puro. Imagem e arquivo viram features futuras
    fora do escopo do MVP da semana 1.
    """

    text: str = Field(
        min_length=1,
        max_length=8000,
        description="Texto bruto a ser classificado e ter entidades extraídas.",
    )


class ExtractResponse(BaseModel):
    """Saída estruturada do endpoint /extract.

    Os enums foram escolhidos com base em casos de uso de tickets de suporte.
    Decisão de usar Literal (e não Enum): segue convenção do Instructor cookbook,
    registrada nos trade-offs da nota
    alunos/rodrigo-pasini/notas/prompting/openai-prompting.md.
    """

    categoria: Literal["rede", "infra", "app", "outro"]
    severidade: Literal["baixa", "media", "alta", "critica"]
    entidades: list[str] = Field(default_factory=list)
