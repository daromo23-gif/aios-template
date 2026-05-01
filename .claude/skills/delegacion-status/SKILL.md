---
name: delegacion-status
description: Estado completo de una delegación o zona bajo demanda. Para gestionar desde el móvil sin tener que llamar a nadie. Trigger phrases: "cómo está [ciudad/zona]", "qué pasa en [delegación]", "estado de [zona]", "dame [delegación]", "cómo va la delegación".
---

## Qué hace este skill

Foto completa de una delegación en segundos: incidencias abiertas, extras pendientes, alertas activas y si hay algo que necesita acción inmediata. Diseñado para gestionar desde cualquier lugar sin llamar a nadie.

## Configuración

Adapta este skill a tu negocio:
- Cambia `[DELEGACION]` por el nombre real de tu zona o ciudad secundaria
- Si tienes más de una delegación, puedes duplicar este skill

## Fuente de datos

`data/incidencias.csv` — filtra por `delegacion="[DELEGACION]"`.

## Flujo de ejecución

### Paso 1: Filtrar y clasificar

- **Abiertas:** `estado` ≠ "cerrada"
- **Vencidas:** `estado="pendiente"` Y antigüedad > `sla_horas`
- **Sin asignar:** abiertas con `responsable="Sin asignar"`
- **Extras sin facturar:** `facturable="si"` Y `facturado="no"`
- **Cerradas del mes:** `estado="cerrada"` (muestra trabajo completado)

### Paso 2: Nivel de alerta

| Situación | Nivel |
|---|---|
| Vencidas > 0 | ATENCION INMEDIATA |
| Sin asignar con SLA < 24h | ATENCION INMEDIATA |
| Abiertas > 3 sin vencidas | Seguimiento activo |
| Todo al día | Bajo control |

### Paso 3: Redactar el estado

```
[DELEGACION] — {fecha}

ESTADO: {nivel}

ABIERTAS: {n} | VENCIDAS: {n} | EXTRAS: {n}

INCIDENCIAS ACTIVAS
{fecha} | {descripcion} | {responsable} | {estado} | {días}d
[máximo 5. Si hay más: "...y {n} más."]

[si hay vencidas:]
VENCIDAS — REQUIEREN ACCIÓN
{descripcion} — {días}d de retraso

[si hay extras:]
EXTRAS SIN FACTURAR: {n} trabajos (~{min}€–{max}€)

[si todo bien:]
Sin alertas. {n} trabajos cerrados este mes.

¿NECESITAS ACTUAR?
{una línea: sí/no + qué + quién}
```

### Paso 4: Ofrecer mensaje al responsable

Si hay alertas críticas, preguntar:
*"¿Quieres que redacte un mensaje para [responsable de la delegación]?"*

## Reglas críticas

1. **Sin llamar a nadie.** Este skill existe para eso. La respuesta debe ser completa.
2. **Nivel de alerta visible desde el primer vistazo.**
3. **"¿Necesitas actuar?" siempre al final.** Una línea. Sí o no. Si sí, qué exactamente.
4. **Sin datos de la delegación en el CSV → avisar:** "Sin incidencias registradas para [delegación]. ¿Está actualizado el archivo?"
