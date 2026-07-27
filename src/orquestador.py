"""Agente Orquestador: clasifica la intención del usuario, enruta a los agentes
especializados correspondientes y consolida la respuesta final con trazabilidad."""

from typing import List, Literal
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI

from agents.rag_agent import build_rag_agent, llm
from agents.accion_agent import build_accion_agent
from agents.vision_agent import agente_multimodal_imagen

DOCS_MAP = {
    "infraestructura": "docs/01_Catalogo_Servicios_TI.txt",
    "seguridad": "docs/02_Politicas_Seguridad_Accesos.txt",
    "incidentes": "docs/03_Gestion_Incidentes_SLA.txt",
}

TOOL_DESCRIPTIONS = {
    "infraestructura": "Busca información sobre catálogo de servicios de TI, solicitudes de "
        "hardware/software, canal de solicitudes (PatitoDesk) y horarios de atención.",
    "seguridad": "Busca información sobre políticas de contraseñas, MFA, gestión de accesos, "
        "manejo de credenciales, clasificación de la información y VPN.",
    "incidentes": "Busca información sobre definición de incidentes, cómo reportarlos, "
        "clasificación de prioridad (P1-P4), tiempos de SLA y escalamiento.",
}

AGENTES_LECTURA = {
    nombre: build_rag_agent(f"agente_{nombre}", path, nombre, TOOL_DESCRIPTIONS[nombre])
    for nombre, path in DOCS_MAP.items()
}

agente_accion = build_accion_agent()


class Clasificacion(BaseModel):
    categorias: List[Literal["infraestructura", "seguridad", "incidentes", "accion", "imagen"]] = Field(
        description="Una o varias categorías relevantes para responder la consulta del usuario"
    )
    requiere_imagen: bool = Field(description="True si la consulta menciona/adjunta una imagen a analizar")
    requiere_accion: bool = Field(description="True si el usuario pide registrar/crear un ticket")


llm_router = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0)
clasificador = llm_router.with_structured_output(Clasificacion)


def _extraer_texto(contenido) -> str:
    """Normaliza el .content de la respuesta del LLM a texto plano,
    ya que a veces viene como string y a veces como lista de bloques."""
    if isinstance(contenido, list):
        return "".join(
            bloque.get("text", "") for bloque in contenido if isinstance(bloque, dict)
        )
    return contenido


def orquestador(pregunta: str, image_path: str = None) -> dict:
    clasif = clasificador.invoke(
        f"Clasifica la siguiente consulta de un usuario de TI de Patito S.A. en una o varias "
        f"categorías (infraestructura, seguridad, incidentes, accion, imagen). "
        f"'accion' aplica si pide registrar/crear un ticket. 'imagen' aplica si menciona una imagen adjunta. "
        f"Consulta: {pregunta}"
    )

    respuestas_parciales = []
    agentes_participantes = []
    fuentes = set()

    for cat in clasif.categorias:
        if cat in AGENTES_LECTURA:
            resultado = AGENTES_LECTURA[cat].invoke({"input": pregunta})
            respuestas_parciales.append(f"[{cat}] {resultado['output']}")
            agentes_participantes.append(cat)
            fuentes.add(DOCS_MAP[cat])

    if clasif.requiere_imagen and image_path:
        resultado_imagen = agente_multimodal_imagen(image_path, pregunta)
        respuestas_parciales.append(f"[imagen] {resultado_imagen}")
        agentes_participantes.append("multimodal_imagen")

    if clasif.requiere_accion:
        resultado_accion = agente_accion.invoke({"input": pregunta})
        respuestas_parciales.append(f"[accion] {resultado_accion['output']}")
        agentes_participantes.append("agente_accion")

    if not respuestas_parciales:
        return {
            "respuesta": "No encontré información suficiente en la base documental proporcionada.",
            "agentes_participantes": [],
            "fuentes": [],
        }

    consolidacion_prompt = (
        "Consolida las siguientes respuestas parciales de distintos agentes especializados en "
        "una única respuesta clara y coherente para el usuario, sin repetir información:\n\n"
        + "\n\n".join(respuestas_parciales)
    )
    respuesta_final = _extraer_texto(llm.invoke(consolidacion_prompt).content)

    return {
        "respuesta": respuesta_final,
        "agentes_participantes": agentes_participantes,
        "fuentes": list(fuentes),
    }