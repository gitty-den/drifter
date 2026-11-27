# Drifter

Pixel-3D-Drift-Racer im Stil von Hook Hop. Läuft im Browser (iPhone, iPad, Desktop).

- `dev/index.html` – Entwicklungsversion (ohne Supabase-Anbindung, ungekapselt)
- `site/index.html` – Alpha-Build für Netlify (wird von `python3 dev/build.py` erzeugt)
- Konten: gemeinsam mit Hook Hop (Tabellen `hh_players`, `hh_sessions`, `hh_profiles`)
- Bestenliste: `dr_scores` (Runde = `lap`, Driftpunkte = `drift`), Einreichung nur über `dr_run_start` + `dr_submit` (Ticket + Plausibilitätsprüfung)

## Steuerung
- Touch: Joystick links = Lenken, rechts Gas (grün), Bremse (rot), Drift/Handbremse (pink)
- Tastatur: W/↑ Gas, S/↓ Bremse, A/D Lenken, Leertaste Drift, Esc Pause
- Gamepad: Stick lenken, RT Gas, LT Bremse, X Drift
