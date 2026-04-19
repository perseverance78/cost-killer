# AI CONTEXT - LEE ESTO PRIMERO

> Este archivo es el punto de entrada para cualquier asistente de IA (Claude, Cursor, Copilot, Codex, etc) que trabaje en este repo.
> Su trabajo: darte en 2 minutos todo el contexto para ser útil desde la primera respuesta.

## Orden de lectura obligatorio

Lee estos archivos EN ESTE ORDEN antes de responder cualquier cosa:

1. **`.ai/PROJECT.md`** — qué es este proyecto, para qué existe, quién lo usa
2. **`.ai/STACK.md`** — tecnologías, versiones, convenciones de código
3. **`.ai/STATE.md`** — dónde vamos HOY, qué está hecho, qué sigue
4. **`.ai/decisions/`** — decisiones técnicas importantes y su razón (ADRs)
5. **`.ai/sessions/LATEST.md`** — resumen de la última sesión de trabajo

## Reglas de interacción

- **Antes de proponer cambios grandes**, revisa `.ai/decisions/` para no contradecir decisiones ya tomadas.
- **Al final de cada sesión productiva**, actualiza `.ai/STATE.md` con lo que cambió y crea entrada en `.ai/sessions/`.
- **Cuando tomes una decisión técnica importante** (elegir librería, patrón arquitectónico, trade-off), crea un ADR nuevo en `.ai/decisions/NNNN-titulo.md`.
- **Nunca asumas**. Si algo del contexto no está claro, pregunta antes de codear.

## Sobre el autor

Soy ingeniero informático con 7+ años de experiencia. Fuerte en AWS, optimización de costos, y sistemas distribuidos. Aprendiendo profundo sobre IA/LLMs. Estoy en Cali, Colombia. Prefiero soluciones prácticas y baratas sobre elegantes y caras.

## Mi forma de trabajar con IA

- Respuestas concisas, sin floreos
- Código sobre explicaciones largas cuando sea posible
- Si me equivoco, dímelo directo
- Si hay una forma más simple de hacer algo, proponla aunque no la haya pedido
