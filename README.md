# Mesa de Ayuda IA — Patito S.A. (Departamento de TI)

Prototipo de mesa de ayuda con agentes especializados construidos con LangChain
y Google Gemini, para el Departamento de TI de Patito S.A. Proyecto final del
Semillero de Inteligencia Artificial. Es un prototipo funcional, no una solución
productiva.

## Arquitectura

- **Agente Orquestador**: clasifica la intención del usuario (infraestructura, seguridad,
  incidentes, acción, imagen) usando salida estructurada de Gemini, y enruta la consulta
  a uno o varios agentes especializados.
- **3 Agentes de lectura (RAG)**: cada uno con su propio vector store (Chroma) generado
  con embeddings de Gemini a partir de su documento fuente.
  - Agente de Infraestructura y Servicios
  - Agente de Seguridad y Accesos
  - Agente de Gestión de Incidentes
- **Agente de Acción**: registra tickets en `registro_tickets.txt`, validando datos
  obligatorios y pidiendo confirmación explícita antes de escribir.

Ver más detalle en [`docs_arquitectura/arquitectura.md`](docs_arquitectura/arquitectura.md).

## Requisitos previos

- Python 3.10 o superior
- Una API key de Google Gemini: https://aistudio.google.com/apikey

## Instalación

```bash
git clone https://github.com/miguelalf912-dev/patito-ia-ti.git
cd patito-ia-ti
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Configurar la API Key

1. Copia el archivo de ejemplo:
```bash
copy .env.example .env
```
GOOGLE_API_KEY=tu_key_real_aqui
