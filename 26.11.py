# ==============================================================================
# NACHWEIS ZUR NUTZUNG GENERATIVER KI-SYSTEME (DEKLARATIONSMATRIX)
# ==============================================================================
#
# Selbstverpflichtung:
# - Reflexion der KI-Funktionen: Die Möglichkeiten und Grenzen der eingesetzten
#   generativen KI-Systeme wurden reflektiert und kritisch eingeordnet.
# - Kennzeichnungspflicht: Alle mit KI-Unterstützung erstellten, korrigierten
#   oder umstrukturierten Code-Passagen sind im Quellcode mit "[KI-Hinweis]"
#   gekennzeichnet.
# - Inhaltsprüfung: Der gesamte Code wurde vollständig auf Lauffähigkeit,
#   mathematische Korrektheit sowie didaktische Eignung geprüft und getestet.
# - Autor:innen-Verantwortung: Die volle Verantwortung für den eingereichten
#   Code und dessen Funktionsweise liegt bei den Autor:innen.
#
# Verwendungsübersicht (Deklarationsmatrix):
# +-----------------------------+--------------------+-------------------------------------------------------------------+
# | Arbeitsschritt              | Eingesetztes KI-   | Beschreibung der Nutzung                                          |
# |                             | System             |                                                                   |
# +-----------------------------+--------------------+-------------------------------------------------------------------+
# | Ideenfindung und            | Eigene Leistung    | Grundkonzept (Mathe-Tool für Primfaktoren, ggT, kgV & Übungen)    |
# | Konzeption                  |                    | eigenständig definiert; Strukturierung der Übungsseite und        |
# |                             |                    | Schwierigkeitsstufen im Dialog mit Google Gemini verfeinert.      |
# +-----------------------------+--------------------+-------------------------------------------------------------------+
# | Erstellung von              | Eigene Leistung /  | Grundgerüst eigenständig aufgebaut; Erweiterungen wie das          |
# | Programmcode                | Google Gemini      | dynamische Layout-System, die Animationskurven sowie die          |
# |                             |                    | komplette Übungsseite ("draw_uebungen", "generate_exercise")      |
# |                             |                    | mit Unterstützung von Google Gemini generiert.                    |
# +-----------------------------+--------------------+-------------------------------------------------------------------+
# | Korrekturen von             | Eigene Leistung /  | Behebung eines Darstellungsfehlers (Füllfarbe/Schriftgrösse bei   |
# | Code-Bausteinen             | Google Gemini      | der zweiten Primfaktorzeile in "draw_ggt_kgv") sowie              |
# |                             |                    | Vereinheitlichung von Hilfsfunktionen ("in_rect", "rgba").        |
# +-----------------------------+--------------------+-------------------------------------------------------------------+
# | Interpretation von          | Eigene Leistung    | Erklärung von Programmabläufen, Koordinatenberechnungen und       |
# | Code                        | Google Gemini      | py5-Zeichenzuständen (z. B. "py5.fill", "py5.clip", Rekursion).   |
# +-----------------------------+--------------------+-------------------------------------------------------------------+
# | Erstellung von              | Eigene Leistung    | Mitwirkung bei der visuellen Gestaltung des Primfaktorbaums       |
# | Visualisierungen            | Google Gemini      | (Bezier-Äste, Pop-In-Animationen, Scrollbalken) sowie der         |
# |                             |                    | farbigen Primfaktor-Badges ("draw_factor_pills").                 |
# +-----------------------------+--------------------+-------------------------------------------------------------------+
# | Text- / Code-               | Eigene Leistung    | Formulierung der Theorie-Infotexte, Merkregeln, schriftlichen     |
# | Formulierung                | Google Gemini      | Herleitungsschritte sowie ausführlicher Code-Kommentare.          |
# +-----------------------------+--------------------+-------------------------------------------------------------------+
# | Überarbeitung und           | Eigene Leistung /  | Kürzung und Vereinfachung doppelter Code-Strukturen mit           |
# | Korrektur                   | Google Gemini      | Google Gemini; anschliessende manuelle Prüfung aller Funktionen   |
# |                             |                    | und Grenzfälle (z. B. Primzahlen, teilerfremde Zahlen, Resizing). |
# +-----------------------------+--------------------+-------------------------------------------------------------------+
# | Weitere Einsatzbereiche     | Keine              | Keine weiteren KI-Systeme eingesetzt.                             |
# +-----------------------------+--------------------+-------------------------------------------------------------------+


import py5     # Bibliothek für Grafikfenster, Zeichnen, Maus- und Tastaturabfragen
import math    # Standard-Bibliothek für mathematische Funktionen (hier: math.gcd für den ggT)
import random  # Standard-Bibliothek zur Erzeugung zufälliger Zahlen und Aufgaben
from collections import Counter  # Zählt automatisch, wie oft jedes Element in einer Liste vorkommt


# ==============================================================================
# 1. GLOBALE VARIABLEN & ZUSTAND DER ANWENDUNG
# ==============================================================================

# Steuert, welche Seite aktuell angezeigt wird:
# "menu" = Startbildschirm, "prim" = Primfaktorbaum, "ggt" = ggT-Rechner,
# "kgv" = kgV-Rechner, "uebungen" = Zufallsaufgaben zum Trainieren
mode = "menu"

# Farbpalette im RGB-Format: (Rot, Grün, Blau) jeweils mit Werten von 0 bis 255
BG_MAIN = (245, 246, 248)        # Helles Warmgrau als ruhiger Fensterhintergrund
CARD_BG = (255, 255, 255)        # Reines Weiss für Karten, Boxen und Eingabefelder
BORDER_SOFT = (220, 225, 232)    # Dezentes Hellgrau für Rahmen und Trennlinien
TEXT_DARK = (44, 51, 63)         # Dunkles Anthrazit für hohen Kontrast und gute Lesbarkeit
TEXT_MUTED = (115, 124, 138)     # Graublau für erklärende Hinweise und Untertitel
BTN_NEUTRAL = (228, 232, 238)    # Neutrales Hellgrau für sekundäre Buttons

# [KI-Hinweis: Farb-Dictionary THEMES zur einheitlichen Zuordnung von Haupt- und Pastellfarben]
# Pro Themenbereich ein Tupel: (kräftige Akzentfarbe, heller Pastellton für Infoboxen)
THEMES = {
    "prim":     ((102, 149, 178), (234, 242, 247)),  # Taubenblau für Primfaktorzerlegung
    "ggt":      ((104, 154, 132), (234, 244, 239)),  # Salbeigrün für ggT
    "kgv":      ((144, 122, 168), (242, 238, 247)),  # Lavendel für kgV
    "uebungen": ((196, 138, 86),  (250, 243, 235)),  # Warmes Ocker/Amber für Übungen
}

# Dictionary, das in jedem Frame alle berechneten Positionen und Grössen speichert
layout = {}

# [KI-Hinweis: Animationszustandsvariablen für fliessende 60-FPS-Übergänge]
hover_states = {}   # Speichert pro UI-Element (Key) den aktuellen Hover-Fortschritt (0.0 bis 1.0)
page_anim = 1.0     # Fortschritt der Einblend-Animation beim Seitenwechsel (0.0 -> 1.0)
result_anim = 1.0   # Fortschritt der gestaffelten Einblendung bei ggT und kgV (0.0 -> 1.0)
shake_anim = 0.0    # Stärke des horizontalen Wackelns bei ungültiger Eingabe (1.0 -> 0.0)

# Zustandsvariablen für die Unterseite "Primfaktorzerlegung"
input_text = ""            # Aktuell eingetippte Ziffern im Eingabefeld als Zeichenkette (String)
number = None              # Bestätigte Zahl als Ganzzahl (Integer), None = noch keine Zahl bestätigt
current_tree = None        # Verweis auf den obersten Knoten (Wurzel) des Primfaktorbaums
factor_steps = []          # Liste aller verzweigten Knoten (bestimmt die Anzahl möglicher Schritte)
current_step = 0           # Zählt, wie viele Zerlegungsebenen aktuell im Baum sichtbar sind
tree_scroll_y = 0.0        # Aktuelle vertikale Scroll-Verschiebung des Baums in Pixeln
target_scroll_y = 0.0      # Ziel-Scroll-Position (für weiches Nachgleiten beim Scrollen)
max_scroll_y = 0.0         # Maximaler Scrollweg nach unten (0.0 = Baum passt komplett ins Fenster)
is_pressing_tree = False   # True, während die linke Maustaste im Baum-Bereich gedrückt gehalten wird
has_dragged_tree = False   # True, sobald die Maus beim Gedrückthalten um mehr als 4 Pixel bewegt wurde
press_y = 0                # Y-Koordinate der Maus beim Drücken der Maustaste (für Drag-Scrolling)
drag_start_scroll = 0.0    # Scroll-Stand zu Beginn des Ziehens mit der Maus
last_tree_sig = None       # Speichert letzte Baum-Geometrie, um Neuberechnung beim Resizen zu erkennen
message = "Gib eine Zahl ein und drücke Enter."

# Zustandsvariablen für die Unterseiten "ggT" und "kgV"
input_a = ""               # Eingabetext für die erste Zahl
input_b = ""               # Eingabetext für die zweite Zahl
active_field = 0           # Gibt an, welches Eingabefeld gerade aktiv ist: 0 = Zahl 1, 1 = Zahl 2
num_a = None               # Bestätigte erste Zahl als Ganzzahl
num_b = None               # Bestätigte zweite Zahl als Ganzzahl
pair_message = "Gib zwei Zahlen ein (Tab oder Klick zum Wechseln) und drücke Enter."

