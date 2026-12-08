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
# | Überarbeitung und           | Eigene Leistung /  | Kürzung und Vereinfachung doppelter Code-Strukturen (z. B.        |
# | Korrektur                   | Google Gemini      | zentrales Hitbox-System) mit Google Gemini; manuelle Prüfung      |
# |                             |                    | aller Funktionen und Grenzfälle (Primzahlen, Resizing).           |
# +-----------------------------+--------------------+-------------------------------------------------------------------+
# | Weitere Einsatzbereiche     | Keine              | Keine weiteren KI-Systeme eingesetzt.                             |
# +-----------------------------+--------------------+-------------------------------------------------------------------+

import math                      # Standard-Bibliothek für mathematische Funktionen (hier: math.gcd für den ggT)
import random                    # Standard-Bibliothek zum zufälligen Auswählen von Übungsaufgaben
from collections import Counter  # Zählt automatisch, wie oft jeder Primfaktor in einer Liste vorkommt
import py5                       # Grafik-Bibliothek für Fenster, Formen, Text, Maus- und Tastatureingaben


# ==============================================================================
# 1. FARBPALETTE, THEMEN & GLOBALER ANWENDUNGSZUSTAND
# ==============================================================================

# Grundfarben im RGB-Format (Rot, Grün, Blau von 0 bis 255) für ein ruhiges, kontrastreiches UI
BG_MAIN = (245, 246, 248)        # Helles Warmgrau für den Fensterhintergrund
CARD_BG = (255, 255, 255)        # Reines Weiss für Karten, Boxen und Eingabefelder
BORDER_SOFT = (220, 225, 232)    # Dezentes Hellgrau für Rahmen und Trennlinien
TEXT_DARK = (44, 51, 63)         # Dunkles Anthrazit für gute Lesbarkeit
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

# Aktive Seite ("menu", "prim", "ggt", "kgv" oder "uebungen")
mode = "menu"

# Dictionaries für dynamisches Layout, weiche Hover-Effekte und zentrale Klick-Erkennung
layout = {}        # Wird in jedem Frame neu berechnet (Positionen, Grössen, Skalierung)
hover_states = {}  # Speichert pro Element-ID den aktuellen Hover-Fortschritt (0.0 bis 1.0)
hit_boxes = {}     # Speichert pro Frame die Rechtecke (x, y, w, h) aller anklickbaren Elemente

# [KI-Hinweis: Animationszustandsvariablen für fliessende 60-FPS-Übergänge]
page_anim = 1.0    # Einblend-Fortschritt beim Seitenwechsel (0.0 -> 1.0)
result_anim = 1.0  # Gestaffelter Einblend-Fortschritt der Ergebnisse bei ggT/kgV (0.0 -> 1.0)
shake_anim = 0.0   # Stärke des horizontalen Wackelns bei ungültigen Eingaben (1.0 -> 0.0)

# Zustandsvariablen für die Unterseite "Primfaktorzerlegung"
input_text = ""            # Eingetippte Ziffern im Eingabefeld als String
number = None              # Bestätigte ganze Zahl (None = noch keine Zahl berechnet)
current_tree = None        # Verweis auf den Wurzelknoten (oberster Kreis) des Faktorbaums
last_tree_sig = None       # Merkt sich die letzte Fenster-/Box-Geometrie für Resizing-Erkennung
factor_steps = []          # Liste aller verzweigten Knoten (Anzahl möglicher Aufdeck-Schritte)
current_step = 0           # Wie viele Zerlegungsebenen aktuell im Baum sichtbar sind
tree_scroll_y = 0.0        # Aktuelle vertikale Scroll-Verschiebung in Pixeln (negativ = nach unten)
target_scroll_y = 0.0      # Ziel-Scroll-Position für weiches Nachgleiten (Dämpfung)
max_scroll_y = 0.0         # Maximaler Scrollweg nach unten (0.0 = Baum passt komplett in die Box)
drag_start_scroll = 0.0    # Scroll-Stand zu Beginn eines Maus-Ziehens (Drag-Scrolling)
is_pressing_tree = False   # True, während die linke Maustaste im Baum-Bereich gedrückt ist
has_dragged_tree = False   # True, sobald die Maus beim Gedrückthalten > 4 px bewegt wurde
press_y = 0                # Y-Startkoordinate beim Drücken im Baum-Bereich
message = "Gib eine Zahl ein und drücke Enter."

# Zustandsvariablen für die Unterseiten "ggT" und "kgV"
input_a = ""               # Eingabetext für Zahl 1
input_b = ""               # Eingabetext für Zahl 2
active_field = 0           # Aktives Eingabefeld: 0 = Zahl 1, 1 = Zahl 2
num_a = None               # Bestätigte erste Zahl als Ganzzahl
num_b = None               # Bestätigte zweite Zahl als Ganzzahl
pair_message = "Gib zwei Zahlen ein (Tab oder Klick zum Wechseln) und drücke Enter."

# [KI-Hinweis: Zustandsvariablen für die mit Google Gemini entwickelte Übungsseite]
ex_difficulty = "leicht"   # Gewählte Schwierigkeit: "leicht", "mittel" oder "schwer"
ex_type = "ggt"            # Aufgabenart der aktuellen Zufallsaufgabe: "ggt" oder "kgv"
ex_a, ex_b = 12, 18        # Aktuelles Zahlenpaar der Übungsaufgabe
ex_input = ""              # Eingetippte Antwort im Lösungsfeld
ex_status = None           # Prüfstatus: None = offen, True = richtig, False = falsch
ex_feedback = ""           # Rückmeldungstext unterhalb der Eingabezeile
ex_show_helper = False     # True, wenn der Bereich "Rechner (Hilfe)" aufgeklappt ist
ex_helper_anim = 0.0       # Einblend-Fortschritt (0.0 bis 1.0) für die Hilfe-Box
ex_solved = 0              # Gesamtzahl richtig gelöster Aufgaben in dieser Sitzung
ex_streak = 0              # Aktuelle Serie direkt hintereinander richtig gelöster Aufgaben


# ==============================================================================
# 2. DATENSTRUKTUR & MATHEMATISCH-GRAFIKBEZOGENE HILFSFUNKTIONEN
# ==============================================================================

class FactorNode:
  """Datenstruktur (Knoten) für einen einzelnen Kreis im binären Primfaktorbaum."""

  def __init__(self, value, anim=0.0):
    self.value = value  # Zahlenwert im Kreis (z. B. 128, 2 oder 64)
    self.anim = anim    # Einblend-Fortschritt (0.0 = unsichtbar, 1.0 = voll eingeblendet)
    self.x = 0.0        # Berechnete waagrechte X-Koordinate auf der Zeichenfläche
    self.y = 0.0        # Berechnete senkrechte Y-Koordinate (vor Scroll-Verschiebung)
    self.left = None    # Linker Kindknoten (kleinster Primfaktor)
    self.right = None   # Rechter Kindknoten (Rest nach Division: value // kleinster Primfaktor)


def clamp(val, low, high):
  """Begrenzt einen Zahlenwert zuverlässig auf das Intervall [low, high]."""
  return max(low, min(high, val))


# [KI-Hinweis: Kompakte Hilfsfunktionen für Hitboxen, Farben und Easing-Animationen]
def in_rect(px, py, x, y, w, h):
  """Prüft, ob der Punkt (px, py) innerhalb des Rechtecks (x, y, Breite w, Höhe h) liegt."""
  return x <= px <= x + w and y <= py <= y + h


def clicked(key):
  """Prüft anhand des zentralen hit_boxes-Dictionarys, ob das Element 'key' angeklickt wurde."""
  return key in hit_boxes and in_rect(py5.mouse_x, py5.mouse_y, *hit_boxes[key])


def rgba(col, alpha):
  """Erweitert ein 3-teiliges RGB-Tupel um einen Alpha-Transparenzwert (0 bis 255)."""
  return (col[0], col[1], col[2], int(alpha))


def blend_rgb(col_a, col_b, factor):
  """Mischt zwei RGB-Farben linear (factor=0.0 -> col_a, factor=1.0 -> col_b)."""
  f = clamp(factor, 0.0, 1.0)
  return tuple(int(a + (b - a) * f) for a, b in zip(col_a, col_b))


def ease_out_cubic(t):
  """Kubische Bremskurve: startet zügig und bremst zum Ende hin weich ab."""
  return 1.0 - (1.0 - clamp(t, 0.0, 1.0)) ** 3


