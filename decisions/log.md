# Registro de decisiones

Registro append-only. Añade entradas aquí cuando tomes decisiones importantes sobre el AIOS o el negocio.

Formato:
```
## [Fecha] — [Título de la decisión]
**Decisión:** Qué decidiste hacer.
**Por qué:** La razón concreta.
**Alternativas descartadas:** Qué más consideraste y por qué no.
```

---

## Ejemplo — [BORRAR ANTES DE USAR]

## 2026-05-01 — Usar Google Sheets como base de datos principal
**Decisión:** Usar Google Sheets como capa de datos intermedia en lugar de conectar directamente el ERP.
**Por qué:** El ERP no tiene API pública. Google Sheets es editable por todo el equipo en tiempo real y el AIOS puede leerlo y escribirlo.
**Alternativas descartadas:** Exportación manual diaria (demasiado lento), base de datos SQL (demasiado complejo para empezar).
