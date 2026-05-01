# AIOS Template — AI Operating System para tu Negocio

Construye un AI Operating System para tu empresa de servicios en menos de una hora.

Este template sigue el framework de las **4 C's**: Context → Connections → Capabilities → Cadence.

---

## Qué incluye este template

```
aios-template/
├── CLAUDE.md                    ← Master prompt: el cerebro del AIOS
├── context/                     ← Quién eres, qué haces, qué prioridades tienes
│   ├── sobre-mi.md
│   ├── sobre-el-negocio.md
│   ├── prioridades.md
│   └── voz.md
├── .claude/skills/              ← Las capacidades del AIOS
│   ├── daily-brief/
│   ├── incident-register/
│   ├── unbilled-extras/
│   └── delegacion-status/
├── data/
│   └── incidencias.csv          ← Base de datos de incidencias (demo)
├── scripts/
│   └── daily_brief.py           ← Brief automático vía Telegram
├── connections.md               ← Registro de sistemas conectados
├── .env.example                 ← Variables de entorno (copia a .env)
└── decisions/
    └── log.md                   ← Registro de decisiones
```

---

## Primeros pasos

### 1. Clona el template

```bash
git clone https://github.com/tu-usuario/aios-template.git mi-aios
cd mi-aios
```

### 2. Configura tu entorno

```bash
cp .env.example .env
# Edita .env con tus credenciales reales
```

### 3. Rellena el contexto

Edita estos 4 archivos con los datos de tu negocio:

- `context/sobre-mi.md` — quién eres
- `context/sobre-el-negocio.md` — qué hace tu empresa
- `context/prioridades.md` — qué quieres conseguir con el AIOS
- `context/voz.md` — cómo hablas (para que el AIOS suene como tú)

### 4. Actualiza CLAUDE.md

Sustituye los placeholders `[ENTRE CORCHETES]` con los datos reales de tu negocio.

### 5. Abre Claude Code

```bash
claude
```

Y dile: *"Lee el CLAUDE.md y preséntate."*

---

## Conectar Telegram (para el daily brief)

1. Habla con @BotFather en Telegram → `/newbot`
2. Copia el token en `.env` → `TELEGRAM_BOT_TOKEN=...`
3. Obtén tu chat ID: envía un mensaje al bot, luego abre `https://api.telegram.org/bot{TOKEN}/getUpdates`
4. Copia el `id` en `.env` → `TELEGRAM_CHAT_ID=...`
5. Prueba: `python scripts/daily_brief.py`

---

## Programar el daily brief (Windows)

```powershell
schtasks /create /tn "AIOS Daily Brief" /tr "python C:\ruta\scripts\daily_brief.py" /sc daily /st 07:30 /f
```

---

## Las 4 C's del AIOS

| C | Qué es | Dónde vive |
|---|---|---|
| **Context** | El negocio, el equipo, las prioridades | `context/` + `CLAUDE.md` |
| **Connections** | Los sistemas que puede alcanzar | `connections.md` + `.env` |
| **Capabilities** | Lo que sabe hacer | `.claude/skills/` |
| **Cadence** | Cuándo actúa solo | Task Scheduler / cron |

---

## Recursos

- [Claude Code](https://claude.ai/code)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Google Sheets API](https://developers.google.com/sheets/api)
