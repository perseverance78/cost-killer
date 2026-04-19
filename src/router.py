"""
Router inteligente: clasifica queries por complejidad y decide modelo optimo.

Estrategia:
- Queries simples (saludos, preguntas factuales cortas) -> modelo cheap
- Queries medias (explicaciones, resumenes) -> modelo mid
- Queries complejas (razonamiento, codigo, analisis profundo) -> modelo premium
"""

import re
from dataclasses import dataclass
from enum import Enum


class Complexity(Enum):
    SIMPLE = "simple"
    MEDIUM = "medium"
    COMPLEX = "complex"


@dataclass
class RoutingDecision:
    complexity: Complexity
    model: str
    reason: str


# Patrones para deteccion rapida (heuristica, sin llamar a otro LLM)
SIMPLE_PATTERNS = [
    r"^(hola|hi|hello|buenos dias|buenas)",
    r"^(gracias|thanks|ok|perfecto)",
    r"^(si|no|yes|no)\b",
    r"^\?+$",
]

COMPLEX_KEYWORDS = [
    "analiza", "compara", "explica paso a paso", "codigo", "code",
    "debug", "arquitectura", "disena", "design", "estrategia",
    "razonamiento", "demostrar", "prueba matematica",
]


class SmartRouter:
    """
    Router que decide el modelo mas barato capaz de resolver la query.

    Config por defecto usa modelos de Anthropic y OpenAI cheap/mid.
    Ajustable segun lo que tengas disponible.
    """

    def __init__(
        self,
        cheap_model: str = "claude-haiku-4-5-20251001",
        mid_model: str = "claude-sonnet-4-6",
        premium_model: str = "claude-opus-4-7",
        complex_token_threshold: int = 300,
    ):
        self.cheap_model = cheap_model
        self.mid_model = mid_model
        self.premium_model = premium_model
        self.complex_token_threshold = complex_token_threshold

    def route(self, query: str) -> RoutingDecision:
        """Decide que modelo usar segun la query."""
        query_lower = query.lower().strip()
        tokens_estimado = len(query.split())

        # Regla 1: patrones simples -> cheap
        for pattern in SIMPLE_PATTERNS:
            if re.match(pattern, query_lower):
                return RoutingDecision(
                    complexity=Complexity.SIMPLE,
                    model=self.cheap_model,
                    reason="Patron conversacional simple detectado",
                )

        # Regla 2: keywords de complejidad -> premium
        for keyword in COMPLEX_KEYWORDS:
            if keyword in query_lower:
                return RoutingDecision(
                    complexity=Complexity.COMPLEX,
                    model=self.premium_model,
                    reason=f"Keyword complejo: '{keyword}'",
                )

        # Regla 3: queries muy largas -> premium
        if tokens_estimado > self.complex_token_threshold:
            return RoutingDecision(
                complexity=Complexity.COMPLEX,
                model=self.premium_model,
                reason=f"Query larga ({tokens_estimado} tokens)",
            )

        # Regla 4: queries cortas sin keywords especiales -> cheap
        if tokens_estimado < 15:
            return RoutingDecision(
                complexity=Complexity.SIMPLE,
                model=self.cheap_model,
                reason="Query corta y sin indicadores de complejidad",
            )

        # Default: modelo medio
        return RoutingDecision(
            complexity=Complexity.MEDIUM,
            model=self.mid_model,
            reason="Complejidad media por defecto",
        )
