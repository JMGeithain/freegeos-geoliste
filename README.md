# GeoListe für FreeGEOS

Listen für alle Gelegenheiten: anlegen, abhaken, sortieren, drucken.

![Einkaufsliste](bilder/einkaufsliste.png)
![ToDo-Liste](bilder/todo.png)
![Vorlagen](bilder/vorlagen.png)
![Gedruckte Unterschriftenliste](bilder/druck-unterschriften.png)

## Installation

`fertig/GLISTE.GEO` in den Ordner `WORLD` kopieren und **GeoListe** öffnen.
`fertig/GLHILFE.000` gehört nach `USERDATA\HELP`; die Hilfe erscheint mit dem „?“ im
Fenster, in den Dialogen und mit F1.
`GLISTEEC.GEO` ist die Fehlerprüf-Version für ein EC-System.

Zum Drucken muss im Druckdialog unter *Optionen* das Papier **DIN A4** eingestellt
und gespeichert sein (FreeGEOS beginnt sonst mit US Letter).

## Vorlagen

Leere Liste, Anwesenheitsliste, Arbeitsplan, Ausgaben, Checkliste, Einkaufsliste,
Erinnerungen, Essensplan, Gästeliste, Geburtstage, Haushaltsplan, Inventarliste,
Materialliste, Mitbringliste, Packliste, Projektplan, Teilnehmerliste, Telefonliste,
ToDo-Liste, Unterschriftenliste, Werkzeugausleihe, Werkzeugliste, Zeitplan.

Die Auswahl kommt bei jeder neuen Liste von selbst, später unter *Liste → Vorlage
wählen*. Jede Vorlage lässt sich mit *Liste → Spalten* und *Liste einrichten* ändern
und im Menü *Datei* als eigene Vorlage speichern.

## Bedienung

Feld wählen und lostippen. Die Eingabetaste springt in die nächste Zeile, der
Tabulator ins nächste Feld.

| Taste | Wirkung |
|---|---|
| Eingabe / F2 | Feld bearbeiten, Kästchen abhaken |
| Esc | Eingabe verwerfen |
| Entf | Feld leeren |
| Strg+I, Strg+D | Zeile einfügen, löschen |
| Strg+U, Strg+J | Zeile nach oben, nach unten |
| Strg+R | Reihe ausfüllen: Uhrzeiten, Daten, Zahlen, Wochentage, „Gruppe 1“ … |
| Strg+T | heutiges Datum oder jetzige Uhrzeit |
| Strg+E, Strg+K | Liste einrichten, Spalten |
| Strg+F, Strg+G | suchen, weitersuchen |
| Strg+Z | letzten Schritt zurücknehmen, noch einmal: wiederherstellen |

- Bis zu 10 Spalten und 500 Zeilen, je Feld 55 Zeichen; lange Texte werden umbrochen
- Arten von Spalten: Text, Kästchen, laufende Nummer, Zahl (mit Summe), Datum,
  Uhrzeit, zum Ausfüllen (Unterschrift)
- Kurz getippt: `5.1.` wird 5.1.2027, `830` wird 8:30, `h` / `m` / `ü` sind heute,
  morgen, übermorgen
- Spaltenbreite: Rand im Spaltenkopf ziehen. Doppelklick auf den Kopf öffnet *Spalten*
- *Einfügen* nimmt auch Tabellen aus GeoCalc und GeoWrite (Tabulator = Spalte)
- *Datei → Als CSV-Datei ausgeben* schreibt in den Ordner `DOCUMENT`, z. B. für Excel

## Erinnerungen

Mit *An fällige Termine erinnern* (bei Erinnerungen, ToDo-Liste, Projektplan und
Werkzeugausleihe schon an) wird Überfälliges rot und Heutiges gelb. Beim Öffnen der
Liste erscheint eine Übersicht, und zur eingetragenen Uhrzeit meldet sich das Programm.
**Das geht nur, solange die Liste geöffnet ist.** Bei mehreren Datumsspalten zählt die
letzte.

## Drucken

A4 hoch oder quer, Titel und Spaltenköpfe auf jedem Blatt, Seitenzahlen, Summe.
Unterschriften-, Teilnehmer-, Anwesenheits- und Mitbringlisten sowie der Arbeitsplan
füllen das Blatt mit leeren Zeilen; im Druckdialog lassen sich weitere leere Blätter
dazunehmen.

## Die Hilfe ändern

![Hilfe](bilder/hilfe.png)

Der Text steht in `hilfe/geoliste.txt`, die Regeln dazu am Anfang des Skripts:

```
python3 tools/hilfe.py hilfe/geoliste.txt "GeoListe Hilfe" fertig/GLHILFE.000
```

## Verlauf

- **1.1** Hilfedatei, „?“ in den Dialogen, F1
- **1.0** erste Fassung

## Quelltext

| Datei | Inhalt |
|---|---|
| `gliste.goc` | Typen, Klassen, Fenster, Zustand, Nachrichten – hier anfangen |
| `glvorl.goh` | die Vorlagen als Text, leicht zu ergänzen |
| `glmenue.goh`, `gldialog.goh` | Menüs, Dialoge |
| `gldaten.goh` | Dokumentdatei, Zeilen, Rückgängig |
| `gltext.goh` | Zahl, Datum, Uhrzeit |
| `glbild.goh`, `gldruck.goh` | Bildschirm, Druckseiten |
| `glablauf.goh` | Auswahl, Eingabe, Maus, Tastatur, Erinnerung |
| `glbefehl.goh` | Sortieren, Suchen, Reihe, Zwischenablage, CSV |
| `glfenster.goh` | Dialoge füllen und auslesen |
| `glicon.goh` | erzeugt von `tools/make_icon.py` |

## Bauen

```
copy GeoListe %LOCAL_ROOT%\Appl\GeoListe
cd %LOCAL_ROOT%\Appl\GeoListe
mkmf
pmake depend
pmake glisteec.geo
pmake gliste.geo
```

Kennung `GLST`, Dokumente `GLSD`, Hersteller-ID 16506.

2026 © Johannes Möller, Syhra – Apache-Lizenz 2.0  
Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)
