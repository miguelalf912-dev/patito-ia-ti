"""Script reproducible que genera los embeddings e índices vectoriales de cada agente.
Ejecutar desde la raíz del proyecto: python src/ingest.py"""

import sys
sys.path.append("src")

from dotenv import load_dotenv
load_dotenv()

from agents.rag_agent import build_rag_agent

DOCS = {
    "infraestructura": ("docs/01_Catalogo_Servicios_TI.txt", "infraestructura",
        "Busca información sobre catálogo de servicios de TI, solicitudes de "
        "hardware/software, canal de solicitudes (PatitoDesk) y horarios de atención."),
    "seguridad": ("docs/02_Politicas_Seguridad_Accesos.txt", "seguridad",
        "Busca información sobre políticas de contraseñas, MFA, gestión de accesos, "
        "manejo de credenciales, clasificación de la información y VPN."),
    "incidentes": ("docs/03_Gestion_Incidentes_SLA.txt", "incidentes",
        "Busca información sobre definición de incidentes, cómo reportarlos, "
        "clasificación de prioridad (P1-P4), tiempos de SLA y escalamiento."),
}

if __name__ == "__main__":
    for nombre, (path, persist_dir, desc) in DOCS.items():
        print(f"Generando índice vectorial para: {nombre}")
        build_rag_agent(f"agente_{nombre}", path, persist_dir, desc)
    print("Todos los índices vectoriales fueron generados en ./chroma_db/")