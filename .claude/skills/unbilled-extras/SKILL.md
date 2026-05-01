---
name: unbilled-extras
description: Lista todos los trabajos extra completados que aún no se han facturado. Calcula el importe en riesgo y prepara la lista para el equipo de administración. Trigger phrases: "qué extras hay pendientes", "cuánto sin facturar", "extras del mes", "qué le paso a [nombre admin]", "dinero pendiente".
---

## Qué hace este skill

Detecta ingresos que ya se han ganado pero que todavía no se han cobrado. Filtra trabajos marcados como `facturable=si` y `facturado=no`, los clasifica por urgencia y estima el importe total en riesgo.

## Fuente de datos

`data/incidencias.csv` — filtra `facturable="si"` AND `facturado="no"`.

## Flujo de ejecución

### Paso 1: Filtrar extras sin facturar

Dos grupos:
- **Cerrados sin facturar:** `estado="cerrada"` — dinero listo para cobrar, en riesgo inmediato
- **En curso facturables:** `estado≠"cerrada"` — facturar al cierre

### Paso 2: Estimar importes

| Tipo de trabajo | Rango estimado |
|---|---|
| Abrillantado de suelos | 80€ - 150€ |
| Limpieza de cristales | 120€ - 300€ |
| Fin de obra / post-obra | 150€ - 400€ |
| Residuos especiales / recogida | 60€ - 100€ |
| Bombilla / mantenimiento menor | 30€ - 60€ |
| Otros | 50€ - 150€ |

### Paso 3: Redactar el resumen

```
EXTRAS SIN FACTURAR — {fecha}

COMPLETADOS SIN FACTURAR ({n} trabajos)
Importe estimado: {min}EUR - {max}EUR en riesgo
{fecha} | {descripcion} | {delegacion} | {días}d [> si >3 días]

EN CURSO — FACTURAR AL CIERRE ({n} trabajos)
{fecha} | {descripcion} | {delegacion}

ACCIÓN PARA [NOMBRE ADMIN]
Revisar {n} partes cerrados. El más antiguo lleva {días}d.
Mínimo a recuperar: {min}EUR.
```

### Paso 4: Ofrecer mensaje para administración

Si hay cerrados sin facturar, preguntar:
*"¿Quieres que redacte la lista para [nombre de tu admin]?"*

Si responde sí, redacta un mensaje directo listo para enviar por WhatsApp o email.

## Reglas críticas

1. **Cerrados > en curso en urgencia.** El trabajo cerrado es dinero que ya se puede cobrar hoy.
2. **Si llevan más de 3 días cerrados sin facturar, marcarlos con >.** Es señal de alarma.
3. **Importes son estimaciones, no valores exactos.** Decirlo siempre.
4. **No inventar importes** para servicios no reconocidos — usar rango genérico (50€-150€).
