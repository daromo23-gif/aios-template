#!/usr/bin/env python3
"""
Daily Brief — AIOS Template
Lee incidencias.csv, genera el brief y lo envía a Telegram.
Ejecutar a las 7:30h via Task Scheduler (Windows) o cron (Mac/Linux).

Configuración:
  1. Copia .env.example como .env
  2. Añade tu TELEGRAM_BOT_TOKEN y TELEGRAM_CHAT_ID
  3. Programa: schtasks /create /tn "AIOS Daily Brief" /tr "python scripts/daily_brief.py" /sc daily /st 07:30 /f
"""

import csv
import sys
import json
import urllib.request
from datetime import datetime, date
from pathlib import Path

if sys.stdout.encoding != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE_DIR = Path(__file__).parent.parent
ENV_FILE = BASE_DIR / ".env"
CSV_FILE = BASE_DIR / "data" / "incidencias.csv"


def load_env():
    env = {}
    if not ENV_FILE.exists():
        raise FileNotFoundError(f".env no encontrado en {ENV_FILE}. Copia .env.example como .env y rellena tus credenciales.")
    with open(ENV_FILE) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, _, value = line.partition("=")
                env[key.strip()] = value.strip()
    return env


def load_incidencias():
    if not CSV_FILE.exists():
        return []
    with open(CSV_FILE, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def days_open(fecha_str):
    try:
        entrada = datetime.strptime(fecha_str, "%Y-%m-%d").date()
        return (date.today() - entrada).days
    except Exception:
        return 0


def estimate_amount(descripcion):
    desc = descripcion.lower()
    if "abrillantado" in desc:
        return (80, 150)
    if "bombilla" in desc:
        return (30, 60)
    if "residuo" in desc or "recogida" in desc:
        return (60, 100)
    if "post-obra" in desc or "fin de obra" in desc:
        return (150, 400)
    if "cristal" in desc:
        return (120, 300)
    return (50, 150)


def generate_brief(rows):
    today = date.today().strftime("%d/%m/%Y")

    abiertas = [r for r in rows if r["estado"] != "cerrada"]
    vencidas = [
        r for r in rows
        if r["estado"] == "pendiente" and days_open(r["fecha_entrada"]) * 24 > int(r.get("sla_horas", 48))
    ]
    extras = [r for r in rows if r.get("facturable", "").lower().replace("í", "i") == "si" and r.get("facturado", "").lower() == "no"]
    extras_cerrados = [r for r in extras if r["estado"] == "cerrada"]

    # Agrupa por delegacion (ajusta los nombres a los tuyos)
    delegaciones = {}
    for r in abiertas:
        d = r.get("delegacion", "Sin delegacion")
        delegaciones[d] = delegaciones.get(d, 0) + 1
    deleg_str = " / ".join(f"{n} {d}" for d, n in delegaciones.items())

    lines = [f"BRIEF — {today}", ""]

    alertas = []
    for r in vencidas:
        dias = days_open(r["fecha_entrada"])
        alertas.append(f"  {r['descripcion'][:45]} ({r['delegacion']}) - {dias}d SLA vencido")
    for r in extras_cerrados:
        if days_open(r["fecha_entrada"]) > 3:
            alertas.append(f"  Extra sin facturar {days_open(r['fecha_entrada'])}d - {r['descripcion'][:40]}")

    if alertas:
        lines.append("ALERTAS")
        lines.extend(alertas)
    else:
        lines.append("Sin alertas criticas.")
    lines.append("")

    lines.append("ESTADO GENERAL")
    lines.append(f"Incidencias abiertas: {len(abiertas)} ({deleg_str})")
    lines.append(f"Vencidas (>SLA): {len(vencidas)}")
    lines.append(f"Extras sin facturar: {len(extras)}")
    lines.append("")

    lines.append("INCIDENCIAS ABIERTAS")
    for r in abiertas[:5]:
        dias = days_open(r["fecha_entrada"])
        flag = " >" if dias * 24 > int(r.get("sla_horas", 48)) else ""
        lines.append(f"  {r['fecha_entrada'][5:]} | {r['descripcion'][:40]} | {r['responsable']} | {r['estado']} | {dias}d{flag}")
    if len(abiertas) > 5:
        lines.append(f"  ...y {len(abiertas) - 5} mas. Ver CSV completo.")
    lines.append("")

    if extras:
        lines.append("EXTRAS SIN FACTURAR")
        total_min, total_max = 0, 0
        for r in extras[:5]:
            mn, mx = estimate_amount(r["descripcion"])
            total_min += mn
            total_max += mx
            lines.append(f"  {r['fecha_entrada'][5:]} | {r['descripcion'][:40]} | {r['delegacion']}")
        if len(extras) > 5:
            lines.append(f"  ...y {len(extras) - 5} mas.")
        lines.append(f"  Estimado: {total_min}EUR - {total_max}EUR")
        lines.append("")

    lines.append("ACCION PRIORITARIA HOY")
    if vencidas:
        r = vencidas[0]
        lines.append(f"  {r['descripcion'][:50]} - SLA vencido, asignar ahora.")
    elif extras_cerrados:
        dias_max = max(days_open(r["fecha_entrada"]) for r in extras_cerrados)
        lines.append(f"  {len(extras_cerrados)} extras cerrados sin facturar. El mas antiguo lleva {dias_max}d.")
    elif abiertas:
        r = sorted(abiertas, key=lambda x: x["fecha_entrada"])[0]
        lines.append(f"  {r['descripcion'][:50]} - la mas antigua. Confirmar estado con {r['responsable']}.")
    else:
        lines.append("  Todo al dia. Buen trabajo.")

    return "\n".join(lines)


def send_telegram(token, chat_id, text):
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = json.dumps({"chat_id": chat_id, "text": text}, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read())


def main():
    env = load_env()
    token = env.get("TELEGRAM_BOT_TOKEN")
    chat_id = env.get("TELEGRAM_CHAT_ID")

    if not token or not chat_id or token == "tu_token_aqui":
        print("ERROR: Configura TELEGRAM_BOT_TOKEN y TELEGRAM_CHAT_ID en .env")
        return

    rows = load_incidencias()
    brief = generate_brief(rows)

    print(brief)
    print("\n--- Enviando a Telegram... ---")

    result = send_telegram(token, chat_id, brief)
    if result.get("ok"):
        print("Enviado correctamente.")
    else:
        print(f"Error Telegram: {result}")


if __name__ == "__main__":
    main()