# [KI-Hinweis: Zustandsvariablen für die mit Google Gemini entwickelte Übungsseite]
ex_difficulty = "leicht"   # Aktuell gewählte Schwierigkeitsstufe: "leicht", "mittel" oder "schwer"
ex_type = "ggt"            # Aufgabenart der aktuellen Zufallsaufgabe: "ggt" oder "kgv"
ex_a = 12                  # Erste Zufallszahl der aktuellen Übungsaufgabe
ex_b = 18                  # Zweite Zufallszahl der aktuellen Übungsaufgabe
ex_input = ""              # Aktuell eingetippte Antwort im Übungsfeld
ex_status = None           # Prüfstatus: None = noch offen, True = richtig gelöst, False = falsch
ex_feedback = ""           # Rückmeldungstext unterhalb der Eingabezeile
ex_show_helper = False     # True, wenn der "Rechner (Hilfe)"-Bereich aufgeklappt ist
ex_helper_anim = 0.0       # Einblend-Fortschritt (0.0 bis 1.0) für die Rechner-Hilfe-Box
ex_solved = 0              # Zähler für alle richtig gelösten Aufgaben in dieser Sitzung
ex_streak = 0              # Zähler für richtig gelöste Aufgaben direkt hintereinander (Serie)


# ==============================================================================
# 2. DATENSTRUKTUR & MATHEMATISCH-GRAFIKBEZOGENE HILFSFUNKTIONEN
# ==============================================================================

class FactorNode:
  """Datenstruktur (Knoten) für einen einzelnen Kreis im Primfaktorbaum."""

  def __init__(self, value, anim=0.0):
    self.value = value  # Zahlenwert in diesem Kreis (z.B. 128, 2 oder 64)
    self.x = 0.0        # Berechnete waagrechte X-Position auf der Zeichenfläche
    self.y = 0.0        # Berechnete senkrechte Y-Position (ohne Scroll-Verschiebung)
    self.left = None    # Linker Kindknoten (kleinster Primfaktor von 'value')
    self.right = None   # Rechter Kindknoten (Quotient: value // kleinster Primfaktor)
    self.anim = anim    # Einblend-Fortschritt dieses Kreises (0.0 = unsichtbar, 1.0 = voll sichtbar)


def clamp(val, low, high):
  """Begrenzt einen Zahlenwert 'val' zuverlässig auf das Intervall [low, high]."""
  return max(low, min(high, val))


# [KI-Hinweis: Kompakte Hilfsfunktionen für Rechteck-Trefferprüfung und Farb-Transparenz]
def in_rect(px, py, x, y, w, h):
  """Prüft, ob der Punkt (px, py) innerhalb des Rechtecks (x, y, Breite w, Höhe h) liegt."""
  return x <= px <= x + w and y <= py <= y + h


def rgba(color, alpha):
  """Erweitert ein 3-teiliges RGB-Farbtupel um einen Alpha-Transparenzwert (0 bis 255)."""
  return (color[0], color[1], color[2], int(alpha))


# [KI-Hinweis: Easing-Funktionen für nicht-lineare, natürlich wirkende Animationen]
def ease_out_cubic(t):
  """Kubische Bremskurve: Bewegung startet zügig und bremst zum Ende hin weich ab."""
  t = clamp(t, 0.0, 1.0)
  return 1.0 - (1.0 - t) ** 3


def ease_out_back(t):
  """Federnde Pop-In-Kurve: schwingt kurz über 100 % hinaus und pendelt sich dann bei 1.0 ein."""
  t = clamp(t, 0.0, 1.0)
  c1 = 1.70158
  return 1.0 + (c1 + 1.0) * ((t - 1.0) ** 3) + c1 * ((t - 1.0) ** 2)


def get_hover_amount(key, is_hovered, speed=0.22):
  """Interpoliert den Hover-Zustand eines Elements sanft zwischen 0.0 (normal) und 1.0 (aktiv)."""
  current = hover_states.get(key, 0.0)
  target = 1.0 if is_hovered else 0.0
  # Bewegt 'current' in jedem Frame um einen prozentualen Anteil Richtung 'target'
  current += (target - current) * speed
  if abs(target - current) < 0.005:
    current = target
  hover_states[key] = current
  return current


def blend_rgb(col_a, col_b, factor):
  """Mischt zwei RGB-Farben linear: factor=0.0 liefert col_a, factor=1.0 liefert col_b."""
  f = clamp(factor, 0.0, 1.0)
  return tuple(int(a + (b - a) * f) for a, b in zip(col_a, col_b))


# ==============================================================================
# 3. START-KONFIGURATION & DYNAMISCHES LAYOUT (RESPONSIVE SKALIERUNG)
# ==============================================================================

def setup():
  """Wird von py5 genau einmal beim Programmstart aufgerufen und richtet das Fenster ein."""
  py5.size(1200, 800)  # Startgrösse des Fensters: 1200 Pixel breit, 800 Pixel hoch
  try:
    # Erlaubt den Nutzer:innen, das Fenster beliebig grösser oder kleiner zu ziehen
    py5.get_surface().set_resizable(True)
  except Exception:
    pass
  py5.text_font(py5.create_font("Verdana", 22))
  py5.text_align(py5.LEFT, py5.CENTER)


# [KI-Hinweis: Dynamische Layout-Berechnung zur automatischen Anpassung an beliebige Fenstergrössen]
def compute_layout():
  """Berechnet in jedem Frame alle Positionen und Grössen passend zur aktuellen Fenstergrösse."""
  # Mindestgrösse absichern, damit Elemente bei sehr kleinen Fenstern nicht kollidieren
  w = max(860, py5.width)
  h = max(620, py5.height)

  # Proportionaler Skalierungsfaktor 's' relativ zur Referenzauflösung 1200x800
  s = clamp(min(w / 1200.0, h / 800.0), 0.78, 1.45)

  margin_x = max(32.0, w * 0.042)          # Linker und rechter Seitenrand
  content_w = w - 2.0 * margin_x           # Nutzbare Inhaltsbreite zwischen den Rändern
  header_h = 72.0 * s                      # Höhe der oberen Kopfleiste
  banner_y = header_h + 16.0 * s           # Y-Startposition der Theorie-Infobox
  banner_h = 88.0 * s                      # Höhe der Theorie-Infobox
  controls_y = banner_y + banner_h + 16.0 * s  # Y-Position der Eingabefelder & Buttons
  control_h = 48.0 * s                     # Höhe der Eingabefelder & Buttons
  status_y = controls_y + control_h + 20.0 * s # Y-Position der Statusmeldung

  # Layout-Werte speziell für den Primfaktorbaum und die Ergebnis-Fusszeile
  footer_h = 50.0 * s
  footer_y = h - footer_h - 18.0 * s
  tree_y = status_y + 18.0 * s
  tree_h = max(220.0, footer_y - tree_y - 14.0 * s)
  tree_header_h = 40.0 * s

  # Layout-Werte speziell für die Ergebniskarte bei ggT und kgV
  result_y = status_y + 18.0 * s
  result_h = max(330.0, h - result_y - 20.0 * s)

  return {
      "w": w, "h": h, "s": s,
      "margin_x": margin_x, "content_w": content_w,
      "header_h": header_h, "banner_y": banner_y, "banner_h": banner_h,
      "controls_y": controls_y, "control_h": control_h, "status_y": status_y,
      "footer_y": footer_y, "footer_h": footer_h,
      "tree_x": margin_x, "tree_y": tree_y, "tree_w": content_w, "tree_h": tree_h,
      "tree_header_h": tree_header_h,
      "tree_start_y": tree_y + tree_header_h + 46.0 * s,
      "level_dy": 92.0 * s,  # Senkrechter Abstand zwischen zwei Baum-Ebenen
      "result_y": result_y, "result_h": result_h,
  }


# ==============================================================================
# 4. MATHEMATISCHE HILFSFUNKTIONEN & ÜBUNGSGENERATOR
# ==============================================================================

def smallest_factor(value):
  """Sucht den kleinsten Teiler > 1 einer Zahl (bis maximal zur Quadratwurzel von 'value')."""
  divisor = 2
  while divisor * divisor <= value:
    if value % divisor == 0:
      return divisor
    divisor += 1
  return value  # Kein kleinerer Teiler gefunden -> 'value' selbst ist eine Primzahl


def is_prime(value):
  """Prüft, ob 'value' eine Primzahl ist (muss >= 2 sein und nur durch sich selbst teilbar)."""
  return value >= 2 and smallest_factor(value) == value


