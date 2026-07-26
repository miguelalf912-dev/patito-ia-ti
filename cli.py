"""Interfaz de línea de comandos para la mesa de ayuda IA de Patito S.A.
Ejecutar: python cli.py"""

import sys
sys.path.append("src")

from dotenv import load_dotenv
load_dotenv()

from orquestador import orquestador

def main():
    print("=== Mesa de Ayuda IA - Patito S.A. (TI) ===")
    print("Escribe tu pregunta (o 'salir' para terminar).")
    print("Para incluir una imagen, escribe: imagen:<ruta> <tu pregunta>\n")

    while True:
        entrada = input("Tú: ").strip()
        if entrada.lower() in ("salir", "exit", "quit"):
            break

        image_path = None
        pregunta = entrada
        if entrada.startswith("imagen:"):
            partes = entrada[len("imagen:"):].split(" ", 1)
            image_path = partes[0]
            pregunta = partes[1] if len(partes) > 1 else ""

        resultado = orquestador(pregunta, image_path=image_path)
        print(f"\nRespuesta: {resultado['respuesta']}")
        print(f"Agentes participantes: {resultado['agentes_participantes']}")
        print(f"Fuentes: {resultado['fuentes']}\n")

if __name__ == "__main__":
    main()