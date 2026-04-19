"""Tests basicos del router y pricing. Ejecutar con: pytest tests/"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.router import SmartRouter, Complexity
from src.pricing import calculate_cost


def test_router_detects_simple():
    router = SmartRouter()
    decision = router.route("Hola")
    assert decision.complexity == Complexity.SIMPLE


def test_router_detects_complex():
    router = SmartRouter()
    decision = router.route("Analiza paso a paso esta arquitectura distribuida")
    assert decision.complexity == Complexity.COMPLEX


def test_router_detects_code_keyword():
    router = SmartRouter()
    decision = router.route("Puedes hacer debug de este codigo?")
    assert decision.complexity == Complexity.COMPLEX


def test_pricing_calculates():
    cost = calculate_cost("gpt-4-turbo", 1000, 500)
    # 1000 * 10 / 1M + 500 * 30 / 1M = 0.01 + 0.015 = 0.025
    assert abs(cost - 0.025) < 0.0001


def test_haiku_is_cheaper_than_opus():
    haiku = calculate_cost("claude-haiku-4-5-20251001", 1000, 1000)
    opus = calculate_cost("claude-opus-4-7", 1000, 1000)
    assert haiku < opus
