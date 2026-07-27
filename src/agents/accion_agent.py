"""Agente de Acción: registra tickets en registro_tickets.txt con validación de datos
obligatorios y confirmación explícita antes de escribir."""

import uuid
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

REGISTRO_PATH = "registro_tickets.txt"

CAMPOS_REQUERIDOS = {
    "software": ["software", "version", "motivo", "jefe_aprueba"],
    "incidente": ["sistema_afectado", "descripcion", "prioridad"],
}


class RegistroTicketInput(BaseModel):
    tipo: str = Field(description="Tipo de solicitud: 'software' o 'incidente'")
    software: Optional[str] = None
    version: Optional[str] = None
    motivo: Optional[str] = None
    jefe_aprueba: Optional[str] = None
    sistema_afectado: Optional[str] = None
    descripcion: Optional[str] = None
    prioridad: Optional[str] = None
    confirmado: bool = Field(default=False, description="True solo si el usuario confirmó explícitamente el registro")


@tool("registrar_ticket", args_schema=RegistroTicketInput)
def registrar_ticket(tipo: str, software=None, version=None, motivo=None, jefe_aprueba=None,
                      sistema_afectado=None, descripcion=None, prioridad=None, confirmado=False):
    """Registra un ticket en PatitoDesk (archivo local registro_tickets.txt). Antes de registrar,
    valida que estén todos los datos obligatorios según el tipo de solicitud (software o incidente).
    Si falta algún dato, indica cuáles faltan y NO registra. Si todos los datos están, pide
    confirmación explícita (confirmado=True) antes de escribir en el archivo."""

    if tipo not in CAMPOS_REQUERIDOS:
        return "Error: 'tipo' debe ser 'software' o 'incidente'."

    valores = {
        "software": software, "version": version, "motivo": motivo, "jefe_aprueba": jefe_aprueba,
        "sistema_afectado": sistema_afectado, "descripcion": descripcion, "prioridad": prioridad,
    }
    faltantes = [campo for campo in CAMPOS_REQUERIDOS[tipo] if not valores.get(campo)]

    if faltantes:
        return f"Faltan datos obligatorios para registrar el ticket de tipo '{tipo}': {', '.join(faltantes)}. Por favor proporciónalos."

    if not confirmado:
        resumen = ", ".join(f"{k}={v}" for k, v in valores.items() if v)
        return (f"Datos completos. Vista previa del ticket ({tipo}): {resumen}. "
                f"¿Confirmas el registro? Si es así, vuelve a llamar a la herramienta con confirmado=True.")

    ticket_id = str(uuid.uuid4())[:8]
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = f"[{ticket_id}] {timestamp} | tipo={tipo} | " + \
            " | ".join(f"{k}={v}" for k, v in valores.items() if v) + "\n"

    with open(REGISTRO_PATH, "a", encoding="utf-8") as f:
        f.write(linea)

    return f"Ticket registrado correctamente. ID: {ticket_id}, fecha: {timestamp}."


def build_accion_agent():
    llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0)
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Eres el Agente de Acción de PatitoDesk. Tu única función es registrar tickets "
                   "usando la herramienta registrar_ticket. Nunca inventes datos: si el usuario no "
                   "los da, pídelos explícitamente. Nunca registres sin confirmación explícita del usuario."),
        ("human", "{input}"),
        MessagesPlaceholder("agent_scratchpad"),
    ])
    agent = create_tool_calling_agent(llm, [registrar_ticket], prompt)
    return AgentExecutor(agent=agent, tools=[registrar_ticket], verbose=False)