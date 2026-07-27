"""Agente Multimodal de Imagen: analiza capturas de error, diagramas de red o fotos de
equipos usando la capacidad de visión de Gemini."""

import base64
from langchain_google_genai import ChatGoogleGenerativeAI

llm_vision = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0)


def agente_multimodal_imagen(image_path: str, pregunta: str) -> str:
    with open(image_path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode("utf-8")

    mensaje = [
        {"type": "text", "text":
         "Eres el Agente Multimodal de TI de Patito S.A. Analiza la imagen adjunta "
         "(puede ser una captura de error, un diagrama de red o una foto de equipo) y responde "
         f"la siguiente pregunta del usuario: {pregunta}. "
         "Si el análisis sugiere un incidente, indica qué información sería necesaria para "
         "clasificarlo (esto se validará luego con la base de conocimiento de incidentes)."},
        {"type": "image_url", "image_url": f"data:image/png;base64,{image_data}"},
    ]
    respuesta = llm_vision.invoke([{"role": "user", "content": mensaje}])
    return respuesta.content