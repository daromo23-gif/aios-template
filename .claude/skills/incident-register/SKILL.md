---
name: incident-register
description: Registra una incidencia desde el mensaje del usuario (texto o voz transcrita). Extrae los datos clave, crea la fila en data/incidencias.csv, actúa en Calendar y Gmail, y confirma. Trigger phrases: "registra esto", "apunta esto", "incidencia", "urgencia", "avisa de", "que alguien se ocupe de", cualquier mensaje que describa un problema operativo en un cliente o ubicación.
---

## Qué hace este skill

Convierte un mensaje — una nota de voz transcrita, un texto rápido, un reenvío de WhatsApp — en una incidencia estructurada. Sin abrir ninguna app ni rellenar ningún formulario.

El caso de uso central: vas conduciendo, te llama un cliente, mandas un audio: *"Incidencia urgente en [comunidad], que lo gestione [responsable]."* En 10 segundos:
- La incidencia está en `data/incidencias.csv`
- Hay un evento en **Google Calendar** con el deadline del SLA
- Hay un borrador en **Gmail** para el cliente (si aplica)

## Sistemas que activa este skill

| Sistema | Qué hace | Cuándo |
|---|---|---|
| `data/incidencias.csv` | Escribe fila de respaldo local | Siempre |
| Google Calendar | Crea evento de seguimiento con deadline = SLA | Si SLA ≤ 24h o facturable=si |
| Gmail | Redacta borrador para el cliente | Si se solicita o incidencia crítica |
| Telegram | Envía confirmación | Siempre |

## Flujo de ejecución

### Paso 1: Parsear el mensaje

| Campo | Qué buscar |
|---|---|
| `descripcion` | Qué pasó + dónde |
| `delegacion` | Ciudad o zona mencionada. Si no se especifica, preguntar. |
| `urgencia` | Keywords urgentes: "urgente", "agua", "inundación", "olor", "residuos", "emergencia" → SLA 24h. Sin keywords → SLA 48h |
| `facturable` | Keywords facturables: "extra", "abrillantado", "cristales", "fin de obra", "residuos especiales" → "si". Quejas, reclamaciones → "no" |
| `responsable` | Si se menciona nombre → úsalo. Si es trabajo de campo sin asignar → "Sin asignar" |

### Paso 2: Mostrar resumen para confirmación

```
Registro listo:
{fecha} | {descripcion} | {delegacion} | {responsable} | SLA {sla_horas}h | Facturable: {facturable}

¿Confirmo? (s/n — o corrígeme algo)
```

### Paso 3: Escribir en CSV y actuar en sistemas

Tras confirmación:
1. Añade fila a `data/incidencias.csv`
2. Crea evento en Google Calendar: `Seguimiento {cliente} (SLA {n}h)` — color rojo si urgente
3. Redacta borrador en Gmail si es incidencia crítica
4. Confirma al usuario

### Paso 4: Confirmar

```
Registrado. {cliente} — {tipo}. SLA {n}h. {responsable}.
Calendar: seguimiento el {fecha} a las 9:00h
Extras del mes con esto: {n} pendientes.
```

## Reglas críticas

1. **Siempre confirmar antes de escribir.** El usuario puede haberse expresado por encima.
2. **Si falta la delegación y no se puede inferir, preguntar.** Es el único campo donde preguntar > adivinar.
3. **No duplicar.** Revisar si ya existe una incidencia similar del mismo día. Si existe, preguntar.
4. **El AIOS nunca envía emails sin confirmación explícita.** Solo crea borradores.
