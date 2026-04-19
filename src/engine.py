"""
Motor principal de Cost Killer.

Orquesta: Router -> Cache -> LLM -> Metricas.
"""

import os
import time
from dataclasses import dataclass, field
from typing import Optional

from anthropic import Anthropic
from openai import OpenAI

from .cache import SemanticCache
from .pricing import calculate_cost
from .router import SmartRouter, RoutingDecision


@dataclass
class CallResult:
    query: str
    response: str
    model_used: str
    cost_usd: float
    latency_ms: float
    cached: bool
    routing_decision: Optional[RoutingDecision] = None


@dataclass
class SessionMetrics:
    calls: list[CallResult] = field(default_factory=list)

    @property
    def total_cost(self) -> float:
        return sum(c.cost_usd for c in self.calls)

    @property
    def cache_hit_rate(self) -> float:
        if not self.calls:
            return 0.0
        return sum(1 for c in self.calls if c.cached) / len(self.calls)

    @property
    def baseline_cost_gpt4(self) -> float:
        """Costo estimado si TODO se hubiera ido a GPT-4 turbo."""
        estimated = 0.0
        for c in self.calls:
            # estimacion conservadora: 200 tokens input + 300 output promedio
            estimated += calculate_cost("gpt-4-turbo", 200, 300)
        return estimated

    @property
    def savings_percentage(self) -> float:
        baseline = self.baseline_cost_gpt4
        if baseline == 0:
            return 0.0
        return (1 - self.total_cost / baseline) * 100


class CostKillerEngine:
    """
    Motor principal. Recibe queries, las rutea, cachea y responde.
    """

    def __init__(
        self,
        router: Optional[SmartRouter] = None,
        cache: Optional[SemanticCache] = None,
        enable_cache: bool = True,
    ):
        self.router = router or SmartRouter()
        self.cache = cache if enable_cache else None
        self.metrics = SessionMetrics()

        # Clientes LLM
        self.anthropic = Anthropic() if os.getenv("ANTHROPIC_API_KEY") else None
        self.openai = OpenAI() if os.getenv("OPENAI_API_KEY") else None

    def query(self, user_query: str, system_prompt: str = "") -> CallResult:
        """Procesa una query de usuario y retorna la respuesta + metricas."""
        start = time.time()

        # 1. Cache lookup
        if self.cache:
            cached_response = self.cache.get(user_query)
            if cached_response:
                result = CallResult(
                    query=user_query,
                    response=cached_response,
                    model_used="cache",
                    cost_usd=0.0,
                    latency_ms=(time.time() - start) * 1000,
                    cached=True,
                )
                self.metrics.calls.append(result)
                return result

        # 2. Routing
        decision = self.router.route(user_query)

        # 3. LLM call
        response_text, input_tokens, output_tokens = self._call_llm(
            decision.model, user_query, system_prompt
        )

        cost = calculate_cost(decision.model, input_tokens, output_tokens)

        # 4. Guardar en cache
        if self.cache:
            self.cache.put(user_query, response_text)

        result = CallResult(
            query=user_query,
            response=response_text,
            model_used=decision.model,
            cost_usd=cost,
            latency_ms=(time.time() - start) * 1000,
            cached=False,
            routing_decision=decision,
        )
        self.metrics.calls.append(result)
        return result

    def _call_llm(self, model: str, query: str, system: str) -> tuple[str, int, int]:
        """Llama al LLM correcto segun el nombre del modelo."""
        if model.startswith("claude") and self.anthropic:
            msg = self.anthropic.messages.create(
                model=model,
                max_tokens=1024,
                system=system or "Eres un asistente util y conciso.",
                messages=[{"role": "user", "content": query}],
            )
            text = msg.content[0].text
            return text, msg.usage.input_tokens, msg.usage.output_tokens

        elif model.startswith("gpt") and self.openai:
            msg = self.openai.chat.completions.create(
                model=model,
                max_tokens=1024,
                messages=[
                    {"role": "system", "content": system or "Eres un asistente util y conciso."},
                    {"role": "user", "content": query},
                ],
            )
            text = msg.choices[0].message.content
            return text, msg.usage.prompt_tokens, msg.usage.completion_tokens

        else:
            # Fallback mock para testing sin API keys
            return f"[MOCK RESPONSE para: {query[:50]}]", 100, 150

    def print_report(self):
        """Imprime reporte de ahorro en consola."""
        from rich.console import Console
        from rich.table import Table

        console = Console()
        table = Table(title="🔪 Cost Killer Report")
        table.add_column("Metrica", style="cyan")
        table.add_column("Valor", style="green")

        table.add_row("Total queries", str(len(self.metrics.calls)))
        table.add_row("Cache hit rate", f"{self.metrics.cache_hit_rate*100:.1f}%")
        table.add_row("Costo real", f"${self.metrics.total_cost:.4f}")
        table.add_row("Costo si todo GPT-4", f"${self.metrics.baseline_cost_gpt4:.4f}")
        table.add_row("AHORRO", f"{self.metrics.savings_percentage:.1f}%")

        console.print(table)
