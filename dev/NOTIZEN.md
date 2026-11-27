# Notizen Drifter
- Abschnitte im Code sind mit `===== KIT:` (übertragbar, aus Hook Hop) und `===== SPIEL:` (nur Drifter) markiert.
- Strecken: `TRACKS` (Kontrollpunkte x/z, Breite, Runden). Neue Strecke → auch Zeile in `dr_tracks` (min_lap ≈ Länge/46·1,05, laps).
- Fahrphysik: Objekt `PH` (acc, vmax, brake, drag, grip, gripDrift, gripHB, steer, offMax).
- Driftpunkte: Tempo × Schräglage × Zeit × Multiplikator (bis x5 nach je 2,2 s). Abseits der Strecke oder Bandenkontakt = Combo verloren.
- Server-Prüfung: Runde ≥ min_lap, echte Spielzeit ≥ Rundenzeit + (Runden−1)·min_lap; Drift ≤ 1700 Punkte pro Sekunde echter Spielzeit. Abgelehnte Läufe in `dr_flags`.