def ease_out_back(t):
  """Federnde Pop-In-Kurve: schwingt kurz über 1.0 hinaus und pendelt sich dann ein."""
  t = clamp(t, 0.0, 1.0)
  return 1.0 + 2.70158 * ((t - 1.0) ** 3) + 1.70158 * ((t - 1.0) ** 2)


def get_hover(key, is_hovered, speed=0.22):
  """Interpoliert den Hover-Zustand eines UI-Elements sanft zwischen 0.0 und 1.0."""
  cur = hover_states.get(key, 0.0)
  tgt = 1.0 if is_hovered else 0.0
  # Bei sehr kleinem Abstand direkt einrasten, sonst pro Frame anteilig annähern
  cur = tgt if abs(tgt - cur) < 0.005 else cur + (tgt - cur) * speed
  hover_states[key] = cur
  return cur


# ==============================================================================
# 3. START-KONFIGURATION & DYNAMISCHES LAYOUT (RESPONSIVE SKALIERUNG)
# ==============================================================================

def setup():
  """Wird von py5 einmalig beim Start ausgeführt und konfiguriert Fenster sowie Schriftart."""
  py5.size(1200, 800)  # Startgrösse des Programmfensters in Pixeln
  try:
    # Ermöglicht das freie Vergrössern und Verkleinern des Fensters mit der Maus
    py5.get_surface().set_resizable(True)
  except Exception:
    pass
  py5.text_font(py5.create_font("Verdana", 22))
  py5.text_align(py5.LEFT, py5.CENTER)


# [KI-Hinweis: Dynamische Layout-Berechnung für beliebige Fenstergrössen]
def compute_layout():
  """Berechnet in jedem Frame alle Abstände, Box-Grössen und den Skalierungsfaktor 's'."""
  # Mindestgrösse erzwingen, damit Texte und Buttons bei kleinem Fenster nicht überlappen
  w, h = max(860, py5.width), max(620, py5.height)
  # Proportionaler Skalierungsfaktor relativ zur Referenzgrösse 1200x800
  s = clamp(min(w / 1200.0, h / 800.0), 0.78, 1.45)

  mx = max(32.0, w * 0.042)          # Linker und rechter Seitenrand
  cw = w - 2.0 * mx                  # Nutzbare Inhaltsbreite zwischen den Rändern
  hh = 72.0 * s                      # Höhe der oberen Kopfleiste (Header)
  bh = 88.0 * s                      # Höhe der Theorie-Infobox (Banner)
  ch = 48.0 * s                      # Höhe der Eingabefelder und Aktions-Buttons
  fh = 50.0 * s                      # Höhe der unteren Ergebnis-Fusszeile im Prim-Modus

  # Vertikale Positionen Schritt für Schritt von oben nach unten ableiten
  by = hh + 16.0 * s                 # Y-Start der Theorie-Infobox
  cy = by + bh + 16.0 * s            # Y-Start der Eingabezeile
  sy = cy + ch + 20.0 * s            # Y-Position der Statusmeldung
  fy = h - fh - 18.0 * s             # Y-Start der Fusszeile unten
  ty = sy + 18.0 * s                 # Y-Start des Baum- bzw. Ergebnis-Containers
  thh = 40.0 * s                     # Höhe der Titelzeile im Baum-Container

  return {
      "w": w, "h": h, "s": s, "mx": mx, "cw": cw, "hh": hh,
      "by": by, "bh": bh, "cy": cy, "ch": ch, "sy": sy, "fy": fy, "fh": fh,
      "tx": mx, "ty": ty, "tw": cw, "th": max(220.0, fy - ty - 14.0 * s),
      "thh": thh, "t_start_y": ty + thh + 46.0 * s, "dy": 92.0 * s,
      "ry": ty, "rh": max(330.0, h - ty - 20.0 * s),
  }


# ==============================================================================
# 4. MATHEMATISCHE HILFSFUNKTIONEN & ÜBUNGSGENERATOR
# ==============================================================================

def smallest_factor(n):
  """Findet den kleinsten Teiler > 1 von 'n' (Prüfung bis zur Quadratwurzel reicht aus)."""
  d = 2
  while d * d <= n:
    if n % d == 0:
      return d
    d += 1
  return n  # Kein kleinerer Teiler gefunden -> 'n' selbst ist eine Primzahl


def is_prime(n):
  """Gibt True zurück, wenn 'n' eine Primzahl ist (>= 2 und kleinster Teiler ist 'n')."""
  return n >= 2 and smallest_factor(n) == n