def build_factor_tree(value, is_root=True):
  """Erzeugt rekursiv den vollständigen Binärbaum der Primfaktorzerlegung für 'value'."""
  # Die Wurzel startet sofort sichtbar (anim=1.0), Kindknoten blenden sich erst später ein (anim=0.0)
  node = FactorNode(value, anim=1.0 if is_root else 0.0)
  if not is_prime(value):
    factor = smallest_factor(value)  # Kleinster Primfaktor wird linker Kindknoten
    node.left = build_factor_tree(factor, is_root=False)
    node.right = build_factor_tree(value // factor, is_root=False)  # Rest wird rechter Kindknoten
  return node


def collect_steps(node):
  """Durchläuft den Baum und speichert alle verzweigten Knoten in 'factor_steps'."""
  if node.left is None:
    return  # Blätter (Primzahlen) verzweigen sich nicht weiter
  factor_steps.append(node)
  collect_steps(node.left)
  collect_steps(node.right)


def get_prime_factors(value):
  """Zerlegt 'value' durch wiederholtes Abspalten des kleinsten Teilers in eine Primfaktorliste."""
  factors = []
  while value > 1:
    factor = smallest_factor(value)
    factors.append(factor)
    value //= factor
  return factors


def format_factors(factors):
  """Wandelt eine Liste wie [2, 2, 3] in eine lesbare Multiplikation '2 × 2 × 3' um."""
  return " × ".join(str(f) for f in factors) if factors else "1"


# [KI-Hinweis: Auswahlmasken und Herleitungstexte für ggT und kgV]
def build_selection_mask(factors, allowance):
  """Erzeugt eine Liste aus True/False-Werten, welche Faktoren farbig markiert werden sollen."""
  remaining = allowance.copy()
  mask = []
  for f in factors:
    if remaining[f] > 0:
      mask.append(True)
      remaining[f] -= 1  # Kontingent für diesen Primfaktor um 1 reduzieren
    else:
      mask.append(False)
  return mask


def get_highlighted_factor_masks(factors_a, factors_b, current_mode):
  """Ermittelt für Zahl 1 und Zahl 2, welche Primfaktoren für ggT oder kgV ausgewählt werden."""
  counts_a, counts_b = Counter(factors_a), Counter(factors_b)
  all_primes = sorted(counts_a.keys() | counts_b.keys())

  if current_mode == "ggt":
    # Beim ggT werden nur gemeinsame Primfaktoren ausgewählt (Minimum der Häufigkeiten)
    shared = Counter({p: min(counts_a[p], counts_b[p]) for p in all_primes})
    return build_selection_mask(factors_a, shared), build_selection_mask(factors_b, shared)

  # Beim kgV wird pro Primfaktor jeweils die grössere Potenz (Maximum) ausgewählt
  pick_a = Counter({p: counts_a[p] for p in all_primes if counts_a[p] >= counts_b[p]})
  pick_b = Counter({p: counts_b[p] for p in all_primes if counts_b[p] > counts_a[p]})
  return build_selection_mask(factors_a, pick_a), build_selection_mask(factors_b, pick_b)


def get_derivation_steps(a, b, current_mode, result):
  """Formuliert die drei Schritte der schriftlichen Herleitung für ggT oder kgV."""
  counts_a, counts_b = Counter(get_prime_factors(a)), Counter(get_prime_factors(b))
  all_primes = sorted(counts_a.keys() | counts_b.keys())

  if current_mode == "ggt":
    shared = [p for p in all_primes for _ in range(min(counts_a[p], counts_b[p]))]
    rule = (
        "1. Regel: Markiere alle Primfaktoren, die in beiden Zahlen gleichzeitig "
        "vorkommen (farbig hervorgehoben), und multipliziere sie."
    )
    if shared:
      selection = f"2. Gemeinsame Primfaktoren: {format_factors(shared)}"
      calculation = f"3. Schriftliche Rechnung: ggT({a}, {b}) = {format_factors(shared)} = {result}"
    else:
      selection = "2. Gemeinsame Primfaktoren: keine (die beiden Zahlen sind teilerfremd)"
      calculation = f"3. Schriftliche Rechnung: ggT({a}, {b}) = 1"
    return rule, selection, calculation

  combined = [p for p in all_primes for _ in range(max(counts_a[p], counts_b[p]))]
  max_details = [f"{p} (max. {max(counts_a[p], counts_b[p])}×)" for p in all_primes]
  rule = (
      "1. Regel: Nimm jeden vorkommenden Primfaktor so oft, wie er maximal in "
      "einer der beiden Zahlen steckt (farbig markiert), und multipliziere sie."
  )
  selection = f"2. Höchste Anzahl je Primfaktor: {', '.join(max_details) or 'keine'}"
  calculation = f"3. Schriftliche Rechnung: kgV({a}, {b}) = {format_factors(combined)} = {result}"
  return rule, selection, calculation


# [KI-Hinweis: Zufallsaufgaben-Generator und Lösungsprüfung für die Übungsseite]
def generate_exercise():
  """Erzeugt eine neue zufällige ggT- oder kgV-Aufgabe passend zur gewählten Schwierigkeit."""
  global ex_type, ex_a, ex_b, ex_input, ex_status, ex_feedback, ex_show_helper, ex_helper_anim

  ex_type = random.choice(["ggt", "kgv"])  # Zufällig entweder ggT oder kgV abfragen
  ex_input = ""
  ex_status = None
  ex_feedback = ""
  ex_show_helper = False
  ex_helper_anim = 0.0

  # Kuratierte Zahlenpools pro Schwierigkeitsstufe für didaktisch sinnvolle Aufgaben
  if ex_difficulty == "leicht":
    pool = [4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 24, 25, 30]
    ex_a, ex_b = random.sample(pool, 2)
  elif ex_difficulty == "mittel":
    pool = [12, 16, 18, 20, 24, 27, 28, 30, 32, 36, 40, 42, 45, 48, 50, 54, 60]
    ex_a, ex_b = random.sample(pool, 2)
  else:
    pool = [28, 35, 42, 44, 48, 52, 54, 56, 60, 63, 64, 66, 70, 72, 75, 78, 84, 90, 96, 108]
    ex_a, ex_b = random.sample(pool, 2)


def get_exercise_solution():
  """Berechnet die exakte Lösung der aktuellen Übungsaufgabe."""
  g = math.gcd(ex_a, ex_b)
  return g if ex_type == "ggt" else abs(ex_a * ex_b) // g


def check_exercise_answer():
  """Vergleicht die eingegebene Antwort mit der Musterlösung und aktualisiert Zähler & Serie."""
  global ex_status, ex_feedback, ex_solved, ex_streak, shake_anim

  if not ex_input:
    shake_anim = 1.0
    ex_feedback = "Bitte gib zuerst eine Zahl als Lösung ein."
    return

  user_val = int(ex_input)
  correct_val = get_exercise_solution()
  op_name = "ggT" if ex_type == "ggt" else "kgV"

  if user_val == correct_val:
    # Punktestand nur einmal pro gelöster Aufgabe erhöhen (verhindert Mehrfachzählen)
    if ex_status is not True:
      ex_solved += 1
      ex_streak += 1
    ex_status = True
    ex_feedback = f"Richtig! {op_name}({ex_a}, {ex_b}) = {correct_val}."
  else:
    ex_status = False
    ex_streak = 0  # Serie wird bei einer falschen Antwort zurückgesetzt
    shake_anim = 1.0
    ex_feedback = f"Leider nicht ganz richtig ({user_val}). Nutze gerne den Rechner als Hilfe oder versuche es nochmal!"


def count_leaves(node):
  """Zählt rekursiv, wie viele Endpunkte (Primzahl-Blätter) unterhalb von 'node' hängen."""
  if node is None:
    return 0
  if node.left is None and node.right is None:
    return 1
  return count_leaves(node.left) + count_leaves(node.right)


def get_visible_max_y(node, reveal_step, default_y):
  """Ermittelt die tiefste Y-Position aller aktuell sichtbaren Kreise im Faktorbaum."""
  if node is None:
    return default_y
  max_y = node.y
  if reveal_step > 0:
    max_y = max(
        max_y,
        get_visible_max_y(node.left, reveal_step - 1, default_y),
        get_visible_max_y(node.right, reveal_step - 1, default_y),
    )
  return max_y


def get_tree_node_diameter(tree_w, s):
  """Berechnet den Kreisdurchmesser so, dass alle Blätter nebeneinander in die Box passen."""
  base_d = 56.0 * s
  if current_tree is None:
    return base_d
  leaves = max(1, count_leaves(current_tree))
  max_fit_d = (tree_w - 70.0 * s) / (leaves * 1.16)
  return clamp(min(base_d, max_fit_d), 28.0, 66.0)


def get_tree_max_scroll(tree_y, tree_h, tree_start_y, node_d):
  """Berechnet den maximalen Scrollweg nach unten, falls der Baum höher als das Fenster ist."""
  if current_tree is None:
    return 0.0
  content_bottom = get_visible_max_y(current_tree, current_step, tree_start_y) + node_d * 0.5 + 28.0
  return max(0.0, content_bottom - (tree_y + tree_h))


# ==============================================================================
# 5. ZUSTAND ZURÜCKSETZEN & BERECHNUNGEN STARTEN
# ==============================================================================

def reset_mode(new_mode):
  """Wechselt die aktive Seite und setzt alle Eingaben, Scrollstände und Animationen zurück."""
  global mode, page_anim, result_anim, shake_anim
  global input_text, number, current_tree, factor_steps, current_step, message
  global tree_scroll_y, target_scroll_y, max_scroll_y, is_pressing_tree, has_dragged_tree, last_tree_sig
  global input_a, input_b, active_field, num_a, num_b, pair_message

  mode = new_mode
  page_anim = result_anim = shake_anim = 0.0

  # Variablen der Primfaktorzerlegung zurücksetzen
  input_text = ""
  number = current_tree = last_tree_sig = None
  factor_steps = []
  current_step = 0
  tree_scroll_y = target_scroll_y = max_scroll_y = 0.0
  is_pressing_tree = has_dragged_tree = False
  message = "Gib eine Zahl ein und drücke Enter."

  # Variablen von ggT und kgV zurücksetzen
  input_a = input_b = ""
  active_field = 0
  num_a = num_b = None
  pair_message = "Gib zwei Zahlen ein (Tab oder Klick zum Wechseln) und drücke Enter."

  # Beim Öffnen der Übungsseite direkt eine erste Zufallsaufgabe erstellen
  if new_mode == "uebungen":
    generate_exercise()


def calculate_number():
  """Liest die eingegebene Zahl bei der Primfaktorzerlegung ein und erzeugt den Wurzelknoten."""
  global number, current_tree, factor_steps, current_step, message
  global tree_scroll_y, target_scroll_y, max_scroll_y, last_tree_sig, shake_anim

  # Nur ganze Zahlen >= 2 lassen sich sinnvoll in Primfaktoren zerlegen
  if not input_text or int(input_text) < 2:
    number = current_tree = last_tree_sig = None
    factor_steps = []
    tree_scroll_y = target_scroll_y = max_scroll_y = 0.0
    shake_anim = 1.0
    message = "Bitte eine ganze Zahl grösser als 1 eingeben." if input_text else "Bitte zuerst eine Zahl eingeben."
    return

  number = int(input_text)
  factor_steps = []
  current_step = 0
  tree_scroll_y = target_scroll_y = 0.0
  last_tree_sig = None
  current_tree = build_factor_tree(number, is_root=True)
  collect_steps(current_tree)

  if is_prime(number):
    message = f"{number} ist bereits eine Primzahl."
  else:
    message = "Klicke ins Baum-Feld oder drücke Leertaste für den nächsten Schritt (Scrollen: Mausrad / ↑↓)."


def advance_prim_step():
  """Schaltet die nächste Zerlegungsebene im Faktorbaum frei und scrollt sanft nach unten mit."""
  global current_step, target_scroll_y, max_scroll_y

  if number is not None and current_step < len(factor_steps):
    current_step += 1
    node_d = get_tree_node_diameter(layout["tree_w"], layout["s"])
    max_scroll_y = get_tree_max_scroll(layout["tree_y"], layout["tree_h"], layout["tree_start_y"], node_d)
    target_scroll_y = -max_scroll_y  # Automatisch zum untersten neuen Knoten scrollen


def calculate_pair():
  """Liest Zahl 1 und Zahl 2 ein und startet die Ergebnis-Animation für ggT oder kgV."""
  global num_a, num_b, pair_message, result_anim, shake_anim

  if not input_a or not input_b:
    num_a = num_b = None
    shake_anim = 1.0
    pair_message = "Bitte beide Zahlen eingeben."
    return

  a, b = int(input_a), int(input_b)
  if a < 1 or b < 1:
    num_a = num_b = None
    shake_anim = 1.0
    pair_message = "Bitte nur ganze Zahlen grösser als 0 eingeben."
    return

  num_a, num_b = a, b
  result_anim = 0.0
  pair_message = "Berechnung abgeschlossen:"


# ==============================================================================
# 6. HAUPT-ZEICHENSCHLEIFE (WIRD VON PY5 CA. 60-MAL PRO SEKUNDE AUFGERUFEN)
# ==============================================================================

def update_animations():
  """Aktualisiert in jedem Frame alle laufenden Animationen und Scroll-Interpolation."""
  global page_anim, result_anim, shake_anim, tree_scroll_y, ex_helper_anim

  page_anim = min(1.0, page_anim + 0.065)
  result_anim = min(1.0, result_anim + 0.05)
  shake_anim = max(0.0, shake_anim - 0.06)

  # Einblend-Fortschritt für die Rechner-Hilfe auf der Übungsseite aktualisieren
  ex_helper_anim = min(1.0, ex_helper_anim + 0.07) if ex_show_helper else 0.0

  # Sanftes Nachgleiten (Dämpfung) beim Scrollen im Primfaktorbaum
  if abs(target_scroll_y - tree_scroll_y) > 0.2:
    tree_scroll_y += (target_scroll_y - tree_scroll_y) * 0.16
  else:
    tree_scroll_y = target_scroll_y


def draw():
  """Zentrale Zeichenfunktion von py5: löscht den Bildschirm und zeichnet die aktive Seite."""
  global layout
  layout = compute_layout()
  update_animations()

  py5.background(*BG_MAIN)  # Hintergrund komplett neu übermalen

  # Seitenübergang: Verschiebt den gesamten Seiteninhalt beim Öffnen leicht von unten nach oben
  slide_offset = (1.0 - ease_out_cubic(page_anim)) * 16.0 * layout["s"]
  py5.push_matrix()
  py5.translate(0, slide_offset)

  if mode == "menu":
    draw_menu()
  elif mode == "prim":
    draw_header("Primfaktorzerlegung", THEMES["prim"][0])
    draw_prim()
  elif mode == "ggt":
    draw_header("Grösster gemeinsamer Teiler (ggT)", THEMES["ggt"][0])
    draw_ggt_kgv()
  elif mode == "kgv":
    draw_header("Kleinstes gemeinsames Vielfaches (kgV)", THEMES["kgv"][0])
    draw_ggt_kgv()
  elif mode == "uebungen":
    draw_header("Übungen: ggT & kgV trainieren", THEMES["uebungen"][0])
    draw_uebungen()

  py5.pop_matrix()


# ==============================================================================
# 7. WIEDERVERWENDBARE UI-BAUSTEINE (SCHATTEN, BUTTONS, EINGABEFELDER)
# ==============================================================================

# [KI-Hinweis: Wiederverwendbare UI-Komponenten mit Hover-Animationen und Schatten]
def draw_soft_shadow(x, y, w, h, radius, intensity=14):
  """Zeichnet zwei halbtransparente Rechtecke als weichen Schlagschatten unter Karten/Buttons."""
  py5.no_stroke()
  py5.fill(30, 41, 59, int(intensity * 0.45))
  py5.rect(x, y + 4, w, h, radius)
  py5.fill(30, 41, 59, int(intensity * 0.7))
  py5.rect(x + 1, y + 2, w - 2, h, radius)


def draw_button(btn_id, x, y, w, h, label, bg_color, text_color=(255, 255, 255), font_size=18):
  """Zeichnet einen abgerundeten Button, der beim Überfahren mit der Maus abdunkelt und sich hebt."""
  t = get_hover_amount(btn_id, in_rect(py5.mouse_x, py5.mouse_y, x, y, w, h))
  lift_y = y - 1.5 * t
  dark_target = tuple(max(0, c - 18) for c in bg_color)

  draw_soft_shadow(x, lift_y, w, h, 10 * layout["s"], intensity=int(10 + 10 * t))
  py5.fill(*blend_rgb(bg_color, dark_target, t))
  py5.no_stroke()
  py5.rect(x, lift_y, w, h, 10 * layout["s"])

  py5.fill(*text_color)
  py5.text_size(font_size)
  py5.text_align(py5.CENTER, py5.CENTER)
  py5.text(label, x + w / 2.0, lift_y + h / 2.0)
  py5.text_align(py5.LEFT, py5.CENTER)


def draw_menu_card(card_id, x, y, w, h, title, subtitle, accent_color, light_bg):
  """Zeichnet eine Auswahlkarte im Hauptmenü mit farbigem Seitenbalken und Hover-Animation."""
  s = layout["s"]
  t = get_hover_amount(card_id, in_rect(py5.mouse_x, py5.mouse_y, x, y, w, h), speed=0.18)
  lift_y = y - 3.0 * t

  draw_soft_shadow(x, lift_y, w, h, 14 * s, intensity=int(12 + 14 * t))
  py5.fill(*blend_rgb(CARD_BG, light_bg, t))
  py5.stroke(*blend_rgb(BORDER_SOFT, accent_color, t))
  py5.stroke_weight(1.5 + 0.8 * t)
  py5.rect(x, lift_y, w, h, 14 * s)

  # Linker farbiger Akzentstreifen (mit abgerundeten linken Ecken)
  py5.no_stroke()
  py5.fill(*accent_color)
  py5.rect(x, lift_y, (10.0 + 4.0 * t) * s, h, 14 * s, 0, 0, 14 * s)

  py5.text_align(py5.LEFT, py5.CENTER)
  py5.fill(*TEXT_DARK)
  py5.text_size(20 * s)
  py5.text(title, x + 32 * s + 3 * t, lift_y + h * 0.36)

  py5.fill(*TEXT_MUTED)
  py5.text_size(14 * s)
  py5.text(subtitle, x + 32 * s + 3 * t, lift_y + h * 0.68)


def draw_header(title, accent_color):
  """Zeichnet die obere Navigationsleiste mit Farbpunkt, Seitentitel und Zurück-Button."""
  w, s, hh, mx = layout["w"], layout["s"], layout["header_h"], layout["margin_x"]

  py5.fill(*CARD_BG)
  py5.no_stroke()
  py5.rect(0, 0, w, hh)

  py5.stroke(*BORDER_SOFT)
  py5.stroke_weight(1.5)
  py5.line(0, hh, w, hh)

  py5.no_stroke()
  py5.fill(*accent_color)
  py5.ellipse(mx + 8 * s, hh / 2.0, 14 * s, 14 * s)

  py5.fill(*TEXT_DARK)
  py5.text_align(py5.LEFT, py5.CENTER)
  py5.text_size(21 * s)
  py5.text(title, mx + 26 * s, hh / 2.0)

  btn_w, btn_h = 180 * s, 40 * s
  draw_button("btn_back", w - mx - btn_w, (hh - btn_h) / 2.0, btn_w, btn_h, "Zurück zum Menü", BTN_NEUTRAL, TEXT_DARK, 15.5 * s)


def draw_info_banner(title, theory_text, accent_color, light_bg):
  """Zeichnet die Theorie-Infobox mit Überschrift und automatischem Zeilenumbruch."""
  s, x, y, w, h = layout["s"], layout["margin_x"], layout["banner_y"], layout["content_w"], layout["banner_h"]

  py5.fill(*light_bg)
  py5.stroke(*rgba(accent_color, 95))
  py5.stroke_weight(1.5)
  py5.rect(x, y, w, h, 12 * s)

  py5.no_stroke()
  py5.fill(*accent_color)
  py5.rect(x, y, 8 * s, h, 12 * s, 0, 0, 12 * s)

  py5.text_align(py5.LEFT, py5.TOP)
  py5.fill(*accent_color)
  py5.text_size(15.5 * s)
  py5.text(title, x + 22 * s, y + 11 * s)

  py5.fill(*TEXT_DARK)
  py5.text_size(14.5 * s)
  py5.text(theory_text, x + 22 * s, y + 35 * s, w - 42 * s, h - 40 * s)
  py5.text_align(py5.LEFT, py5.CENTER)


def draw_input_box(box_id, x, y, w, h, prefix, value, placeholder, is_active, accent_color):
  """Zeichnet ein Eingabefeld mit Label-Präfix, blinkendem Cursor und Wackel-Feedback."""
  s = layout["s"]
  focus_t = get_hover_amount(box_id, is_active, speed=0.25)

  # Sinusschwingung erzeugt ein kurzes horizontales Schütteln bei Fehleingaben
  shake_x = math.sin(shake_anim * 28.0) * 6.0 * s * shake_anim if (is_active and shake_anim > 0.0) else 0.0
  draw_x = x + shake_x

  py5.fill(*CARD_BG)
  py5.stroke(*blend_rgb(BORDER_SOFT, accent_color, focus_t))
  py5.stroke_weight(1.5 + 0.8 * focus_t)
  py5.rect(draw_x, y, w, h, 10 * s)

  py5.no_stroke()
  py5.text_align(py5.LEFT, py5.CENTER)
  py5.text_size(17.5 * s)

  offset = 0.0
  if prefix:
    py5.fill(*TEXT_MUTED)
    py5.text(prefix, draw_x + 15 * s, y + h / 2.0)
    offset = py5.text_width(prefix) + 8 * s

  # Cursor blinkt im 30-Frame-Takt (ca. 0.5 Sekunden an / 0.5 Sekunden aus)
  cursor = "|" if (is_active and py5.frame_count % 60 < 30) else ""
  if value or is_active:
    py5.fill(*TEXT_DARK)
    py5.text(value + cursor, draw_x + 15 * s + offset, y + h / 2.0)
  else:
    py5.fill(165, 172, 184)
    py5.text(placeholder, draw_x + 15 * s + offset, y + h / 2.0)


def draw_scrollbar():
  """Zeichnet rechts im Baum-Container einen proportionalen Scrollbalken."""
  if max_scroll_y <= 0:
    return  # Kein Scrollbalken nötig, wenn der gesamte Baum sichtbar ist

  s = layout["s"]
  track_x = layout["tree_x"] + layout["tree_w"] - 16 * s
  track_y = layout["tree_y"] + layout["tree_header_h"] + 10 * s
  track_w = 7 * s
  track_h = layout["tree_h"] - layout["tree_header_h"] - 20 * s

  # Graue Hintergrund-Schiene
  py5.no_stroke()
  py5.fill(232, 236, 242)
  py5.rect(track_x, track_y, track_w, track_h, 4 * s)

  # Blauer Schieberegler (Thumb) proportional zur sichtbaren Fläche
  thumb_h = max(32 * s, track_h * (layout["tree_h"] / (layout["tree_h"] + max_scroll_y)))
  scroll_ratio = clamp(-tree_scroll_y / max_scroll_y, 0.0, 1.0)
  thumb_y = track_y + (track_h - thumb_h) * scroll_ratio

  py5.fill(*THEMES["prim"][0])
  py5.rect(track_x, thumb_y, track_w, thumb_h, 4 * s)


def draw_tree_viewport_header():
  """Zeichnet die Titelzeile des Faktorbaum-Bereichs inklusive Farb-Legende."""
  s, tx, ty, tw, thh = layout["s"], layout["tree_x"], layout["tree_y"], layout["tree_w"], layout["tree_header_h"]

  py5.no_stroke()
  py5.fill(*CARD_BG)
  py5.rect(tx + 1, ty + 1, tw - 2, thh - 1, 11 * s, 11 * s, 0, 0)

  py5.stroke(*BORDER_SOFT)
  py5.stroke_weight(1)
  py5.line(tx, ty + thh, tx + tw, ty + thh)

  py5.no_stroke()
  py5.fill(*THEMES["prim"][0])
  py5.text_align(py5.LEFT, py5.CENTER)
  py5.text_size(14.5 * s)
  py5.text("Darstellung: Primfaktorbaum (Zerlegung von oben nach unten)", tx + 18 * s, ty + thh / 2.0)

  # Legende von rechts nach links aufbauen
  legend_items = [
      (THEMES["ggt"][0], "Primzahl (Blatt)"),
      (THEMES["prim"][0], "Zerlegt"),
      ((218, 223, 230), "Noch zerlegbar"),
  ]
  py5.text_size(12.5 * s)
  cursor_x = tx + tw - 20 * s
  for col, label in legend_items:
    cursor_x -= py5.text_width(label)
    py5.fill(*TEXT_MUTED)
    py5.text(label, cursor_x, ty + thh / 2.0)
    cursor_x -= 14 * s
    py5.fill(*col)
    py5.ellipse(cursor_x, ty + thh / 2.0, 11 * s, 11 * s)
    cursor_x -= 22 * s


# ==============================================================================
# 8. ZEICHENFUNKTIONEN FÜR DIE EINZELNEN SEITEN
# ==============================================================================

def draw_menu():
  """Zeichnet den Startbildschirm mit Haupttitel und den vier Themenkarten."""
  w, h, s = layout["w"], layout["h"], layout["s"]

  py5.text_align(py5.CENTER, py5.CENTER)
  py5.fill(*TEXT_DARK)
  py5.text_size(34 * s)
  py5.text("Mathe-Tool-Rechner", w / 2.0, h * 0.125)

  py5.fill(*TEXT_MUTED)
  py5.text_size(17 * s)
  py5.text("Wähle ein Tool per Klick oder Taste (1, 2, 3, 4):", w / 2.0, h * 0.18)

  card_w = min(650 * s, w - 80)
  card_h = 88 * s
  card_x = (w - card_w) / 2.0
  start_y = h * 0.235
  gap_y = 20 * s

  cards = [
      ("prim",     "1. Primfaktorzerlegung", "Zahlen Schritt für Schritt als Primfaktorbaum zerlegen"),
      ("ggt",      "2. Grösster gemeinsamer Teiler (ggT)", "Den grössten gemeinsamen Teiler zweier Zahlen bestimmen"),
      ("kgv",      "3. Kleinstes gemeinsames Vielfaches (kgV)", "Das kleinste gemeinsame Vielfache zweier Zahlen finden"),
      ("uebungen", "4. Übungen: ggT & kgV trainieren", "Zufällige Aufgaben lösen, Schwierigkeit wählen & Rechner-Hilfe nutzen"),
  ]

  for idx, (key, title, sub) in enumerate(cards):
    acc, lbg = THEMES[key]
    draw_menu_card(f"menu_{idx}", card_x, start_y + idx * (card_h + gap_y), card_w, card_h, title, sub, acc, lbg)


# [KI-Hinweis: Rekursive Baum-Layout-Berechnung und animiertes Zeichnen mit Bezier-Ästen]
def position_tree(node, left, right, y, dy):
  """Weist jedem Knoten rekursiv seine X- und Y-Koordinaten im Bereich [left, right] zu."""
  if node is None:
    return

  node.x = (left + right) / 2.0  # Knoten wird mittig über seinem Teilbereich platziert
  node.y = y

  if node.left is not None and node.right is not None:
    # Teilbereich proportional zur Anzahl der Blätter aufteilen, damit sich Äste nie kreuzen
    split = left + (right - left) * (count_leaves(node.left) / count_leaves(node))
    position_tree(node.left, left, split, y + dy, dy)
    position_tree(node.right, split, right, y + dy, dy)


def draw_curved_branch(x1, y1, x2, y2, progress, s):
  """Zeichnet eine S-förmig geschwungene Bezier-Linie, die animiert von (x1,y1) nach (x2,y2) wächst."""
  t = ease_out_cubic(progress)
  cur_x2 = x1 + (x2 - x1) * t
  cur_y2 = y1 + (y2 - y1) * t
  mid_y = y1 + (cur_y2 - y1) * 0.52

  py5.no_fill()
  py5.stroke(176, 185, 198, int(255 * t))
  py5.stroke_weight(2.2 * s)
  py5.bezier(x1, y1, x1, mid_y, cur_x2, mid_y, cur_x2, cur_y2)


def draw_factor_node(node, reveal_step, offset_y, node_d, s):
  """Zeichnet den Faktorbaum rekursiv mit Pop-In-Animation bis zur Ebene 'reveal_step'."""
  if node is None:
    return

  node.anim = min(1.0, node.anim + 0.065)
  pop_scale = ease_out_back(node.anim)
  alpha = int(255 * clamp(node.anim * 1.4, 0.0, 1.0))
  draw_y = node.y + offset_y  # Aktuelle Scroll-Verschiebung einrechnen

  # Wenn diese Ebene bereits aufgedeckt wurde, zuerst die Äste zu den Kindern zeichnen
  child_anim_avg = 0.0
  if node.left is not None and node.right is not None and reveal_step > 0:
    node.left.anim = min(1.0, node.left.anim + 0.065)
    node.right.anim = min(1.0, node.right.anim + 0.065)
    draw_curved_branch(node.x, draw_y, node.left.x, node.left.y + offset_y, node.left.anim, s)
    draw_curved_branch(node.x, draw_y, node.right.x, node.right.y + offset_y, node.right.anim, s)
    child_anim_avg = (node.left.anim + node.right.anim) * 0.5

  # Kreisfarbe bestimmen: Grün = Primzahl, Blau = bereits zerlegt, Hellgrau = noch zerlegbar
  if is_prime(node.value):
    fill_col, text_col = THEMES["ggt"][0], (255, 255, 255)
  elif reveal_step > 0:
    fill_col = blend_rgb((218, 223, 230), THEMES["prim"][0], child_anim_avg)
    text_col = blend_rgb(TEXT_DARK, (255, 255, 255), child_anim_avg)
  else:
    fill_col, text_col = (218, 223, 230), TEXT_DARK

  cur_d = node_d * pop_scale

  # Weicher Schatten + gefüllter Kreis mit weissem Rand
  py5.no_stroke()
  py5.fill(30, 41, 59, int(20 * (alpha / 255.0)))
  py5.ellipse(node.x, draw_y + 2.5 * s, cur_d, cur_d)

  py5.fill(*rgba(fill_col, alpha))
  py5.stroke(*rgba(CARD_BG, alpha))
  py5.stroke_weight(2.6 * s)
  py5.ellipse(node.x, draw_y, cur_d, cur_d)

  # Zahlenwert zentriert in den Kreis schreiben (bei grossen Zahlen Schrift verkleinern)
  val_str = str(node.value)
  digit_factor = 1.0 if len(val_str) <= 3 else (0.78 if len(val_str) <= 5 else 0.62)
  py5.fill(*rgba(text_col, alpha))
  py5.no_stroke()
  py5.text_size(max(10.0, cur_d * 0.34 * digit_factor))
  py5.text_align(py5.CENTER, py5.CENTER)
  py5.text(val_str, node.x, draw_y)

  # Rekursiver Aufruf für den linken und rechten Teilbaum
  if reveal_step > 0:
    draw_factor_node(node.left, reveal_step - 1, offset_y, node_d, s)
    draw_factor_node(node.right, reveal_step - 1, offset_y, node_d, s)


def draw_prim():
  """Zeichnet die gesamte Unterseite für die schrittweise Primfaktorzerlegung."""
  global last_tree_sig, max_scroll_y, target_scroll_y

  s, mx, cy, ch = layout["s"], layout["margin_x"], layout["controls_y"], layout["control_h"]
  tx, ty, tw, th, thh = layout["tree_x"], layout["tree_y"], layout["tree_w"], layout["tree_h"], layout["tree_header_h"]
  accent, light_bg = THEMES["prim"]

  draw_info_banner(
      "Theorie: Was ist ein Primfaktorbaum?",
      "Jede Zahl (ausser 1) lässt sich als Mal-Rechnung aus Primzahlen schreiben. "
      "Im Primfaktorbaum wird die Zahl von oben nach unten schrittweise in Teiler aufgespalten, "
      "bis an allen Ästen nur noch Primzahlen (grüne Blätter) stehen.",
      accent, light_bg
  )

  # Eingabefeld und Aktions-Buttons zeichnen
  inp_w = min(380 * s, layout["content_w"] * 0.42)
  btn_calc_w = 145 * s
  draw_input_box("inp_prim", mx, cy, inp_w, ch, "", input_text, "Zahl eingeben (z.B. 128)...", True, accent)
  draw_button("btn_prim_calc", mx + inp_w + 14 * s, cy, btn_calc_w, ch, "Berechnen", accent, (255, 255, 255), 16.5 * s)

  if number is not None and current_step < len(factor_steps):
    draw_button("btn_prim_step", mx + inp_w + btn_calc_w + 28 * s, cy, 185 * s, ch, "Nächster Schritt", BTN_NEUTRAL, TEXT_DARK, 16.5 * s)

  py5.text_align(py5.LEFT, py5.CENTER)
  py5.fill(*TEXT_MUTED)
  py5.text_size(15.5 * s)
  py5.text(message, mx, layout["status_y"])

  # Rahmen-Box für den Primfaktorbaum zeichnen
  draw_soft_shadow(tx, ty, tw, th, 12 * s, intensity=12)
  py5.fill(250, 251, 253)
  py5.stroke(*BORDER_SOFT)
  py5.stroke_weight(1.5)
  py5.rect(tx, ty, tw, th, 12 * s)
  draw_tree_viewport_header()

  # Baum-Koordinaten nur dann neu berechnen, wenn sich die Fenstergrösse geändert hat
  node_d = get_tree_node_diameter(tw, s)
  if number is not None and current_tree is not None:
    sig = (round(tx, 1), round(tw, 1), round(layout["tree_start_y"], 1), round(layout["level_dy"], 1))
    if sig != last_tree_sig:
      pad = max(36.0 * s, node_d * 0.7)
      position_tree(current_tree, tx + pad, tx + tw - pad - 14 * s, layout["tree_start_y"], layout["level_dy"])
      max_scroll_y = get_tree_max_scroll(ty, th, layout["tree_start_y"], node_d)
      target_scroll_y = clamp(target_scroll_y, -max_scroll_y, 0.0)
      last_tree_sig = sig

    # py5.clip verhindert, dass der gescrollte Baum über den Rand der Box hinausgezeichnet wird
    py5.clip(tx + 2, ty + thh + 1, tw - 4, th - thh - 3)
    draw_factor_node(current_tree, current_step, tree_scroll_y, node_d, s)
    py5.no_clip()
    draw_scrollbar()

  # Untere Ergebnisleiste mit der vollständigen Primfaktorzerlegung als Produkt
  if number is not None and number >= 2:
    fy, fh = layout["footer_y"], layout["footer_h"]
    draw_soft_shadow(mx, fy, layout["content_w"], fh, 12 * s, intensity=10)
    py5.fill(*CARD_BG)
    py5.stroke(*BORDER_SOFT)
    py5.stroke_weight(1.5)
    py5.rect(mx, fy, layout["content_w"], fh, 12 * s)

    py5.no_stroke()
    py5.text_align(py5.LEFT, py5.CENTER)
    py5.fill(*TEXT_MUTED)
    py5.text_size(16.5 * s)
    label_txt = "Primfaktorzerlegung:"
    py5.text(label_txt, mx + 22 * s, fy + fh / 2.0)

    py5.fill(*THEMES["ggt"][0])
    py5.text_size(19 * s)
    py5.text(f"{number} = {format_factors(get_prime_factors(number))}", mx + 38 * s + py5.text_width(label_txt), fy + fh / 2.0)


# [KI-Hinweis: Grafische Darstellung der Primfaktoren als abgerundete Badges]
def draw_factor_pills(start_x, center_y, max_x, factors, mask, accent_color, anim_t, s):
  """Zeichnet eine Liste von Primfaktoren als farbige Badges nebeneinander."""
  if not factors:
    return

  # Ausweichdarstellung als reiner Text bei extrem vielen Faktoren oder schmalem Fenster
  if len(factors) > 15 or (max_x - start_x) < 180 * s:
    py5.fill(*TEXT_DARK)
    py5.text_size(16.5 * s)
    py5.text_align(py5.LEFT, py5.CENTER)
    py5.text(format_factors(factors), start_x, center_y)
    return

  cx = start_x
  pill_h = 28 * s
  py5.text_size(15 * s)

  for idx, (f, is_hl) in enumerate(zip(factors, mask)):
    item_t = clamp((anim_t - idx * 0.04) * 2.2, 0.0, 1.0)
    scale = ease_out_back(item_t)
    alpha = int(255 * item_t)

    txt = str(f)
    pill_w = max(28 * s, py5.text_width(txt) + 16 * s)
    if cx + pill_w > max_x:
      break

    # Ausgewählte Faktoren (is_hl=True) farbig hervorheben, übrige dezent grau darstellen
    bg = accent_color if is_hl else (238, 241, 246)
    fg = (255, 255, 255) if is_hl else TEXT_MUTED

    cur_w, cur_h = pill_w * scale, pill_h * scale
    py5.no_stroke()
    py5.fill(*rgba(bg, alpha))
    py5.rect(cx + (pill_w - cur_w) / 2.0, center_y - cur_h / 2.0, cur_w, cur_h, 7 * s)

    py5.fill(*rgba(fg, alpha))
    py5.text_align(py5.CENTER, py5.CENTER)
    py5.text(txt, cx + pill_w / 2.0, center_y)
    cx += pill_w + 6 * s

    if idx < len(factors) - 1 and cx + 18 * s < max_x:
      py5.fill(*rgba(TEXT_MUTED, alpha))
      py5.text("×", cx + 6 * s, center_y)
      cx += 18 * s

  py5.text_align(py5.LEFT, py5.CENTER)


def draw_ggt_kgv():
  """Zeichnet die Unterseite für ggT oder kgV inklusive Badges und schriftlicher Herleitung."""
  s, mx, cw, cy, ch = layout["s"], layout["margin_x"], layout["content_w"], layout["controls_y"], layout["control_h"]
  accent, light_bg = THEMES[mode]

  if mode == "ggt":
    draw_info_banner(
        "Theorie: Was ist der ggT?",
        "Der ggT ist die grösste Zahl, durch die beide Zahlen ohne Rest teilbar sind. "
        "Tipp mit Primfaktoren: Zerlege beide Zahlen und multipliziere alle Primfaktoren, "
        "die in beiden Zerlegungen gleichzeitig vorkommen.",
        accent, light_bg
    )
  else:
    draw_info_banner(
        "Theorie: Was ist das kgV?",
        "Das kgV ist die kleinste Zahl, die in der Malreihe von beiden Zahlen vorkommt. "
        "Tipp mit Primfaktoren: Nimm jeden vorkommenden Primfaktor so oft, "
        "wie er maximal in einer der beiden Zahlen steckt.",
        accent, light_bg
    )

  # Zwei Eingabefelder nebeneinander + Berechnen-Button
  btn_w, gap = 160 * s, 16 * s
  field_w = (cw - btn_w - 2 * gap) / 2.0
  draw_input_box("inp_a", mx, cy, field_w, ch, "Zahl 1:", input_a, "z.B. 24", active_field == 0, accent)
  draw_input_box("inp_b", mx + field_w + gap, cy, field_w, ch, "Zahl 2:", input_b, "z.B. 36", active_field == 1, accent)
  draw_button("btn_pair_calc", mx + 2 * (field_w + gap), cy, btn_w, ch, "Berechnen", accent, (255, 255, 255), 16.5 * s)

  py5.text_align(py5.LEFT, py5.CENTER)
  py5.fill(*TEXT_MUTED)
  py5.text_size(15.5 * s)
  py5.text(pair_message, mx, layout["status_y"])

  if num_a is not None and num_b is not None:
    greatest = math.gcd(num_a, num_b)
    result = greatest if mode == "ggt" else abs(num_a * num_b) // greatest
    op_label = "ggT" if mode == "ggt" else "kgV"

    ry, rh = layout["result_y"], layout["result_h"]
    py5.push_matrix()
    py5.translate(0, (1.0 - ease_out_cubic(result_anim)) * 14.0 * s)

    # Weisse Ergebniskarte mit farbigem Seitenstreifen zeichnen
    draw_soft_shadow(mx, ry, cw, rh, 14 * s, intensity=14)
    py5.fill(*CARD_BG)
    py5.stroke(*BORDER_SOFT)
    py5.stroke_weight(1.5)
    py5.rect(mx, ry, cw, rh, 14 * s)

    py5.no_stroke()
    py5.fill(*accent)
    py5.rect(mx, ry, 8 * s, rh, 14 * s, 0, 0, 14 * s)

    inner_x = mx + 30 * s
    inner_right = mx + cw - 28 * s

    # Endergebnis gross darstellen
    py5.text_align(py5.LEFT, py5.CENTER)
    py5.fill(*TEXT_DARK)
    py5.text_size(28 * s)
    py5.text(f"{op_label}({num_a}, {num_b}) = {result}", inner_x, ry + 44 * s)

    line_y = ry + 84 * s
    py5.stroke(*BORDER_SOFT)
    py5.stroke_weight(1)
    py5.line(inner_x, line_y, inner_right, line_y)

    # [KI-Hinweis: Korrektur der Textfarbe vor dem Zeichnen der zweiten Primfaktorzeile]
    factors_a, factors_b = get_prime_factors(num_a), get_prime_factors(num_b)
    mask_a, mask_b = get_highlighted_factor_masks(factors_a, factors_b, mode)
    lbl_a, lbl_b = f"Primfaktorzerlegung von {num_a}:", f"Primfaktorzerlegung von {num_b}:"

    py5.no_stroke()
    py5.text_size(16.5 * s)
    label_col_w = max(py5.text_width(lbl_a), py5.text_width(lbl_b)) + 18 * s

    for row_idx, (lbl, facs, mask) in enumerate([(lbl_a, factors_a, mask_a), (lbl_b, factors_b, mask_b)]):
      row_y = line_y + (30 + row_idx * 38) * s
      py5.fill(*TEXT_DARK)       # Wichtig: Textfarbe vor jeder Zeile explizit auf Dunkel setzen
      py5.text_size(16.5 * s)    # Schriftgrösse nach draw_factor_pills wiederherstellen
      py5.text(lbl, inner_x, row_y)
      draw_factor_pills(inner_x + label_col_w, row_y, inner_right, facs, mask, accent, result_anim, s)

    # Farbige Box für die 3-stufige schriftliche Herleitung
    box_x, box_y = inner_x, line_y + 98 * s
    box_w = inner_right - inner_x
    box_h = max(165 * s, (ry + rh) - box_y - 22 * s)

    py5.fill(*light_bg)
    py5.stroke(*rgba(accent, 95))
    py5.stroke_weight(1.5)
    py5.rect(box_x, box_y, box_w, box_h, 12 * s)

    py5.no_stroke()
    py5.text_align(py5.LEFT, py5.TOP)
    py5.fill(*accent)
    py5.text_size(16.5 * s)
    py5.text(f"Schriftliche Herleitung: Von den Primfaktoren zum {op_label}", box_x + 20 * s, box_y + 15 * s)

    # Die 3 Herleitungsschritte zeitlich gestaffelt einblenden
    steps = get_derivation_steps(num_a, num_b, mode, result)
    step_styles = [
        (0.15, TEXT_DARK, 14.5 * s, 0.0, 8 * s),
        (0.35, TEXT_DARK, 15.5 * s, 1.05, 0.0),
        (0.55, accent,    17.5 * s, 2.02, 0.0),
    ]
    step_area_top = box_y + 46 * s
    step_span = (box_h - 54 * s) / 3.0

    for text_str, (delay, col, fsize, y_mult, extra_h) in zip(steps, step_styles):
      alpha = int(255 * clamp((result_anim - delay) * 2.5, 0.0, 1.0))
      py5.fill(*rgba(col, alpha))
      py5.text_size(fsize)
      py5.text(text_str, box_x + 20 * s, step_area_top + step_span * y_mult, box_w - 40 * s, step_span + extra_h)

    py5.text_align(py5.LEFT, py5.CENTER)
    py5.pop_matrix()


# [KI-Hinweis: Komplette Übungsseite mit Schwierigkeitsstufen, Punktestand und Rechner-Hilfe]
def draw_uebungen():
  """Zeichnet die Übungsseite mit Schwierigkeitswahl, Zufallsaufgabe und aufklappbarer Rechner-Hilfe."""
  s, mx, cw, hh = layout["s"], layout["margin_x"], layout["content_w"], layout["header_h"]
  accent, _ = THEMES["uebungen"]
  task_accent = THEMES[ex_type][0]  # Grün bei ggT-Aufgabe, Lavendel bei kgV-Aufgabe

  # --- 1. Obere Steuerleiste: Schwierigkeitsstufen & Punktestand ---
  bar_y = hh + 18 * s
  bar_h = 44 * s

  py5.fill(*TEXT_MUTED)
  py5.text_align(py5.LEFT, py5.CENTER)
  py5.text_size(15.5 * s)
  py5.text("Schwierigkeit:", mx, bar_y + bar_h / 2.0)

  diff_x, diff_w, diff_gap = mx + 125 * s, 105 * s, 10 * s
  for idx, (diff_key, diff_label) in enumerate([("leicht", "Leicht"), ("mittel", "Mittel"), ("schwer", "Schwer")]):
    is_sel = (ex_difficulty == diff_key)
    draw_button(
        f"btn_diff_{diff_key}",
        diff_x + idx * (diff_w + diff_gap), bar_y, diff_w, bar_h,
        diff_label, accent if is_sel else BTN_NEUTRAL, (255, 255, 255) if is_sel else TEXT_DARK, 15 * s
    )

  # Gelöste Aufgaben und aktuelle Serie oben rechts anzeigen
  py5.fill(*TEXT_DARK)
  py5.text_align(py5.RIGHT, py5.CENTER)
  py5.text_size(15.5 * s)
  py5.text(f"Gelöst: {ex_solved}   |   Serie: {ex_streak}", mx + cw, bar_y + bar_h / 2.0)
  py5.text_align(py5.LEFT, py5.CENTER)

  # --- 2. Hauptkarte mit Aufgabenstellung, Eingabefeld und Aktions-Buttons ---
  card_y = bar_y + bar_h + 18 * s
  card_h = layout["h"] - card_y - 22 * s

  draw_soft_shadow(mx, card_y, cw, card_h, 14 * s, intensity=14)
  py5.fill(*CARD_BG)
  py5.stroke(*BORDER_SOFT)
  py5.stroke_weight(1.5)
  py5.rect(mx, card_y, cw, card_h, 14 * s)

  # Linker farbiger Akzentstreifen passend zur Aufgabenart (ggT oder kgV)
  py5.no_stroke()
  py5.fill(*task_accent)
  py5.rect(mx, card_y, 8 * s, card_h, 14 * s, 0, 0, 14 * s)

  inner_x = mx + 30 * s
  inner_right = mx + cw - 28 * s

  badge_txt = "AUFGABE: GRÖSSTER GEMEINSAMER TEILER (ggT)" if ex_type == "ggt" else "AUFGABE: KLEINSTES GEMEINSAMES VIELFACHES (kgV)"
  py5.fill(*task_accent)
  py5.text_size(13.5 * s)
  py5.text(badge_txt, inner_x, card_y + 28 * s)

  op_label = "ggT" if ex_type == "ggt" else "kgV"
  py5.fill(*TEXT_DARK)
  py5.text_size(30 * s)
  py5.text(f"Bestimme:   {op_label}({ex_a}, {ex_b})  =  ?", inner_x, card_y + 72 * s)

  # Eingabefeld sowie Buttons "Prüfen", "Neue Aufgabe" und "Rechner (Hilfe)"
  ctrl_y, ctrl_h = card_y + 114 * s, 48 * s
  inp_w = min(260 * s, cw * 0.28)

  # Rahmenfarbe wechselt nach dem Prüfen auf Grün (richtig) oder Rot (falsch)
  box_accent = THEMES["ggt"][0] if ex_status is True else ((205, 82, 82) if ex_status is False else task_accent)
  draw_input_box("inp_ex", inner_x, ctrl_y, inp_w, ctrl_h, "Lösung:", ex_input, "Zahl...", True, box_accent)

  btn_check_x, btn_check_w = inner_x + inp_w + 14 * s, 135 * s
  draw_button("btn_ex_check", btn_check_x, ctrl_y, btn_check_w, ctrl_h, "Prüfen", task_accent, (255, 255, 255), 16 * s)

  btn_next_x, btn_next_w = btn_check_x + btn_check_w + 12 * s, 165 * s
  draw_button("btn_ex_next", btn_next_x, ctrl_y, btn_next_w, ctrl_h, "Neue Aufgabe", BTN_NEUTRAL, TEXT_DARK, 15.5 * s)

  btn_help_w = 185 * s
  btn_help_x = inner_right - btn_help_w
  help_bg = THEMES["prim"][0] if ex_show_helper else THEMES["prim"][1]
  help_fg = (255, 255, 255) if ex_show_helper else THEMES["prim"][0]
  help_lbl = "Rechner schliessen" if ex_show_helper else "Rechner (Hilfe)"
  draw_button("btn_ex_help", btn_help_x, ctrl_y, btn_help_w, ctrl_h, help_lbl, help_bg, help_fg, 15.5 * s)

  # Feedback- oder Hinweiszeile unterhalb der Eingabe
  fb_y = ctrl_y + ctrl_h + 26 * s
  if ex_feedback:
    fb_col = THEMES["ggt"][0] if ex_status is True else ((195, 72, 72) if ex_status is False else TEXT_MUTED)
    py5.fill(*fb_col)
    py5.text_size(16.5 * s)
    py5.text(ex_feedback, inner_x, fb_y)
  else:
    py5.fill(*TEXT_MUTED)
    py5.text_size(15 * s)
    py5.text("Tipp: Drücke Enter zum Prüfen. Brauchst du die Primfaktorzerlegung? Klicke auf «Rechner (Hilfe)».", inner_x, fb_y)

  # --- 3. Aufklappbarer Hilfebereich: Primfaktorzerlegung beider Zahlen als Denkhilfe ---
  if ex_show_helper:
    help_y = fb_y + 28 * s
    help_w = inner_right - inner_x
    help_h = max(175 * s, (card_y + card_h) - help_y - 22 * s)
    prim_accent, prim_light = THEMES["prim"]

    py5.push_matrix()
    py5.translate(0, (1.0 - ease_out_cubic(ex_helper_anim)) * 10.0 * s)

    py5.fill(*prim_light)
    py5.stroke(*rgba(prim_accent, 100))
    py5.stroke_weight(1.5)
    py5.rect(inner_x, help_y, help_w, help_h, 12 * s)

    py5.no_stroke()
    py5.fill(*prim_accent)
    py5.text_align(py5.LEFT, py5.TOP)
    py5.text_size(16 * s)
    py5.text(f"Rechner-Hilfe: Primfaktorzerlegung von {ex_a} und {ex_b}", inner_x + 20 * s, help_y + 14 * s)

    # Primfaktoren berechnen; farbig markiert werden sie erst nach richtiger Lösung (sonst neutral)
    facs_a, facs_b = get_prime_factors(ex_a), get_prime_factors(ex_b)
    if ex_status is True:
      mask_a, mask_b = get_highlighted_factor_masks(facs_a, facs_b, ex_type)
    else:
      mask_a, mask_b = [False] * len(facs_a), [False] * len(facs_b)

    lbl_a, lbl_b = f"Primfaktoren von {ex_a}:", f"Primfaktoren von {ex_b}:"
    py5.text_size(16 * s)
    col_w = max(py5.text_width(lbl_a), py5.text_width(lbl_b)) + 18 * s

    py5.text_align(py5.LEFT, py5.CENTER)
    for row_idx, (lbl, facs, mask) in enumerate([(lbl_a, facs_a, mask_a), (lbl_b, facs_b, mask_b)]):
      ry = help_y + (58 + row_idx * 38) * s
      py5.fill(*TEXT_DARK)
      py5.text_size(16 * s)
      py5.text(lbl, inner_x + 20 * s, ry)
      draw_factor_pills(inner_x + 20 * s + col_w, ry, inner_x + help_w - 20 * s, facs, mask, task_accent, ex_helper_anim, s)

    # Passende Merkregel am unteren Rand der Hilfe-Box anzeigen
    hint_txt = (
        "Merkregel ggT: Multipliziere alle Primfaktoren, die in BEIDEN Zahlen gleichzeitig vorkommen."
        if ex_type == "ggt" else
        "Merkregel kgV: Nimm jeden vorkommenden Primfaktor so oft, wie er MAXIMAL in einer der Zahlen steckt."
    )
    py5.fill(*TEXT_MUTED)
    py5.text_align(py5.LEFT, py5.TOP)
    py5.text_size(14.5 * s)
    py5.text(hint_txt, inner_x + 20 * s, help_y + help_h - 46 * s, help_w - 40 * s, 40 * s)

    py5.text_align(py5.LEFT, py5.CENTER)
    py5.pop_matrix()


# ==============================================================================
# 9. MAUS- UND TASTATURSTEUERUNG
# ==============================================================================

def mouse_pressed():
  """Wird von py5 bei jedem linken Mausklick aufgerufen und prüft alle anklickbaren Flächen."""
  global active_field, is_pressing_tree, has_dragged_tree, press_y, drag_start_scroll
  global ex_difficulty, ex_show_helper, ex_helper_anim

  w, h, s, mx, hh = layout["w"], layout["h"], layout["s"], layout["margin_x"], layout["header_h"]

  # 1. Klicks auf die vier Auswahlkarten im Hauptmenü prüfen
  if mode == "menu":
    card_w, card_h = min(650 * s, w - 80), 88 * s
    card_x = (w - card_w) / 2.0
    for idx, target_mode in enumerate(["prim", "ggt", "kgv", "uebungen"]):
      if in_rect(py5.mouse_x, py5.mouse_y, card_x, h * 0.235 + idx * (card_h + 20 * s), card_w, card_h):
        reset_mode(target_mode)
        return
    return

  # 2. Klick auf den Zurück-Button oben rechts in der Kopfleiste prüfen
  btn_w, btn_h = 180 * s, 40 * s
  if in_rect(py5.mouse_x, py5.mouse_y, w - mx - btn_w, (hh - btn_h) / 2.0, btn_w, btn_h):
    reset_mode("menu")
    return

  cy, ch = layout["controls_y"], layout["control_h"]

  # 3. Klicks auf der Unterseite "Primfaktorzerlegung"
  if mode == "prim":
    inp_w, btn_calc_w = min(380 * s, layout["content_w"] * 0.42), 145 * s
    if in_rect(py5.mouse_x, py5.mouse_y, mx + inp_w + 14 * s, cy, btn_calc_w, ch):
      calculate_number()
      return

    step_x = mx + inp_w + btn_calc_w + 28 * s
    if number is not None and current_step < len(factor_steps) and in_rect(py5.mouse_x, py5.mouse_y, step_x, cy, 185 * s, ch):
      advance_prim_step()
      return

    # Klick im Baum-Feld starten (entscheidet beim Loslassen zwischen Klick-Schritt und Ziehen)
    if in_rect(py5.mouse_x, py5.mouse_y, layout["tree_x"], layout["tree_y"] + layout["tree_header_h"], layout["tree_w"], layout["tree_h"] - layout["tree_header_h"]):
      is_pressing_tree = True
      has_dragged_tree = False
      press_y = py5.mouse_y
      drag_start_scroll = target_scroll_y

  # 4. Klicks auf den Unterseiten "ggT" und "kgV"
  elif mode in ("ggt", "kgv"):
    btn_w, gap = 160 * s, 16 * s
    field_w = (layout["content_w"] - btn_w - 2 * gap) / 2.0
    if in_rect(py5.mouse_x, py5.mouse_y, mx, cy, field_w, ch):
      active_field = 0
    elif in_rect(py5.mouse_x, py5.mouse_y, mx + field_w + gap, cy, field_w, ch):
      active_field = 1
    elif in_rect(py5.mouse_x, py5.mouse_y, mx + 2 * (field_w + gap), cy, btn_w, ch):
      calculate_pair()

  # 5. Klicks auf der Unterseite "Übungen"
  elif mode == "uebungen":
    cw = layout["content_w"]
    bar_y, bar_h = hh + 18 * s, 44 * s

    # Schwierigkeitsstufe umschalten
    diff_x, diff_w, diff_gap = mx + 125 * s, 105 * s, 10 * s
    for idx, diff_key in enumerate(["leicht", "mittel", "schwer"]):
      if in_rect(py5.mouse_x, py5.mouse_y, diff_x + idx * (diff_w + diff_gap), bar_y, diff_w, bar_h):
        ex_difficulty = diff_key
        generate_exercise()
        return

    # Aktions-Buttons: Prüfen, Neue Aufgabe oder Rechner (Hilfe)
    card_y = bar_y + bar_h + 18 * s
    inner_x = mx + 30 * s
    inner_right = mx + cw - 28 * s
    ctrl_y, ctrl_h = card_y + 114 * s, 48 * s
    inp_w = min(260 * s, cw * 0.28)
    btn_check_x, btn_check_w = inner_x + inp_w + 14 * s, 135 * s
    btn_next_x, btn_next_w = btn_check_x + btn_check_w + 12 * s, 165 * s
    btn_help_w = 185 * s
    btn_help_x = inner_right - btn_help_w

    if in_rect(py5.mouse_x, py5.mouse_y, btn_check_x, ctrl_y, btn_check_w, ctrl_h):
      check_exercise_answer()
    elif in_rect(py5.mouse_x, py5.mouse_y, btn_next_x, ctrl_y, btn_next_w, ctrl_h):
      generate_exercise()
    elif in_rect(py5.mouse_x, py5.mouse_y, btn_help_x, ctrl_y, btn_help_w, ctrl_h):
      ex_show_helper = not ex_show_helper
      if ex_show_helper:
        ex_helper_anim = 0.0


def mouse_dragged():
  """Scrollt den Primfaktorbaum direkt mit der Maus, wenn die Taste gedrückt gehalten wird."""
  global target_scroll_y, tree_scroll_y, has_dragged_tree

  if mode == "prim" and is_pressing_tree and max_scroll_y > 0:
    delta_y = py5.mouse_y - press_y
    if abs(delta_y) > 4:
      has_dragged_tree = True
    target_scroll_y = tree_scroll_y = clamp(drag_start_scroll + delta_y, -max_scroll_y, 0.0)


def mouse_released():
  """Deckt den nächsten Schritt im Faktorbaum auf, sofern die Maus nicht gezogen wurde."""
  global is_pressing_tree, has_dragged_tree

  if mode == "prim" and is_pressing_tree:
    if not has_dragged_tree:
      advance_prim_step()
    is_pressing_tree = has_dragged_tree = False


def mouse_wheel(event):
  """Scrollt den Primfaktorbaum weich beim Drehen des Mausrads."""
  global target_scroll_y

  if mode == "prim" and max_scroll_y > 0:
    target_scroll_y = clamp(target_scroll_y - event.get_count() * 52.0, -max_scroll_y, 0.0)


def key_pressed():
  """Verarbeitet alle Tastatureingaben wie Ziffern, Enter, Tab, Backspace, Leertaste und Pfeile."""
  global input_text, input_a, input_b, active_field, target_scroll_y, ex_input

  # Pfeiltasten hoch/runter zum vertikalen Scrollen im Primfaktorbaum
  if mode == "prim" and max_scroll_y > 0 and py5.key_code in (py5.UP, py5.DOWN):
    step = 55.0 if py5.key_code == py5.UP else -55.0
    target_scroll_y = clamp(target_scroll_y + step, -max_scroll_y, 0.0)
    return

  # Sondertasten ohne Zeichenwert (z.B. Shift, Ctrl, Alt) ignorieren
  if not isinstance(py5.key, str):
    return

  # Schnellwahl im Hauptmenü über die Zifferntasten 1 bis 4
  if mode == "menu":
    menu_keys = {"1": "prim", "2": "ggt", "3": "kgv", "4": "uebungen"}
    if py5.key in menu_keys:
      reset_mode(menu_keys[py5.key])
    return

  # Tab-Taste wechselt bei ggT und kgV zwischen Eingabefeld 1 und Eingabefeld 2
  if py5.key == "\t" and mode in ("ggt", "kgv"):
    active_field = 1 - active_field
    return

  # Backspace (ASCII 8) oder Entf (ASCII 127) löscht die letzte Ziffer
  if py5.key in (chr(8), chr(127)):
    if mode == "prim":
      input_text = input_text[:-1]
    elif mode == "uebungen":
      ex_input = ex_input[:-1]
    elif active_field == 0:
      input_a = input_a[:-1]
    else:
      input_b = input_b[:-1]
    return

  # Enter-Taste bestätigt Eingaben (oder lädt bei gelöster Übung direkt die nächste Aufgabe)
  if py5.key in "\r\n":
    if mode == "prim":
      calculate_number()
    elif mode == "uebungen":
      if ex_status is True:
        generate_exercise()
      else:
        check_exercise_answer()
    elif active_field == 0 and input_a and not input_b:
      active_field = 1
    else:
      calculate_pair()
    return

  # Leertaste deckt im Primfaktorbaum den nächsten Zerlegungsschritt auf
  if py5.key == " " and mode == "prim":
    advance_prim_step()
    return

  # Ziffern 0 bis 9 an das jeweils aktive Eingabefeld anhängen (maximal 8 Stellen)
  if py5.key in "0123456789":
    if mode == "prim" and len(input_text) < 8:
      input_text += py5.key
    elif mode == "uebungen" and len(ex_input) < 8:
      ex_input += py5.key
    elif mode in ("ggt", "kgv"):
      if active_field == 0 and len(input_a) < 8:
        input_a += py5.key
      elif active_field == 1 and len(input_b) < 8:
        input_b += py5.key


# ==============================================================================
# 10. PROGRAMM STARTEN
# ==============================================================================

py5.run_sketch()