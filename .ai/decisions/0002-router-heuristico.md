# ADR 0002: Router basado en heurísticas, no en LLM

**Fecha**: 2026-04-18
**Estado**: Aceptada
**Decisor**: yo

## Contexto

El router decide a qué modelo enviar cada query. Había dos enfoques:

1. Heurísticas (regex + keywords + longitud)
2. Un LLM pequeño clasificador (ej: Haiku como router)

## Decisión

**Heurísticas primero. LLM classifier como v2 si las heurísticas no rinden.**

## Razones

- **Latencia**: heurísticas son <1ms, LLM classifier sería +200-500ms por query
- **Costo**: heurísticas son gratis; LLM classifier agrega costo a CADA query, incluso las que terminan cacheadas
- **Debuggable**: fácil entender por qué el router decidió X
- **Iteración rápida**: ajustar reglas es cambiar código, no prompts

## Trade-offs aceptados

- Precisión menor (~85% vs ~95% estimado con LLM)
- Requiere mantenimiento manual de patrones
- No generaliza a nuevos idiomas automáticamente

## Cuándo revisar

Cambiar a LLM classifier (o híbrido) cuando:
- El ahorro pierda >5% por decisiones incorrectas de routing
- Múltiples clientes con dominios muy diferentes
- Tengamos datos suficientes para fine-tune un clasificador pequeño propio

## Referencias

- `src/router.py` — implementación actual