def build_factor_tree(n, is_root=True):
  """Erzeugt rekursiv den vollständigen Binärbaum der Primfaktorzerlegung für 'n'."""
  # Nur die Wurzel ist von Beginn an sichtbar (anim=1.0), Kindknoten starten unsichtbar (0.0)
  node = FactorNode(n, anim=1.0 if is_root else 0.0)
  if not is_prime(n):
    f = smallest_factor(n)
    node.left = build_factor_tree(f, False)        # Links steht immer der kleinste Primfaktor
    node.right = build_factor_tree(n // f, False)  # Rechts steht der verbleibende Quotient
  return node


def collect_steps(node):
  """Sammelt rekursiv alle verzweigten Knoten, um die maximale Schrittzahl zu bestimmen."""
  if node.left:
    factor_steps.append(node)
    collect_steps(node.left)
    collect_steps(node.right)


def get_prime_factors(n):
  """Zerlegt 'n' durch wiederholtes Abspalten des kleinsten Primfaktors in eine Liste."""
  facs = []
  while n > 1:
    f = smallest_factor(n)
    facs.append(f)
    n //= f
  return facs


def format_factors(facs):
  """Formatiert eine Faktorenliste wie [2, 2, 3] als lesbare Multiplikation '2 × 2 × 3'."""
  return " × ".join(map(str, facs)) if facs else "1"


# [KI-Hinweis: Auswahlmasken und schriftliche Herleitung für ggT und kgV]
def get_factor_masks(fa, fb, cur_mode):
  """Erzeugt zwei True/False-Listen, die markieren, welche Faktoren für ggT/kgV zählen."""
  ca, cb = Counter(fa), Counter(fb)
  primes = sorted(ca.keys() | cb.keys())

  if cur_mode == "ggt":
    # ggT: Nur gemeinsame Primfaktoren in minimaler Häufigkeit markieren
    allow_a = allow_b = Counter({p: min(ca[p], cb[p]) for p in primes})
  else:
    # kgV: Pro Primfaktor jeweils die grössere Häufigkeit (Maximum) auswählen
    allow_a = Counter({p: ca[p] for p in primes if ca[p] >= cb[p]})
    allow_b = Counter({p: cb[p] for p in primes if cb[p] > ca[p]})

  def build_mask(facs, allow):
    """Markiert jeden Faktor so oft als True, wie es sein Kontingent in 'allow' erlaubt."""
    rem = allow.copy()
    mask = []
    for f in facs:
      if rem[f] > 0:
        mask.append(True)
        rem[f] -= 1
      else:
        mask.append(False)
    return mask

  return build_mask(fa, allow_a), build_mask(fb, allow_b)


def get_derivation_steps(a, b, cur_mode, res):
  """Formuliert die drei Schritte der schriftlichen Herleitung für ggT oder kgV."""
  ca, cb = Counter(get_prime_factors(a)), Counter(get_prime_factors(b))
  primes = sorted(ca.keys() | cb.keys())

  if cur_mode == "ggt":
    shared = [p for p in primes for _ in range(min(ca[p], cb[p]))]
    rule = "1. Regel: Markiere alle Primfaktoren, die in beiden Zahlen gleichzeitig vorkommen, und multipliziere sie."
    sel = f"2. Gemeinsame Primfaktoren: {format_factors(shared)}" if shared else "2. Gemeinsame Primfaktoren: keine (die beiden Zahlen sind teilerfremd)"
    calc = f"3. Schriftliche Rechnung: ggT({a}, {b}) = {format_factors(shared)} = {res}" if shared else f"3. Schriftliche Rechnung: ggT({a}, {b}) = 1"
    return rule, sel, calc

  comb = [p for p in primes for _ in range(max(ca[p], cb[p]))]
  mx_txt = ", ".join(f"{p} (max. {max(ca[p], cb[p])}×)" for p in primes) or "keine"
  return (
      "1. Regel: Nimm jeden vorkommenden Primfaktor so oft, wie er maximal in einer der beiden Zahlen steckt, und multipliziere sie.",
      f"2. Höchste Anzahl je Primfaktor: {mx_txt}",
      f"3. Schriftliche Rechnung: kgV({a}, {b}) = {format_factors(comb)} = {res}",
  )


# [KI-Hinweis: Zufallsaufgaben-Generator und Lösungsprüfung für die Übungsseite]
def generate_exercise():
  """Erzeugt eine neue zufällige ggT- oder kgV-Aufgabe passend zur gewählten Schwierigkeit."""
  global ex_type, ex_a, ex_b, ex_input, ex_status, ex_feedback, ex_show_helper, ex_helper_anim

  # Kuratierte Zahlenpools pro Stufe, damit didaktisch sinnvolle Aufgaben entstehen
  pools = {
      "leicht": [4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 24, 25, 30],
      "mittel": [12, 16, 18, 20, 24, 27, 28, 30, 32, 36, 40, 42, 45, 48, 50, 54, 60],
      "schwer": [28, 35, 42, 44, 48, 52, 54, 56, 60, 63, 64, 66, 70, 72, 75, 78, 84, 90, 96, 108],
  }
  ex_type = random.choice(["ggt", "kgv"])
  ex_a, ex_b = random.sample(pools[ex_difficulty], 2)  # Zwei unterschiedliche Zahlen ziehen
  ex_input, ex_status, ex_feedback = "", None, ""
  ex_show_helper, ex_helper_anim = False, 0.0


def check_exercise_answer():
  """Prüft die Benutzereingabe gegen die exakte Lösung und aktualisiert Punktestand & Serie."""
  global ex_status, ex_feedback, ex_solved, ex_streak, shake_anim

  if not ex_input:
    shake_anim = 1.0
    ex_feedback = "Bitte gib zuerst eine Zahl als Lösung ein."
    return

  g = math.gcd(ex_a, ex_b)
  correct = g if ex_type == "ggt" else abs(ex_a * ex_b) // g  # Zusammenhang: kgV(a,b) = |a*b| / ggT(a,b)
  user_val = int(ex_input)
  op = "ggT" if ex_type == "ggt" else "kgV"

  if user_val == correct:
    # Nur beim erstmaligen Lösen hochzählen, damit mehrfaches Enter keinen Bonus gibt
    if ex_status is not True:
      ex_solved += 1
      ex_streak += 1
    ex_status = True
    ex_feedback = f"Richtig! {op}({ex_a}, {ex_b}) = {correct}."
  else:
    ex_status = False
    ex_streak = 0  # Serie bei falscher Antwort zurücksetzen
    shake_anim = 1.0
    ex_feedback = f"Leider nicht ganz richtig ({user_val}). Nutze gerne den Rechner als Hilfe oder versuche es nochmal!"


def count_leaves(node):
  """Zählt rekursiv alle Endpunkte (Primzahl-Blätter) unterhalb von 'node' für die Breitenaufteilung."""
  if not node:
    return 0
  return 1 if not (node.left or node.right) else count_leaves(node.left) + count_leaves(node.right)


def visible_max_y(node, step, default_y):
  """Ermittelt die tiefste Y-Koordinate aller aktuell aufgedeckten Kreise im Faktorbaum."""
  if not node:
    return default_y
  if step <= 0:
    return node.y
  return max(node.y, visible_max_y(node.left, step - 1, default_y), visible_max_y(node.right, step - 1, default_y))


def get_node_d():
  """Berechnet den Kreisdurchmesser so, dass alle Blätter sauber nebeneinander Platz haben."""
  base_d = 56.0 * layout["s"]
  if not current_tree:
    return base_d
  max_fit = (layout["tw"] - 70.0 * layout["s"]) / (max(1, count_leaves(current_tree)) * 1.16)
  return clamp(min(base_d, max_fit), 28.0, 66.0)


def get_max_scroll(node_d):
  """Berechnet den maximalen Scrollweg nach unten, falls der Baum über die Box hinausragt."""
  if not current_tree:
    return 0.0
  bottom = visible_max_y(current_tree, current_step, layout["t_start_y"]) + node_d * 0.5 + 28.0
  return max(0.0, bottom - (layout["ty"] + layout["th"]))


# ==============================================================================
# 5. ZUSTANDSWECHSEL & BERECHNUNGEN STARTEN
# ==============================================================================

def reset_mode(new_mode):
  """Wechselt die Seite und setzt alle Eingaben, Scrollstände und Animationen sauber zurück."""
  global mode, page_anim, result_anim, shake_anim, input_text, number, current_tree, last_tree_sig
  global factor_steps, current_step, tree_scroll_y, target_scroll_y, max_scroll_y
  global is_pressing_tree, has_dragged_tree, message, input_a, input_b, active_field, num_a, num_b, pair_message

  mode = new_mode
  page_anim = result_anim = shake_anim = 0.0

  # Primfaktorzerlegung zurücksetzen
  input_text, number, current_tree, last_tree_sig = "", None, None, None
  factor_steps, current_step = [], 0
  tree_scroll_y = target_scroll_y = max_scroll_y = 0.0
  is_pressing_tree = has_dragged_tree = False
  message = "Gib eine Zahl ein und drücke Enter."

  # ggT & kgV zurücksetzen
  input_a = input_b = ""
  active_field, num_a, num_b = 0, None, None
  pair_message = "Gib zwei Zahlen ein (Tab oder Klick zum Wechseln) und drücke Enter."

  # Beim Öffnen der Übungsseite sofort eine passende Zufallsaufgabe generieren
  if new_mode == "uebungen":
    generate_exercise()


def calculate_number():
  """Validiert die Eingabe bei der Primfaktorzerlegung und baut den neuen Faktorbaum auf."""
  global number, current_tree, factor_steps, current_step, message
  global tree_scroll_y, target_scroll_y, max_scroll_y, last_tree_sig, shake_anim

  # Nur ganze Zahlen >= 2 besitzen eine sinnvolle Primfaktorzerlegung
  if not input_text or int(input_text) < 2:
    number = current_tree = last_tree_sig = None
    factor_steps = []
    tree_scroll_y = target_scroll_y = max_scroll_y = 0.0
    shake_anim = 1.0
    message = "Bitte eine ganze Zahl grösser als 1 eingeben." if input_text else "Bitte zuerst eine Zahl eingeben."
    return

  number = int(input_text)
  factor_steps, current_step = [], 0
  tree_scroll_y = target_scroll_y = 0.0
  last_tree_sig = None
  current_tree = build_factor_tree(number, True)
  collect_steps(current_tree)

  if is_prime(number):
    message = f"{number} ist bereits eine Primzahl."
  else:
    message = "Klicke ins Baum-Feld oder drücke Leertaste für den nächsten Schritt (Scrollen: Mausrad / ↑↓)."


def advance_prim_step():
  """Deckt die nächste Zerlegungsebene im Faktorbaum auf und scrollt sanft nach unten mit."""
  global current_step, target_scroll_y, max_scroll_y

  if number is not None and current_step < len(factor_steps):
    current_step += 1
    max_scroll_y = get_max_scroll(get_node_d())
    target_scroll_y = -max_scroll_y  # Automatisch zum neu erschienenen Bereich scrollen


def calculate_pair():
  """Validiert Zahl 1 und Zahl 2 und startet die Ergebnis-Animation für ggT oder kgV."""
  global num_a, num_b, pair_message, result_anim, shake_anim

  if not input_a or not input_b:
    num_a = num_b = None
    shake_anim, pair_message = 1.0, "Bitte beide Zahlen eingeben."
    return

  a, b = int(input_a), int(input_b)
  if a < 1 or b < 1:
    num_a = num_b = None
    shake_anim, pair_message = 1.0, "Bitte nur ganze Zahlen grösser als 0 eingeben."
    return

  num_a, num_b = a, b
  result_anim = 0.0
  pair_message = "Berechnung abgeschlossen:"


# ==============================================================================
# 6. HAUPT-ZEICHENSCHLEIFE & WIEDERVERWENDBARE UI-BAUSTEINE
# ==============================================================================

def draw():
  """Wird von py5 ca. 60-mal pro Sekunde aufgerufen: aktualisiert Animationen und zeichnet die Seite."""
  global layout, page_anim, result_anim, shake_anim, tree_scroll_y, ex_helper_anim

  layout = compute_layout()  # Layout an aktuelle Fenstergrösse anpassen
  hit_boxes.clear()          # Klickflächen für diesen Frame frisch registrieren

  # Laufende Animationen schrittweise Richtung Zielwert bewegen
  page_anim = min(1.0, page_anim + 0.065)
  result_anim = min(1.0, result_anim + 0.05)
  shake_anim = max(0.0, shake_anim - 0.06)
  ex_helper_anim = min(1.0, ex_helper_anim + 0.07) if ex_show_helper else 0.0

  # Weiches Nachgleiten beim Scrollen im Primfaktorbaum
  if abs(target_scroll_y - tree_scroll_y) <= 0.2:
    tree_scroll_y = target_scroll_y
  else:
    tree_scroll_y += (target_scroll_y - tree_scroll_y) * 0.16

  py5.background(*BG_MAIN)  # Kompletten Bildschirm mit Hintergrundfarbe leeren

  # Sanfter Seitenübergang: verschiebt den gesamten Inhalt beim Öffnen leicht nach oben
  py5.push_matrix()
  py5.translate(0, (1.0 - ease_out_cubic(page_anim)) * 16.0 * layout["s"])

  headers = {
      "prim": "Primfaktorzerlegung",
      "ggt": "Grösster gemeinsamer Teiler (ggT)",
      "kgv": "Kleinstes gemeinsames Vielfaches (kgV)",
      "uebungen": "Übungen: ggT & kgV trainieren",
  }

  if mode == "menu":
    draw_menu()
  else:
    draw_header(headers[mode], THEMES[mode][0])
    if mode == "prim":
      draw_prim()
    elif mode in ("ggt", "kgv"):
      draw_ggt_kgv()
    elif mode == "uebungen":
      draw_uebungen()

  py5.pop_matrix()  # Koordinatensystem für den nächsten Frame zurücksetzen


# [KI-Hinweis: Wiederverwendbare UI-Komponenten mit Schatten, Hover und Hitbox-Registrierung]
def draw_shadow(x, y, w, h, r, intensity=14):
  """Zeichnet zwei halbtransparente Rechtecke als weichen Schlagschatten unter Karten/Buttons."""
  py5.no_stroke()
  py5.fill(30, 41, 59, int(intensity * 0.45))
  py5.rect(x, y + 4, w, h, r)
  py5.fill(30, 41, 59, int(intensity * 0.7))
  py5.rect(x + 1, y + 2, w - 2, h, r)


def draw_button(btn_id, x, y, w, h, label, bg, fg=(255, 255, 255), fsize=18):
  """Zeichnet einen abgerundeten Button mit Hover-Effekt und registriert seine Klickfläche."""
  hit_boxes[btn_id] = (x, y, w, h)  # Fläche für mouse_pressed() merken
  t = get_hover(btn_id, in_rect(py5.mouse_x, py5.mouse_y, x, y, w, h))
  ly = y - 1.5 * t  # Button hebt sich beim Überfahren leicht an

  draw_shadow(x, ly, w, h, 10 * layout["s"], int(10 + 10 * t))
  py5.fill(*blend_rgb(bg, tuple(max(0, c - 18) for c in bg), t))
  py5.no_stroke()
  py5.rect(x, ly, w, h, 10 * layout["s"])

  py5.fill(*fg)
  py5.text_size(fsize)
  py5.text_align(py5.CENTER, py5.CENTER)
  py5.text(label, x + w / 2.0, ly + h / 2.0)
  py5.text_align(py5.LEFT, py5.CENTER)  # Standard-Ausrichtung wiederherstellen


def draw_header(title, accent):
  """Zeichnet die obere Navigationsleiste mit Farbpunkt, Seitentitel und Zurück-Button."""
  w, s, hh, mx = layout["w"], layout["s"], layout["hh"], layout["mx"]

  py5.fill(*CARD_BG)
  py5.no_stroke()
  py5.rect(0, 0, w, hh)

  py5.stroke(*BORDER_SOFT)
  py5.stroke_weight(1.5)
  py5.line(0, hh, w, hh)

  # Farbiger Themenpunkt links neben dem Titel
  py5.no_stroke()
  py5.fill(*accent)
  py5.ellipse(mx + 8 * s, hh / 2.0, 14 * s, 14 * s)

  py5.fill(*TEXT_DARK)
  py5.text_align(py5.LEFT, py5.CENTER)
  py5.text_size(21 * s)
  py5.text(title, mx + 26 * s, hh / 2.0)

  bw, bh = 180 * s, 40 * s
  draw_button("btn_back", w - mx - bw, (hh - bh) / 2.0, bw, bh, "Zurück zum Menü", BTN_NEUTRAL, TEXT_DARK, 15.5 * s)


def draw_info_banner(title, text, accent, lbg):
  """Zeichnet die farbige Theorie-Infobox mit Überschrift und automatischem Zeilenumbruch."""
  s, x, y, w, h = layout["s"], layout["mx"], layout["by"], layout["cw"], layout["bh"]

  py5.fill(*lbg)
  py5.stroke(*rgba(accent, 95))
  py5.stroke_weight(1.5)
  py5.rect(x, y, w, h, 12 * s)

  # Linker vertikaler Farbstreifen als optischer Anker
  py5.no_stroke()
  py5.fill(*accent)
  py5.rect(x, y, 8 * s, h, 12 * s, 0, 0, 12 * s)

  py5.text_align(py5.LEFT, py5.TOP)
  py5.fill(*accent)
  py5.text_size(15.5 * s)
  py5.text(title, x + 22 * s, y + 11 * s)

  py5.fill(*TEXT_DARK)
  py5.text_size(14.5 * s)
  py5.text(text, x + 22 * s, y + 35 * s, w - 42 * s, h - 40 * s)
  py5.text_align(py5.LEFT, py5.CENTER)


def draw_input_box(box_id, x, y, w, h, prefix, val, placeholder, active, accent):
  """Zeichnet ein Eingabefeld mit Präfix, blinkendem Cursor, Wackel-Effekt und Hitbox."""
  hit_boxes[box_id] = (x, y, w, h)
  s = layout["s"]
  ft = get_hover(box_id, active, 0.25)

  # Sinusschwingung erzeugt ein kurzes horizontales Schütteln bei Fehleingaben
  dx = x + (math.sin(shake_anim * 28.0) * 6.0 * s * shake_anim if active and shake_anim > 0 else 0.0)

  py5.fill(*CARD_BG)
  py5.stroke(*blend_rgb(BORDER_SOFT, accent, ft))
  py5.stroke_weight(1.5 + 0.8 * ft)
  py5.rect(dx, y, w, h, 10 * s)

  py5.no_stroke()
  py5.text_align(py5.LEFT, py5.CENTER)
  py5.text_size(17.5 * s)

  # Optionales Label (z. B. "Zahl 1:") links im Feld zeichnen
  off = 0.0
  if prefix:
    py5.fill(*TEXT_MUTED)
    py5.text(prefix, dx + 15 * s, y + h / 2.0)
    off = py5.text_width(prefix) + 8 * s

  # Cursor blinkt alle 30 Frames (ca. 0.5 Sekunden an / 0.5 Sekunden aus)
  cur = "|" if (active and py5.frame_count % 60 < 30) else ""
  py5.fill(*(TEXT_DARK if (val or active) else (165, 172, 184)))
  py5.text((val + cur) if (val or active) else placeholder, dx + 15 * s + off, y + h / 2.0)


# [KI-Hinweis: Grafische Primfaktor-Badges und vereinheitlichte Darstellung der Faktorzeilen]
def draw_factor_pills(sx, cy, max_x, facs, mask, accent, anim_t, s):
  """Zeichnet eine Liste von Primfaktoren als abgerundete Badges mit Malzeichen dazwischen."""
  if not facs:
    return

  # Ausweichdarstellung als reiner Text bei sehr vielen Faktoren oder schmalem Fenster
  if len(facs) > 15 or (max_x - sx) < 180 * s:
    py5.fill(*TEXT_DARK)
    py5.text_size(16.5 * s)
    py5.text_align(py5.LEFT, py5.CENTER)
    py5.text(format_factors(facs), sx, cy)
    return

  cx, ph = sx, 28 * s
  py5.text_size(15 * s)

  for idx, (f, hl) in enumerate(zip(facs, mask)):
    # Gestaffeltes Aufpoppen: jedes Badge startet zeitlich leicht versetzt
    it = clamp((anim_t - idx * 0.04) * 2.2, 0.0, 1.0)
    sc, al = ease_out_back(it), int(255 * it)
    txt = str(f)
    pw = max(28 * s, py5.text_width(txt) + 16 * s)
    if cx + pw > max_x:
      break  # Überlauf über den rechten Kartenrand verhindern

    # Markierte Faktoren (hl=True) farbig hervorheben, übrige dezent grau darstellen
    bg, fg = (accent, (255, 255, 255)) if hl else ((238, 241, 246), TEXT_MUTED)
    cw, ch = pw * sc, ph * sc

    py5.no_stroke()
    py5.fill(*rgba(bg, al))
    py5.rect(cx + (pw - cw) / 2.0, cy - ch / 2.0, cw, ch, 7 * s)

    py5.fill(*rgba(fg, al))
    py5.text_align(py5.CENTER, py5.CENTER)
    py5.text(txt, cx + pw / 2.0, cy)
    cx += pw + 6 * s

    # Malzeichen zwischen zwei Badges einfügen
    if idx < len(facs) - 1 and cx + 18 * s < max_x:
      py5.fill(*rgba(TEXT_MUTED, al))
      py5.text("×", cx + 6 * s, cy)
      cx += 18 * s

  py5.text_align(py5.LEFT, py5.CENTER)


def draw_factor_rows(x, start_y, max_x, rows, accent, anim_t, fsize):
  """Zeichnet mehrere beschriftete Primfaktorzeilen sauber untereinander ausgerichtet."""
  s = layout["s"]
  py5.no_stroke()
  py5.text_size(fsize)
  py5.text_align(py5.LEFT, py5.CENTER)

  # Einheitliche Spaltenbreite anhand der längsten Beschriftung berechnen
  col_w = max(py5.text_width(lbl) for lbl, _, _ in rows) + 18 * s

  for idx, (lbl, facs, mask) in enumerate(rows):
    ry = start_y + idx * 38 * s
    # [KI-Hinweis: Füllfarbe und Schriftgrösse vor jeder Zeile explizit zurücksetzen]
    py5.fill(*TEXT_DARK)
    py5.text_size(fsize)
    py5.text(lbl, x, ry)
    draw_factor_pills(x + col_w, ry, max_x, facs, mask, accent, anim_t, s)


# ==============================================================================
# 7. ZEICHENFUNKTIONEN FÜR DIE EINZELNEN SEITEN
# ==============================================================================

def draw_menu():
  """Zeichnet den Startbildschirm mit Titel und den vier anklickbaren Themenkarten."""
  w, h, s = layout["w"], layout["h"], layout["s"]

  py5.text_align(py5.CENTER, py5.CENTER)
  py5.fill(*TEXT_DARK)
  py5.text_size(34 * s)
  py5.text("Mathe-Tool-Rechner", w / 2.0, h * 0.125)

  py5.fill(*TEXT_MUTED)
  py5.text_size(17 * s)
  py5.text("Wähle ein Tool per Klick oder Taste (1, 2, 3, 4):", w / 2.0, h * 0.18)

  cw, ch = min(650 * s, w - 80), 88 * s
  cx, sy = (w - cw) / 2.0, h * 0.235
  cards = [
      ("prim",     "1. Primfaktorzerlegung", "Zahlen Schritt für Schritt als Primfaktorbaum zerlegen"),
      ("ggt",      "2. Grösster gemeinsamer Teiler (ggT)", "Den grössten gemeinsamen Teiler zweier Zahlen bestimmen"),
      ("kgv",      "3. Kleinstes gemeinsames Vielfaches (kgV)", "Das kleinste gemeinsame Vielfache zweier Zahlen finden"),
      ("uebungen", "4. Übungen: ggT & kgV trainieren", "Zufällige Aufgaben lösen, Schwierigkeit wählen & Rechner-Hilfe nutzen"),
  ]

  for i, (key, title, sub) in enumerate(cards):
    acc, lbg = THEMES[key]
    y = sy + i * (ch + 20 * s)
    hit_boxes[f"menu_{i}"] = (cx, y, cw, ch)  # Klickfläche der Menükarte registrieren

    t = get_hover(f"menu_{i}", in_rect(py5.mouse_x, py5.mouse_y, cx, y, cw, ch), 0.18)
    ly = y - 3.0 * t  # Sanftes Anheben bei Mauskontakt

    draw_shadow(cx, ly, cw, ch, 14 * s, int(12 + 14 * t))
    py5.fill(*blend_rgb(CARD_BG, lbg, t))
    py5.stroke(*blend_rgb(BORDER_SOFT, acc, t))
    py5.stroke_weight(1.5 + 0.8 * t)
    py5.rect(cx, ly, cw, ch, 14 * s)

    # Linker farbiger Akzentbalken, der beim Hover etwas breiter wird
    py5.no_stroke()
    py5.fill(*acc)
    py5.rect(cx, ly, (10.0 + 4.0 * t) * s, ch, 14 * s, 0, 0, 14 * s)

    py5.text_align(py5.LEFT, py5.CENTER)
    py5.fill(*TEXT_DARK)
    py5.text_size(20 * s)
    py5.text(title, cx + 32 * s + 3 * t, ly + ch * 0.36)

    py5.fill(*TEXT_MUTED)
    py5.text_size(14 * s)
    py5.text(sub, cx + 32 * s + 3 * t, ly + ch * 0.68)


# [KI-Hinweis: Rekursive Baum-Positionierung und animiertes Zeichnen mit Bezier-Ästen]
def position_tree(node, left, right, y, dy):
  """Weist jedem Knoten rekursiv seine X- und Y-Koordinate im Intervall [left, right] zu."""
  if not node:
    return
  node.x, node.y = (left + right) / 2.0, y

  if node.left and node.right:
    # Breite proportional zur Anzahl der Blätter aufteilen, damit sich Äste nie überkreuzen
    split = left + (right - left) * (count_leaves(node.left) / count_leaves(node))
    position_tree(node.left, left, split, y + dy, dy)
    position_tree(node.right, split, right, y + dy, dy)


def draw_factor_node(node, step, off_y, node_d, s):
  """Zeichnet den Faktorbaum rekursiv mit S-förmigen Bezier-Ästen und Pop-In-Animation."""
  if not node:
    return

  node.anim = min(1.0, node.anim + 0.065)
  al = int(255 * clamp(node.anim * 1.4, 0.0, 1.0))
  dy = node.y + off_y  # Aktuelle Scroll-Verschiebung einrechnen
  child_avg = 0.0

  # Wenn diese Ebene bereits aufgedeckt wurde, zuerst die geschwungenen Äste zu den Kindern zeichnen
  if node.left and node.right and step > 0:
    for child in (node.left, node.right):
      child.anim = min(1.0, child.anim + 0.065)
      t = ease_out_cubic(child.anim)
      x2 = node.x + (child.x - node.x) * t
      y2 = dy + ((child.y + off_y) - dy) * t
      my = dy + (y2 - dy) * 0.52  # Kontrollpunkt-Höhe für weiche S-Kurve
      py5.no_fill()
      py5.stroke(176, 185, 198, int(255 * t))
      py5.stroke_weight(2.2 * s)
      py5.bezier(node.x, dy, node.x, my, x2, my, x2, y2)
    child_avg = (node.left.anim + node.right.anim) * 0.5

  # Kreisfarbe bestimmen: Grün = Primzahl, Blau = bereits zerlegt, Hellgrau = noch zerlegbar
  if is_prime(node.value):
    fcol, tcol = THEMES["ggt"][0], (255, 255, 255)
  elif step > 0:
    fcol = blend_rgb((218, 223, 230), THEMES["prim"][0], child_avg)
    tcol = blend_rgb(TEXT_DARK, (255, 255, 255), child_avg)
  else:
    fcol, tcol = (218, 223, 230), TEXT_DARK

  cur_d = node_d * ease_out_back(node.anim)

  # Weicher Kreisschatten + gefüllter Kreis mit weissem Rand
  py5.no_stroke()
  py5.fill(30, 41, 59, int(20 * al / 255.0))
  py5.ellipse(node.x, dy + 2.5 * s, cur_d, cur_d)

  py5.fill(*rgba(fcol, al))
  py5.stroke(*rgba(CARD_BG, al))
  py5.stroke_weight(2.6 * s)
  py5.ellipse(node.x, dy, cur_d, cur_d)

  # Zahlenwert zentriert in den Kreis schreiben (Schrift bei mehrstelligen Zahlen verkleinern)
  vs = str(node.value)
  df = 1.0 if len(vs) <= 3 else (0.78 if len(vs) <= 5 else 0.62)
  py5.fill(*rgba(tcol, al))
  py5.no_stroke()
  py5.text_size(max(10.0, cur_d * 0.34 * df))
  py5.text_align(py5.CENTER, py5.CENTER)
  py5.text(vs, node.x, dy)

  # Rekursiver Aufruf für den linken und rechten Teilbaum
  if step > 0:
    draw_factor_node(node.left, step - 1, off_y, node_d, s)
    draw_factor_node(node.right, step - 1, off_y, node_d, s)


def draw_prim():
  """Zeichnet die gesamte Unterseite für die schrittweise Primfaktorzerlegung."""
  global last_tree_sig, max_scroll_y, target_scroll_y

  s, mx, cy, ch = layout["s"], layout["mx"], layout["cy"], layout["ch"]
  tx, ty, tw, th, thh = layout["tx"], layout["ty"], layout["tw"], layout["th"], layout["thh"]
  acc, lbg = THEMES["prim"]

  draw_info_banner(
      "Theorie: Was ist ein Primfaktorbaum?",
      "Jede Zahl (ausser 1) lässt sich als Mal-Rechnung aus Primzahlen schreiben. Im Primfaktorbaum "
      "wird die Zahl von oben nach unten schrittweise in Teiler aufgespalten, bis an allen Ästen nur noch Primzahlen (grüne Blätter) stehen.",
      acc, lbg,
  )

  # Eingabefeld sowie Buttons "Berechnen" und "Nächster Schritt"
  iw, bw = min(380 * s, layout["cw"] * 0.42), 145 * s
  draw_input_box("inp_prim", mx, cy, iw, ch, "", input_text, "Zahl eingeben (z.B. 128)...", True, acc)
  draw_button("btn_prim_calc", mx + iw + 14 * s, cy, bw, ch, "Berechnen", acc, (255, 255, 255), 16.5 * s)
  if number is not None and current_step < len(factor_steps):
    draw_button("btn_prim_step", mx + iw + bw + 28 * s, cy, 185 * s, ch, "Nächster Schritt", BTN_NEUTRAL, TEXT_DARK, 16.5 * s)

  # Status- oder Hinweistext unterhalb der Eingabe
  py5.text_align(py5.LEFT, py5.CENTER)
  py5.fill(*TEXT_MUTED)
  py5.text_size(15.5 * s)
  py5.text(message, mx, layout["sy"])

  # Rahmen-Box für den Primfaktorbaum zeichnen und als Klick-/Zieh-Fläche registrieren
  hit_boxes["tree_area"] = (tx, ty + thh, tw, th - thh)
  draw_shadow(tx, ty, tw, th, 12 * s, 12)
  py5.fill(250, 251, 253)
  py5.stroke(*BORDER_SOFT)
  py5.stroke_weight(1.5)
  py5.rect(tx, ty, tw, th, 12 * s)

  # Kopfzeile der Baum-Box inklusive Farb-Legende (von rechts nach links aufgebaut)
  py5.no_stroke()
  py5.fill(*CARD_BG)
  py5.rect(tx + 1, ty + 1, tw - 2, thh - 1, 11 * s, 11 * s, 0, 0)
  py5.stroke(*BORDER_SOFT)
  py5.stroke_weight(1)
  py5.line(tx, ty + thh, tx + tw, ty + thh)

  py5.no_stroke()
  py5.fill(*acc)
  py5.text_size(14.5 * s)
  py5.text("Darstellung: Primfaktorbaum (Zerlegung von oben nach unten)", tx + 18 * s, ty + thh / 2.0)

  py5.text_size(12.5 * s)
  cx = tx + tw - 20 * s
  for col, lbl in [(THEMES["ggt"][0], "Primzahl (Blatt)"), (acc, "Zerlegt"), ((218, 223, 230), "Noch zerlegbar")]:
    cx -= py5.text_width(lbl)
    py5.fill(*TEXT_MUTED)
    py5.text(lbl, cx, ty + thh / 2.0)
    cx -= 14 * s
    py5.fill(*col)
    py5.ellipse(cx, ty + thh / 2.0, 11 * s, 11 * s)
    cx -= 22 * s

  # Baum-Koordinaten nur dann neu berechnen, wenn sich Zahl oder Fenstergrösse geändert haben
  node_d = get_node_d()
  if number is not None and current_tree is not None:
    sig = (round(tx, 1), round(tw, 1), round(layout["t_start_y"], 1), round(layout["dy"], 1))
    if sig != last_tree_sig:
      pad = max(36.0 * s, node_d * 0.7)
      position_tree(current_tree, tx + pad, tx + tw - pad - 14 * s, layout["t_start_y"], layout["dy"])
      max_scroll_y = get_max_scroll(node_d)
      target_scroll_y = clamp(target_scroll_y, -max_scroll_y, 0.0)
      last_tree_sig = sig

    # py5.clip beschränkt das Zeichnen strikt auf das Innere der Baum-Box (für sauberes Scrollen)
    py5.clip(tx + 2, ty + thh + 1, tw - 4, th - thh - 3)
    draw_factor_node(current_tree, current_step, tree_scroll_y, node_d, s)
    py5.no_clip()

    # Proportionalen Scrollbalken rechts einblenden, falls der Baum höher als die Box ist
    if max_scroll_y > 0:
      trx, try_, trw, trh = tx + tw - 16 * s, ty + thh + 10 * s, 7 * s, th - thh - 20 * s
      py5.no_stroke()
      py5.fill(232, 236, 242)
      py5.rect(trx, try_, trw, trh, 4 * s)
      th_h = max(32 * s, trh * (th / (th + max_scroll_y)))
      thumb_y = try_ + (trh - th_h) * clamp(-tree_scroll_y / max_scroll_y, 0.0, 1.0)
      py5.fill(*acc)
      py5.rect(trx, thumb_y, trw, th_h, 4 * s)

  # Untere Ergebnisleiste mit der kompletten Primfaktorzerlegung als Produkt
  if number is not None and number >= 2:
    fy, fh = layout["fy"], layout["fh"]
    draw_shadow(mx, fy, layout["cw"], fh, 12 * s, 10)
    py5.fill(*CARD_BG)
    py5.stroke(*BORDER_SOFT)
    py5.stroke_weight(1.5)
    py5.rect(mx, fy, layout["cw"], fh, 12 * s)

    py5.no_stroke()
    py5.text_align(py5.LEFT, py5.CENTER)
    py5.fill(*TEXT_MUTED)
    py5.text_size(16.5 * s)
    lbl = "Primfaktorzerlegung:"
    py5.text(lbl, mx + 22 * s, fy + fh / 2.0)

    py5.fill(*THEMES["ggt"][0])
    py5.text_size(19 * s)
    py5.text(f"{number} = {format_factors(get_prime_factors(number))}", mx + 38 * s + py5.text_width(lbl), fy + fh / 2.0)


def draw_ggt_kgv():
  """Zeichnet die Unterseite für ggT oder kgV inklusive Badges und 3-stufiger Herleitung."""
  s, mx, cw, cy, ch = layout["s"], layout["mx"], layout["cw"], layout["cy"], layout["ch"]
  acc, lbg = THEMES[mode]

  # Passende Theorie-Infobox je nach aktivem Modus anzeigen
  if mode == "ggt":
    draw_info_banner(
        "Theorie: Was ist der ggT?",
        "Der ggT ist die grösste Zahl, durch die beide Zahlen ohne Rest teilbar sind. "
        "Tipp mit Primfaktoren: Zerlege beide Zahlen und multipliziere alle gemeinsamen Primfaktoren.",
        acc, lbg,
    )
  else:
    draw_info_banner(
        "Theorie: Was ist das kgV?",
        "Das kgV ist die kleinste Zahl, die in der Malreihe von beiden Zahlen vorkommt. "
        "Tipp mit Primfaktoren: Nimm jeden vorkommenden Primfaktor so oft, wie er maximal in einer Zahl steckt.",
        acc, lbg,
    )

  # Zwei Eingabefelder nebeneinander + Berechnen-Button
  bw, gap = 160 * s, 16 * s
  fw = (cw - bw - 2 * gap) / 2.0
  draw_input_box("inp_a", mx, cy, fw, ch, "Zahl 1:", input_a, "z.B. 24", active_field == 0, acc)
  draw_input_box("inp_b", mx + fw + gap, cy, fw, ch, "Zahl 2:", input_b, "z.B. 36", active_field == 1, acc)
  draw_button("btn_pair_calc", mx + 2 * (fw + gap), cy, bw, ch, "Berechnen", acc, (255, 255, 255), 16.5 * s)

  py5.fill(*TEXT_MUTED)
  py5.text_size(15.5 * s)
  py5.text(pair_message, mx, layout["sy"])

  # Ergebniskarte erst zeichnen, wenn beide Zahlen gültig bestätigt wurden
  if num_a is None or num_b is None:
    return

  g = math.gcd(num_a, num_b)
  res = g if mode == "ggt" else abs(num_a * num_b) // g
  op = "ggT" if mode == "ggt" else "kgV"
  ry, rh = layout["ry"], layout["rh"]

  # Sanftes Hineingleiten der Ergebniskarte
  py5.push_matrix()
  py5.translate(0, (1.0 - ease_out_cubic(result_anim)) * 14.0 * s)

  draw_shadow(mx, ry, cw, rh, 14 * s, 14)
  py5.fill(*CARD_BG)
  py5.stroke(*BORDER_SOFT)
  py5.stroke_weight(1.5)
  py5.rect(mx, ry, cw, rh, 14 * s)

  py5.no_stroke()
  py5.fill(*acc)
  py5.rect(mx, ry, 8 * s, rh, 14 * s, 0, 0, 14 * s)

  ix, ir = mx + 30 * s, mx + cw - 28 * s

  # Grosses Endergebnis und Trennlinie
  py5.fill(*TEXT_DARK)
  py5.text_size(28 * s)
  py5.text(f"{op}({num_a}, {num_b}) = {res}", ix, ry + 44 * s)

  ly = ry + 84 * s
  py5.stroke(*BORDER_SOFT)
  py5.stroke_weight(1)
  py5.line(ix, ly, ir, ly)

  # Beide Primfaktorzerlegungen als farbige Badges darstellen
  fa, fb = get_prime_factors(num_a), get_prime_factors(num_b)
  ma, mb = get_factor_masks(fa, fb, mode)
  rows = [(f"Primfaktorzerlegung von {num_a}:", fa, ma), (f"Primfaktorzerlegung von {num_b}:", fb, mb)]
  draw_factor_rows(ix, ly + 30 * s, ir, rows, acc, result_anim, 16.5 * s)

  # Farbige Box für die 3-stufige schriftliche Herleitung
  bx, by = ix, ly + 98 * s
  bw_box, bh_box = ir - ix, max(165 * s, (ry + rh) - by - 22 * s)
  py5.fill(*lbg)
  py5.stroke(*rgba(acc, 95))
  py5.stroke_weight(1.5)
  py5.rect(bx, by, bw_box, bh_box, 12 * s)

  py5.no_stroke()
  py5.text_align(py5.LEFT, py5.TOP)
  py5.fill(*acc)
  py5.text_size(16.5 * s)
  py5.text(f"Schriftliche Herleitung: Von den Primfaktoren zum {op}", bx + 20 * s, by + 15 * s)

  # Die drei Schritte zeitlich gestaffelt einblenden (Verzögerung: 0.15, 0.35, 0.55)
  span = (bh_box - 54 * s) / 3.0
  styles = [
      (0.15, TEXT_DARK, 14.5 * s, 0.0,  8 * s),
      (0.35, TEXT_DARK, 15.5 * s, 1.05, 0.0),
      (0.55, acc,       17.5 * s, 2.02, 0.0),
  ]
  for txt, (dly, col, fs, ym, eh) in zip(get_derivation_steps(num_a, num_b, mode, res), styles):
    py5.fill(*rgba(col, 255 * clamp((result_anim - dly) * 2.5, 0.0, 1.0)))
    py5.text_size(fs)
    py5.text(txt, bx + 20 * s, by + 46 * s + span * ym, bw_box - 40 * s, span + eh)

  py5.text_align(py5.LEFT, py5.CENTER)
  py5.pop_matrix()


# [KI-Hinweis: Übungsseite mit Schwierigkeitswahl, Punktestand und aufklappbarer Rechner-Hilfe]
def draw_uebungen():
  """Zeichnet die Übungsseite mit Zufallsaufgaben, Schwierigkeitsstufen und Primfaktor-Hilfe."""
  s, mx, cw, hh = layout["s"], layout["mx"], layout["cw"], layout["hh"]
  acc = THEMES["uebungen"][0]
  task_acc = THEMES[ex_type][0]  # Grün bei ggT-Aufgabe, Lavendel bei kgV-Aufgabe

  # --- 1. Obere Steuerleiste: Schwierigkeitsstufen & Punktestand ---
  by, bh = hh + 18 * s, 44 * s
  py5.text_align(py5.LEFT, py5.CENTER)
  py5.fill(*TEXT_MUTED)
  py5.text_size(15.5 * s)
  py5.text("Schwierigkeit:", mx, by + bh / 2.0)

  for i, (dk, dl) in enumerate([("leicht", "Leicht"), ("mittel", "Mittel"), ("schwer", "Schwer")]):
    sel = (ex_difficulty == dk)
    draw_button(
        f"btn_diff_{dk}", mx + 125 * s + i * 115 * s, by, 105 * s, bh,
        dl, acc if sel else BTN_NEUTRAL, (255, 255, 255) if sel else TEXT_DARK, 15 * s,
    )

  py5.fill(*TEXT_DARK)
  py5.text_align(py5.RIGHT, py5.CENTER)
  py5.text_size(15.5 * s)
  py5.text(f"Gelöst: {ex_solved}   |   Serie: {ex_streak}", mx + cw, by + bh / 2.0)
  py5.text_align(py5.LEFT, py5.CENTER)

  # --- 2. Hauptkarte mit Aufgabenstellung, Lösungsfeld und Aktions-Buttons ---
  cy = by + bh + 18 * s
  ch_card = layout["h"] - cy - 22 * s
  draw_shadow(mx, cy, cw, ch_card, 14 * s, 14)
  py5.fill(*CARD_BG)
  py5.stroke(*BORDER_SOFT)
  py5.stroke_weight(1.5)
  py5.rect(mx, cy, cw, ch_card, 14 * s)

  # Linker farbiger Akzentstreifen passend zur aktuellen Aufgabenart
  py5.no_stroke()
  py5.fill(*task_acc)
  py5.rect(mx, cy, 8 * s, ch_card, 14 * s, 0, 0, 14 * s)

  ix, ir = mx + 30 * s, mx + cw - 28 * s
  op = "ggT" if ex_type == "ggt" else "kgV"

  py5.fill(*task_acc)
  py5.text_size(13.5 * s)
  py5.text("AUFGABE: GRÖSSTER GEMEINSAMER TEILER (ggT)" if ex_type == "ggt" else "AUFGABE: KLEINSTES GEMEINSAMES VIELFACHES (kgV)", ix, cy + 28 * s)

  py5.fill(*TEXT_DARK)
  py5.text_size(30 * s)
  py5.text(f"Bestimme:   {op}({ex_a}, {ex_b})  =  ?", ix, cy + 72 * s)

  # Lösungsfeld und Buttons ("Prüfen", "Neue Aufgabe", "Rechner (Hilfe)")
  ctrl_y, ctrl_h, iw = cy + 114 * s, 48 * s, min(260 * s, cw * 0.28)
  b_acc = THEMES["ggt"][0] if ex_status is True else ((205, 82, 82) if ex_status is False else task_acc)
  draw_input_box("inp_ex", ix, ctrl_y, iw, ctrl_h, "Lösung:", ex_input, "Zahl...", True, b_acc)
  draw_button("btn_ex_check", ix + iw + 14 * s, ctrl_y, 135 * s, ctrl_h, "Prüfen", task_acc, (255, 255, 255), 16 * s)
  draw_button("btn_ex_next", ix + iw + 161 * s, ctrl_y, 165 * s, ctrl_h, "Neue Aufgabe", BTN_NEUTRAL, TEXT_DARK, 15.5 * s)
  draw_button(
      "btn_ex_help", ir - 185 * s, ctrl_y, 185 * s, ctrl_h,
      "Rechner schliessen" if ex_show_helper else "Rechner (Hilfe)",
      THEMES["prim"][0] if ex_show_helper else THEMES["prim"][1],
      (255, 255, 255) if ex_show_helper else THEMES["prim"][0], 15.5 * s,
  )

  # Feedback-Zeile (Grün bei richtig, Rot bei falsch, sonst neutraler Bedienungshinweis)
  fb_y = ctrl_y + ctrl_h + 26 * s
  fb_col = THEMES["ggt"][0] if ex_status is True else ((195, 72, 72) if ex_status is False else TEXT_MUTED)
  py5.fill(*fb_col)
  py5.text_size((16.5 if ex_feedback else 15.0) * s)
  py5.text(ex_feedback or "Tipp: Drücke Enter zum Prüfen. Brauchst du die Primfaktorzerlegung? Klicke auf «Rechner (Hilfe)».", ix, fb_y)

  # --- 3. Aufklappbarer Hilfebereich: Primfaktorzerlegung beider Zahlen ---
  if ex_show_helper:
    hy, hw = fb_y + 28 * s, ir - ix
    hh_box = max(175 * s, (cy + ch_card) - hy - 22 * s)
    pa, pl = THEMES["prim"]

    py5.push_matrix()
    py5.translate(0, (1.0 - ease_out_cubic(ex_helper_anim)) * 10.0 * s)

    py5.fill(*pl)
    py5.stroke(*rgba(pa, 100))
    py5.stroke_weight(1.5)
    py5.rect(ix, hy, hw, hh_box, 12 * s)

    py5.no_stroke()
    py5.fill(*pa)
    py5.text_align(py5.LEFT, py5.TOP)
    py5.text_size(16 * s)
    py5.text(f"Rechner-Hilfe: Primfaktorzerlegung von {ex_a} und {ex_b}", ix + 20 * s, hy + 14 * s)

    # Faktoren erst nach richtiger Lösung farbig markieren, um die Lösung nicht vorwegzunehmen
    fa, fb = get_prime_factors(ex_a), get_prime_factors(ex_b)
    ma, mb = get_factor_masks(fa, fb, ex_type) if ex_status is True else ([False] * len(fa), [False] * len(fb))
    rows = [(f"Primfaktoren von {ex_a}:", fa, ma), (f"Primfaktoren von {ex_b}:", fb, mb)]
    draw_factor_rows(ix + 20 * s, hy + 58 * s, ix + hw - 20 * s, rows, task_acc, ex_helper_anim, 16 * s)

    hint = (
        "Merkregel ggT: Multipliziere alle Primfaktoren, die in BEIDEN Zahlen gleichzeitig vorkommen."
        if ex_type == "ggt" else
        "Merkregel kgV: Nimm jeden vorkommenden Primfaktor so oft, wie er MAXIMAL in einer der Zahlen steckt."
    )
    py5.fill(*TEXT_MUTED)
    py5.text_align(py5.LEFT, py5.TOP)
    py5.text_size(14.5 * s)
    py5.text(hint, ix + 20 * s, hy + hh_box - 46 * s, hw - 40 * s, 40 * s)

    py5.text_align(py5.LEFT, py5.CENTER)
    py5.pop_matrix()


# ==============================================================================
# 8. MAUS- UND TASTATURSTEUERUNG
# ==============================================================================

def mouse_pressed():
  """Wird bei jedem linken Mausklick aufgerufen und wertet die registrierten hit_boxes aus."""
  global active_field, is_pressing_tree, has_dragged_tree, press_y, drag_start_scroll
  global ex_difficulty, ex_show_helper, ex_helper_anim

  # 1. Klick auf eine der vier Karten im Hauptmenü
  if mode == "menu":
    for i, target in enumerate(["prim", "ggt", "kgv", "uebungen"]):
      if clicked(f"menu_{i}"):
        reset_mode(target)
        return
    return

  # 2. Klick auf den Zurück-Button oben rechts
  if clicked("btn_back"):
    reset_mode("menu")
    return

  # 3. Seiten-spezifische Klicks auswerten
  if mode == "prim":
    if clicked("btn_prim_calc"):
      calculate_number()
    elif clicked("btn_prim_step"):
      advance_prim_step()
    elif clicked("tree_area"):
      # Merken, dass im Baum-Feld gedrückt wurde (Klick vs. Ziehen wird erst beim Loslassen entschieden)
      is_pressing_tree, has_dragged_tree = True, False
      press_y, drag_start_scroll = py5.mouse_y, target_scroll_y

  elif mode in ("ggt", "kgv"):
    if clicked("inp_a"):
      active_field = 0
    elif clicked("inp_b"):
      active_field = 1
    elif clicked("btn_pair_calc"):
      calculate_pair()

  elif mode == "uebungen":
    for dk in ("leicht", "mittel", "schwer"):
      if clicked(f"btn_diff_{dk}"):
        ex_difficulty = dk
        generate_exercise()
        return
    if clicked("btn_ex_check"):
      check_exercise_answer()
    elif clicked("btn_ex_next"):
      generate_exercise()
    elif clicked("btn_ex_help"):
      ex_show_helper = not ex_show_helper
      if ex_show_helper:
        ex_helper_anim = 0.0


def mouse_dragged():
  """Scrollt den Primfaktorbaum direkt mit, solange die Maustaste im Baum-Feld gezogen wird."""
  global target_scroll_y, tree_scroll_y, has_dragged_tree

  if mode == "prim" and is_pressing_tree and max_scroll_y > 0:
    dy = py5.mouse_y - press_y
    if abs(dy) > 4:
      has_dragged_tree = True  # Bewegung > 4 px zählt als Scroll-Geste, nicht als Klick
    target_scroll_y = tree_scroll_y = clamp(drag_start_scroll + dy, -max_scroll_y, 0.0)


def mouse_released():
  """Deckt beim Loslassen den nächsten Schritt auf, sofern die Maus nicht gezogen wurde."""
  global is_pressing_tree, has_dragged_tree

  if mode == "prim" and is_pressing_tree:
    if not has_dragged_tree:
      advance_prim_step()
    is_pressing_tree = has_dragged_tree = False


def mouse_wheel(event):
  """Scrollt den Primfaktorbaum weich über das Mausrad."""
  global target_scroll_y

  if mode == "prim" and max_scroll_y > 0:
    target_scroll_y = clamp(target_scroll_y - event.get_count() * 52.0, -max_scroll_y, 0.0)


def key_pressed():
  """Verarbeitet alle Tastatureingaben (Ziffern, Enter, Tab, Backspace, Leertaste, Pfeiltasten)."""
  global input_text, input_a, input_b, active_field, target_scroll_y, ex_input

  # Pfeiltasten hoch/runter zum Scrollen im Primfaktorbaum
  if mode == "prim" and max_scroll_y > 0 and py5.key_code in (py5.UP, py5.DOWN):
    step = 55.0 if py5.key_code == py5.UP else -55.0
    target_scroll_y = clamp(target_scroll_y + step, -max_scroll_y, 0.0)
    return

  # Reine Steuertasten ohne Zeichenwert (Shift, Ctrl, Alt usw.) ignorieren
  if not isinstance(py5.key, str):
    return

  # Schnellnavigation im Hauptmenü über die Zifferntasten 1 bis 4
  if mode == "menu":
    targets = {"1": "prim", "2": "ggt", "3": "kgv", "4": "uebungen"}
    if py5.key in targets:
      reset_mode(targets[py5.key])
    return

  # Tab-Taste wechselt bei ggT/kgV zwischen Zahl 1 und Zahl 2
  if py5.key == "\t" and mode in ("ggt", "kgv"):
    active_field = 1 - active_field
    return

  # Backspace (ASCII 8) oder Entf (ASCII 127) löscht die letzte Ziffer im aktiven Feld
  if py5.key in (chr(8), chr(127)):
    if mode == "prim":
      input_text = input_text[:-1]
    elif mode == "uebungen":
      ex_input = ex_input[:-1]
    elif active_field == 0:
      input_a = input_a[:-1]
    else:
      input_b = input_b[:-1]

  # Enter bestätigt die Eingabe (oder lädt bei bereits gelöster Übung direkt eine neue Aufgabe)
  elif py5.key in "\r\n":
    if mode == "prim":
      calculate_number()
    elif mode == "uebungen":
      generate_exercise() if ex_status is True else check_exercise_answer()
    elif active_field == 0 and input_a and not input_b:
      active_field = 1  # Komfort: springt direkt zu Feld 2, wenn Feld 2 noch leer ist
    else:
      calculate_pair()

  # Leertaste deckt im Primfaktorbaum den nächsten Zerlegungsschritt auf
  elif py5.key == " " and mode == "prim":
    advance_prim_step()

  # Ziffern 0 bis 9 an das jeweils aktive Eingabefeld anhängen (auf 8 Stellen begrenzt)
  elif py5.key in "0123456789":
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
# 9. PROGRAMM STARTEN
# ==============================================================================

py5.run_sketch()