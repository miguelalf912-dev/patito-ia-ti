Usuario (CLI)
     │
     ▼
[ Agente Orquestador ] ── (Clasifica la intención con salida estructurada)
     │
     ├──────────────────┬──────────────────┬──────────────────┬──────────────────┐
     ▼                  ▼                  ▼                  ▼                  ▼
[Agente Infra.]    [Agente Seg.]     [Agente Incid.]    [Agente Acción]    [Agente Multimodal]
     │                  │                  │               (tickets)            (imagen)
     ▼                  ▼                  ▼
[Chroma Vector]    [Chroma Vector]    [Chroma Vector]
 (Catálogo)          (Políticas)        (Incidentes)
     │                  │                  │
     └──────────────────┴──────────────────┘
                        │
                        ▼
            [ Consolidación Final ] ── (Respuesta + Fuentes + Agentes usados)
                        │
                        ▼
               Respuesta al usuario




## Componentes

1. **Agente Orquestador** (`src/orquestador.py`): recibe la pregunta del usuario, la
   clasifica en una o varias categorías usando salida estructurada (Pydantic) sobre
   Gemini, invoca a los agentes correspondientes y consolida la respuesta final.

2. **Agentes de lectura RAG** (`src/agents/rag_agent.py`): tres instancias, una por
   documento (infraestructura, seguridad, incidentes). Cada una: divide su documento
   en fragmentos (chunking), genera embeddings con Gemini, los almacena en su propia
   colección de Chroma, y expone un retriever como herramienta de LangChain.

3. **Agente de Acción** (`src/agents/accion_agent.py`): valida datos obligatorios
   según el tipo de solicitud, pide confirmación explícita, y escribe el registro
   en `registro_tickets.txt` con un ID único y fecha/hora.

4. **Agente Multimodal de Imagen** (`src/agents/vision_agent.py`): analiza imágenes
   (capturas de error, diagramas de red, fotos de equipos) usando la capacidad de
   visión de Gemini.

## Flujo de una consulta

1. El usuario escribe una pregunta en el CLI.
2. El orquestador clasifica la intención.
3. Se invoca cada agente relevante; cada uno consulta únicamente su propia base de
   conocimiento vectorial (nunca mezcla información de otros agentes).
4. Cada agente devuelve una respuesta parcial junto con su fuente documental.
5. El orquestador consolida todas las respuestas parciales en una sola respuesta
   final coherente, e indica qué agentes participaron y qué documentos se usaron.
6. Si ningún agente encuentra información suficiente, el sistema responde
   explícitamente que no la encontró, en vez de inventar una respuesta.