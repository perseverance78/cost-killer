"""
Benchmark de ejemplo: simula un chatbot de atencion al cliente
y demuestra el ahorro de costos.

Uso:
    python examples/run_benchmark.py
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from dotenv import load_dotenv
load_dotenv()

from src import CostKillerEngine


# Queries de ejemplo tipicas de un chatbot de soporte
EXAMPLE_QUERIES = [
    # Simples (deberian ir a modelo cheap)
    "Hola",
    "Gracias",
    "Cual es el horario de atencion?",
    "Como puedo contactar soporte?",
    "Donde esta mi pedido?",

    # Repetidas (deberian pegar cache despues de la primera)
    "Hola",
    "Cual es el horario de atencion?",
    "Cual es su horario de atencion por favor?",  # similar, deberia cachear

    # Medias
    "Puedes explicarme como funciona el sistema de devoluciones?",
    "Que opciones de envio tienen disponibles para Colombia?",

    # Complejas (deberian ir a modelo premium)
    "Analiza paso a paso por que mi pedido #12345 se retraso y dame un plan de accion para evitarlo en el futuro",
    "Explica la arquitectura de su API y cuales son las mejores practicas para integrarla con un sistema legacy",
]


def main():
    print("🔪 Cost Killer - Benchmark Demo")
    print("=" * 60)

    engine = CostKillerEngine()

    for i, query in enumerate(EXAMPLE_QUERIES, 1):
        print(f"\n[{i}/{len(EXAMPLE_QUERIES)}] Query: {query[:60]}...")
        result = engine.query(query)

        if result.cached:
            print(f"  ✓ CACHE HIT - $0 - {result.latency_ms:.0f}ms")
        else:
            decision = result.routing_decision
            print(f"  → {decision.complexity.value.upper()} → {result.model_used}")
            print(f"  💰 ${result.cost_usd:.5f} | ⏱  {result.latency_ms:.0f}ms")
            print(f"  📝 Razon: {decision.reason}")

    print("\n" + "=" * 60)
    engine.print_report()


if __name__ == "__main__":
    main()
