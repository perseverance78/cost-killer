# Cómo mantener este sistema de contexto vivo

> Sin mantenimiento, este sistema se convierte en mentiras. Con mantenimiento, es tu superpoder.

## La regla de los 5 minutos al cierre

Al terminar una sesión productiva (>30min), ANTES de cerrar el editor:

1. Actualizar `STATE.md` (2 min)
   - ¿Qué se hizo? Mover del ámbito "En qué estoy trabajando AHORA" a "Qué está hecho"
   - ¿Qué sigue? Actualizar "Próximo paso inmediato"
   - ¿Qué se bloqueó? Agregar a "Bloqueos actuales"

2. Crear entrada en `sessions/` si la sesión fue sustantiva (2 min)
   - Copiar el template (la sesión anterior sirve)
   - Rellenar: qué hicimos, decisiones, pendientes
   - Actualizar `sessions/LATEST.md` para que apunte aquí

3. ¿Tomaste una decisión arquitectónica importante? (1 min)
   - Crear `decisions/NNNN-titulo.md` desde `TEMPLATE.md`
   - NNNN = siguiente número disponible

## Qué califica como "decisión arquitectónica"

Crear ADR cuando:
- Elijes librería/framework (entre alternativas reales)
- Cambias patrón arquitectónico (ej: sincrónico → asincrónico)
- Aceptas un trade-off consciente (ej: sacrificar performance por simplicidad)
- Decides NO hacer algo que pareciera obvio

NO hacer ADR para:
- Bug fixes
- Refactors pequeños
- Cambios de estilo
- Features de producto (eso va en otra parte, ej: issues)

## Cómo empezar cada sesión nueva

1. Abrir Claude/Cursor/lo-que-uses
2. Decirle: "Lee `.ai/README.md` y dame un resumen del estado del proyecto"
3. Verificar que entendió bien
4. Continuar desde "Próximo paso inmediato" de `STATE.md`

## Señales de que el sistema está fallando

- `STATE.md` no se ha actualizado en 1+ semana → se vuelve mentira
- El asistente IA sugiere cosas que contradicen ADRs → no los está leyendo (o están mal escritos)
- Pasas más tiempo mantenindo contexto que codeando → estás sobre-documentando

## Señales de que funciona

- Cambias de modelo (Claude → GPT → Gemini) y todos te entienden igual
- Retomas el proyecto después de 2 semanas y no pierdes tiempo
- La IA propone cosas que respetan decisiones pasadas sin que se las recuerdes
