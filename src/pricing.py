"""
Precios por millon de tokens (input / output) en USD.
Actualizar segun cambios de proveedores.
"""

MODEL_PRICING = {
    # Anthropic
    "claude-haiku-4-5-20251001": {"input": 1.00, "output": 5.00, "tier": "cheap"},
    "claude-sonnet-4-6": {"input": 3.00, "output": 15.00, "tier": "mid"},
    "claude-opus-4-7": {"input": 15.00, "output": 75.00, "tier": "premium"},

    # OpenAI
    "gpt-4o-mini": {"input": 0.15, "output": 0.60, "tier": "cheap"},
    "gpt-4o": {"input": 2.50, "output": 10.00, "tier": "mid"},
    "gpt-4-turbo": {"input": 10.00, "output": 30.00, "tier": "premium"},

    # Open source via Bedrock / self-hosted (estimados)
    "llama-3.1-8b": {"input": 0.20, "output": 0.20, "tier": "cheap"},
    "llama-3.1-70b": {"input": 0.90, "output": 0.90, "tier": "mid"},
}


def calculate_cost(model: str, input_tokens: int, output_tokens: int) -> float:
    """Calcula el costo de una llamada en USD."""
    if model not in MODEL_PRICING:
        return 0.0
    p = MODEL_PRICING[model]
    return (input_tokens * p["input"] + output_tokens * p["output"]) / 1_000_000
