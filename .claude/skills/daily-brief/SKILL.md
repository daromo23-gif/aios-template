---
name: daily-brief
description: Genera el resumen diario del estado del negocio. Incidencias abiertas, alertas de SLA vencido, extras sin facturar y acción prioritaria del día. Trigger phrases: "dame el brief", "cómo está el negocio", "qué hay hoy", "resumen del día", "estado general".
---

## Qué hace este skill

Genera un brief diario compacto del estado del negocio. Diseñado para leerse en el móvil en 30 segundos — antes de abrir el email, antes de llamar a nadie.

Se ejecuta automáticamente cada mañana vía `scripts/daily_brief.py` o bajo demanda cuando el usuario lo pide.

## Fuente de datos

`data/incidencias.csv` — todas las incidencias activas y cerradas del mes.

## Flujo de ejecución

### Paso 1: Cargar y clasificar incidencias

- **Abiertas:** `estado` ≠ "cerrada"
- **Vencidas:** `estado="pendiente"` Y antigüedad en horas > `sla_horas`
- **Extras sin facturar:** `facturable="si"` Y `facturado="no"`
- **Extras cerrados sin facturar:** extras + `estado="cerrada"` (dinero en riesgo inmediato)

### Paso 2: Determinar nivel de alerta

| Situación | Nivel |
|---|---|
| Vencidas > 0 | ALERTA — requiere acción hoy |
| Extras cerrados sin facturar > 3 días | ALERTA — dinero en riesgo |
| Solo abiertas sin vencer | Seguimiento normal |
| Todo cerrado y facturado | Todo al día |

### Paso 3: Redactar el brief

Formato compacto para móvil:

```
BRIEF [EMPRESA] — {fecha}

[nivel de alerta o "Sin alertas críticas."]

ESTADO GENERAL
Incidencias abiertas: {n} ({n} Ciudad A / {n} Ciudad B)
Vencidas (>SLA): {n}
Extras sin facturar: {n}

INCIDENCIAS ABIERTAS
{fecha} | {descripcion} | {responsable} | {estado} | {días}d [> si vencida]
[máximo 5. Si hay más: "...y {n} más. Ver CSV completo."]

EXTRAS SIN FACTURAR
{fecha} | {descripcion} | {delegacion}
Estimado: {min}EUR - {max}EUR

ACCIÓN PRIORITARIA HOY
{una línea: qué hay que hacer y quién}
```

### Paso 4: Output

Muestra el brief en el chat. Si se ejecuta desde `daily_brief.py`, también lo envía a Telegram.

## Reglas críticas

1. **Máximo una pantalla de móvil.** Si hay mucho, prioriza alertas y acción.
2. **Acción prioritaria siempre al final.** Una sola línea. Qué + quién.
3. **Sin datos inventados.** Si el CSV está vacío, decirlo: "Sin incidencias registradas. ¿Está actualizado el archivo?"
4. **Estimación de importes por servicio:** abrillantado 80-150€, cristales 120-300€, fin de obra 150-400€, residuos/emergencias 60-100€, mantenimiento menor 30-60€.
