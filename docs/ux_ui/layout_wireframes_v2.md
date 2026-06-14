# MAKIETY FUNKCJONALNE V2 — agent_ux_cro_expert (Obsesyjny Optymalizator)
## Wizard zamiast formularzy + Lead Magnety w lejku
### Wejście: docs/market_intelligence/market_report_v2.md, docs/content/lead_magnets.md
### Paradygmaty: docs/project_memory.md (Zero generycznych formularzy, Wizardy, Lead Magnety)
### Data: Czerwiec 2026

---

## 🔴 KRYTYCZNA ZMIANA W STOSUNKU DO V1

**Stare (V1 — odrzucone):**
- Generyczne formularze (imię, telefon, email, miasto, wiadomość)
- 6 pól do wypełnienia = wysoki friction
- Konkurencja ma wizardy, my mamy formularze = przegrywamy

**Nowe (V2):**
- **Interaktywny Wizard** (5 kroków) zamiast formularza
- Wizard pyta o realne parametry budynku (metraż, rok, ocieplenie)
- Na końcu: wstępny kosztorys + "Pobierz poradnik" + "Umów wizytę"
- Zbiór danych dopiero w kroku 5 (3-4 pola + 1 pytanie diagnostyczne)
- Lead magnety jako element lejka, nie osobny pop-up

---

## 1. SYSTEM PROJEKTOWY WIZARDA (Wizard Design Tokens)

| Token | Wartość | Uzasadnienie |
|-------|---------|-------------|
| **Wizard container width** | 640px (mobile: 100%) | Skupienie uwagi |
| **Krok wysokość** | auto, min 400px | Komfort czytania |
| **Progress bar** | 5 kropek na górze, aktywna podświetlona | Orientacja użytkownika |
| **Przycisk "Dalej"** | 56px, full-width mobile, #2563EB (#FFFFFF) | CTA bez tarcia |
| **Przycisk "Wstecz"** | Link, #6B7280, 44px touch area | Opcjonalny, nie rozprasza |
| **Animacja** | Slide left/right między krokami (300ms, ease) | Płynność, feedback |
| **Validation** | Inline, po polu (nie po całym kroku) | Natychmiastowa korekta |
| **Exit intent** | Zapisz stan wizarda w localStorage | Nie trać danych przy wyjściu |

---

## 2. WIZARD KROK PO KROKU (wzorzec dla wszystkich podstron)

```
┌─────────────────────────────────────────────────────┐
│  ● ● ○ ○ ○    Krok 2 z 5    "Dobór instalacji"     │  ← Progress bar (5 kropek)
├─────────────────────────────────────────────────────┤
│                                                     │
│  "Jaki jest metraż Twojego budynku?"               │  ← Pytanie (H2, Inter Bold, 24px)
│                                                     │
│  ┌─────────────────────────────────────────────┐   │
│  │  [ 120 m² ]                                 │   │  ← Input numeryczny, 48px wys.
│  └─────────────────────────────────────────────┘   │
│                                                     │
│  "Jaki rok budowy?"                                │
│  ┌─────────────────────────────────────────────┐   │
│  │  ○  przed 1990                              │   │
│  │  ●  1990-2010                               │   │  ← Radio buttons, 48px touch
│  │  ○  po 2010                                 │   │
│  │  ○  w budowie                               │   │
│  └─────────────────────────────────────────────┘   │
│                                                     │
│  "Czy budynek jest ocieplony?"                     │
│  ┌─────────────────────────────────────────────┐   │
│  │  ○  Tak, 15cm+                              │   │
│  │  ○  Tak, ale cienko (<10cm)                 │   │
│  │  ○  Nie                                     │   │
│  │  ○  Nie wiem                                │   │  ← "Nie wiem" = asystent podpowie
│  └─────────────────────────────────────────────┘   │
│                                                     │
│  [← Wstecz]                    [Dalej →]           │  ← Przyciski nawigacji
│                                                     │
│  "Nie znasz parametrów? Zadzwoń ☎️ 123 456 789"    │  ← SOS link w stopce wizarda
└─────────────────────────────────────────────────────┘
```

---

## 3. MAKIETA: `/pompy-ciepla/` z Wizardem (zamiast formularza)

### 📱 MOBILE VIEW — Sekcja Hero + Wizard

```
┌─────────────────────────────────────────────────┐
│  [Logo] [Menu ≡]                                │
├─────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────┐ │
│  │  "MĘCZY CIĘ, ŻE POMPA CIEPŁA NIE DAJE       │ │  ← Visual Anchor (Playfair Display)
│  │   COP OBIECANEGO W KATALOGU?"               │ │
│  │                                             │ │
│  │  ┌──────────┐  ┌──────────┐                │ │
│  │  │ TERMO    │  │ TERMO    │                │ │  ← Termowizja PRZED/PO
│  │  │ PRZED    │  │ PO       │                │ │
│  │  │ -2°C     │  │ +22°C 👌 │                │ │
│  │  └──────────┘  └──────────┘                │ │
│  │                                             │ │
│  │  ⭐ 5.0 ★★★★★  w Google  •  48 opinii      │ │  ← Trust widget
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  4 RZECZY, KTÓRE ROBI MY INACZEJ           │ │  ← Konkret inżynierski
│  │  ① Termowizja ② OZC ③ +20% ④ pomiar COP   │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  "SAMA POMPA TO ZA MAŁO"                    │ │  ← "Koń Trojański" — synergia
│  │  [Zobacz ofertę kompleksową →]              │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ═══════════════════════════════════════════════ ═│  ← Przejście do Wizarda
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  🔧 SPRAWDŹ, ILE KOSZTUJE INSTALACJA        │ │  ← H2: "Oblicz koszt w 30 sekund"
│  │  ● ● ○ ○ ○    Krok 1 z 5                   │ │
│  │                                             │ │
│  │  "Jaka usługa Cię interesuje?"              │ │
│  │                                             │ │
│  │  ┌─────────────────────────────────────┐    │ │
│  │  │  ○ Pompa ciepła                     │    │ │  ← Wybór usługi (radio)
│  │  │  ○ Rekuperacja                      │    │ │
│  │  │  ○ Instalacja elektryczna           │    │ │
│  │  │  ○ Kompleksowa instalacja          │    │ │
│  │  │  ○ Serwis / naprawa                │    │ │
│  │  └─────────────────────────────────────┘    │ │
│  │                                             │ │
│  │  [Dalej →]                                  │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  ● ● ○ ○ ○    Krok 2 z 5                   │ │
│  │  "Parametry budynku"                        │ │
│  │  (metraż, rok, ocieplenie, wentylacja)     │ │  ← Jak w sekcji 2 powyżej
│  │  [← Wstecz]  [Dalej →]                     │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  ● ● ● ○ ○    Krok 3 z 5                   │ │
│  │  "Jaki masz budżet?"                       │ │
│  │                                             │ │
│  │  ○  do 20 000 zł                           │ │
│  │  ○  20 000 - 40 000 zł                     │ │
│  │  ○  40 000 - 70 000 zł                     │ │
│  │  ○  powyżej 70 000 zł                      │ │
│  │  ○  Nie wiem, chcę ofertę                  │ │  ← "Nie wiem" = otwarte zapytanie
│  │  [← Wstecz]  [Dalej →]                     │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  ● ● ● ● ○    Krok 4 z 5                   │ │
│  │                                             │ │
│  │  "Twój wstępny kosztorys:"                  │ │  ← Wynik na podstawie parametrów
│  │                                             │ │
│  │  ┌─────────────────────────────────────┐    │ │
│  │  │  💰 Szacowany koszt instalacji:      │    │ │
│  │  │  ~ 38 000 - 45 000 zł               │    │ │  ← Widełki (nie konkretna cena)
│  │  │  (zawiera: pompę, montaż,           │    │ │
│  │  │   termowizję, OZC, gwarancję 5 lat) │    │ │
│  │  └─────────────────────────────────────┘    │ │
│  │                                             │ │
│  │  "Chcesz dokładniejszą wycenę?"             │ │
│  │                                             │ │
│  │  ┌─────────────────────────────────────┐    │ │
│  │  │  📘 Pobierz darmowy poradnik        │    │ │  ← Lead magnet #1
│  │  │  "10 pytań do instalatora"          │    │ │  ← Pobiera dane (3 pola)
│  │  └─────────────────────────────────────┘    │ │
│  │                                             │ │
│  │  [Dalej →]                                  │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  ● ● ● ● ●    Krok 5 z 5                   │ │
│  │  "Zostaw kontakt — oddzwonimy w 2h"        │ │  ← Zbiór danych DOPIERO teraz
│  │                                             │ │
│  │  [Imię] ┌────────────────────────────┐     │ │
│  │         │                            │     │ │  ← 48px input
│  │         └────────────────────────────┘     │ │
│  │  [Telefon] ┌────────────────────────┐     │ │
│  │            │                        │     │ │
│  │            └────────────────────────┘     │ │
│  │  [E-mail] ┌────────────────────────┐     │ │
│  │           │                        │     │ │
│  │           └────────────────────────┘     │ │
│  │  [Miasto] ┌────────────────────────┐     │ │
│  │           │                        │     │ │
│  │           └────────────────────────┘     │ │
│  │                                             │ │
│  │  "Czy miałeś już problemy z instalacją?"    │ │  ← Pytanie diagnostyczne
│  │  ┌─────────────────────────────────────┐    │ │
│  │  │  (pole text — opcjonalne)           │    │ │
│  │  └─────────────────────────────────────┘    │ │
│  │                                             │ │
│  │  [📅 Umów bezpłatną wizytę z termowizją →] │ │  ← CTA główny
│  │                                             │ │
│  │  "Możesz też zadzwonić: ☎️ 123 456 789"   │ │  ← SOS link
│  └─────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────┘
```

---

## 4. MAKIETA: `/instalacje-elektryczne/` z Wizardem + Smart Home

### 📱 MOBILE VIEW — Kluczowe różnice względem V1

```
┌─────────────────────────────────────────────────┐
│  [Logo] [Menu ≡]                                │
├─────────────────────────────────────────────────┤
│  (Hero: certyfikaty SEP — bez zmian vs V1)      │
│                                                   │
│  (Konkret inżynierski — bez zmian vs V1)         │
│                                                   │
│  ═══════════════════════════════════════════════ ═│  ← 40% głębokości — "Koń Trojański"
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  "A TO DOPIERO POCZĄTEK..."                │ │
│  │  (historia o dziecku o 2 w nocy)            │ │  ← Bez zmian vs V1 (wizualny blok PRZED/PO)
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  🔧 SPRAWDŹ, CZY TWOJA INSTALACJA           │ │  ← Wizard zamiast formularza
│  │  JEST GOTOWA NA SMART HOME                  │ │
│  │                                             │ │
│  │  ● ● ○ ○ ○    Krok 1 z 5                   │ │
│  │                                             │ │
│  │  "Jaki masz typ instalacji?"                │ │
│  │  ○ Nowa instalacja (budowa/remont)         │ │
│  │  ○ Istniejąca instalacja (modernizacja)    │ │  ← Kluczowe rozróżnienie
│  │  ○ Nie wiem / chcę audytu                  │ │
│  │  [Dalej →]                                  │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  (Kroki 2-4: parametry, budżet, wynik)            │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  Krok 4 z 5 — "Twój wynik audytu"          │ │
│  │                                             │ │
│  │  "Twoja instalacja jest gotowa na           │ │
│  │   Smart Home w 60%."                        │ │  ← Wynik procentowy
│  │                                             │ │
│  │  "Brakuje: czujników CO₂, sterowania        │ │
│  │   LED, automatyki rolet."                   │ │
│  │                                             │ │
│  │  📘 Pobierz poradnik                        │ │  ← Lead magnet
│  │  "10 pytań do instalatora"                  │ │
│  │                                             │ │
│  │  [Dalej → Krok 5 — dane kontaktowe]        │ │
│  └─────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────┘
```

---

## 5. MAKIETA: `/serwis-naprawa/` (Awaria — SOS + Wizard)

### 📱 MOBILE VIEW — Skrajny mobile-first, SOS + Wizard prewencyjny

```
┌─────────────────────────────────────────────────┐
│  [←] [Logo]                                     │  ← Minimalne nav
├─────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────┐ │
│  │  ⚠️  AWARIA? NIE CZEKAJ.                   │ │
│  │                                             │ │
│  │  ┌─────────────────────────────────────┐    │ │
│  │  │ ☎️ ZADZWOŃ TERAZ 123 456 789       │    │ │  ← SOS sticky + hero
│  │  │ (24h/7, dojazd w 4h)                │    │ │  ← #DC2626, 64px, 24px buffer
│  │  └─────────────────────────────────────┘    │ │
│  │                                             │ │
│  │  [lub] 🆘 Zgłoś awarię online →            │ │  ← Link do wizarda awaryjnego
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  DLACZEGO MY?                               │ │
│  │  ✅ Autoryzowany serwis Midea               │ │
│  │  ✅ Uprawnienia G1/G2/G3                    │ │
│  │  ✅ Kamera termo + nasłuch                  │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  NAPRAWIAMY PO INNYCH — referencja          │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  🔄 AWARIA TO OBJAW — ZAPOBIEGAJ            │ │  ← "Koń Trojański"
│  │                                             │ │
│  │  "80% awarii to efekt źle zaprojektowanej   │ │
│  │   instalacji. Zamiast płacić za ciągłe       │ │
│  │   naprawy — sprawdź stan instalacji."        │ │
│  │                                             │ │
│  │  [🔧 Sprawdź instalację w 30 sekund →]     │ │  ← Wizard prewencyjny
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  (Wizard prewencyjny — skrócona wersja, 3 kroki)  │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  🔧 Sprawdź instalację                      │ │
│  │  ● ● ○ ○    Krok 1 z 3                     │ │
│  │                                             │ │
│  │  "Czy miałeś już problemy z instalacją?"    │ │
│  │  ○ Tak                                      │ │
│  │  ○ Nie                                      │ │
│  │  ○ Nie wiem / chcę przeglądu               │ │
│  │  [Dalej →]                                  │ │
│  │                                             │ │
│  │  Krok 2: "Jaki typ instalacji?"             │ │
│  │  Krok 3: Dane kontaktowe                    │ │
│  │                                             │ │
│  │  "Pobierz poradnik audytu"                 │ │  ← Lead magnet #2
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  ☎️  ZADZWOŃ: 123 456 789                   │ │  ← STICKY BOTTOM BAR
│  │  [Zadzwoń teraz ████████████████████]       │ │  ← Czerwony, 64px, tel:
│  └─────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────┘
```

---

## 6. RÓŻNICE MIĘDZY ŚCIEŻKAMI WIZARDÓW

| Aspekt | `/serwis-naprawa/` (Awaria) | `/pompy-ciepla/` (Premium) | `/instalacje-elektryczne/` (Smart Home) |
|--------|---------------------------|---------------------------|--------------------------------------|
| **Wizard trigger** | SOS (tel:) + Wizard prewencyjny | Kalkulator kosztów | Audyt gotowości Smart Home |
| **Liczba kroków** | 3 (prewencyjny) | 5 | 5 |
| **Krok 1** | "Czy miałeś problemy?" | "Jaka usługa?" | "Nowa czy istniejąca?" |
| **Krok 4 (wynik)** | "Pobierz poradnik audytu" | Kosztorys + "Pobierz poradnik" | Wynik % gotowości + "Pobierz poradnik" |
| **Lead magnet** | #2 "Poradnik audytu" | #1 "10 pytań do instalatora" | #1 "10 pytań do instalatora" |
| **CTA główny** | Zadzwoń (tel:) | Umów wizytę z termowizją | Sprawdź instalację (audyt) |
| **Sticky bar** | 🔴 Czerwony tel: | ❌ Brak | ❌ Brak |

---

## 7. INTEGRACJA LEAD MAGNETÓW Z WIZARDEM

```
Krok 4 (wynik)
    │
    ├── "Pobierz poradnik" (przycisk)
    │       │
    │       ▼
    │   [Popup: 3 pola (imię, email, miasto)]
    │       │
    │       ▼
    │   PDF pobrany + automatyczny e-mail z linkiem
    │
    └── "Umów wizytę" (przycisk)
            │
            ▼
        Krok 5 (dane kontaktowe + pytanie diagnostyczne)
            │
            ▼
        Potwierdzenie: "Oddzwonimy w 2h"
```

**Zalety:**
- Użytkownik może pobrać PDF bez podawania telefonu (niższe tarcie)
- Jeśli pobierze PDF → mamy e-mail → remarketing
- Jeśli pójdzie dalej → mamy telefon → gorący lead
- Konkurencja daje formularz 6 pól. My dajemy wizard + opcjonalny PDF. Zmiażdżymy ich.

---

## ✅ GATEKEEPER REVIEW (Manager QA)

- [x] **Czy generyczne formularze zostały usunięte?** → **TAK** — Wszystkie formularze zastąpione Wizardem 5-krokowym (SOS: 3-krokowy prewencyjny).
- [x] **Czy wizard jest spersonalizowany (pyta o realne parametry)?** → **TAK** — Metraż, rok budowy, ocieplenie, wentylacja, budżet.
- [x] **Czy lead magnety są zintegrowane z wizardem?** → **TAK** — Krok 4: "Pobierz poradnik" (3 pola) lub "Umów wizytę" (krok 5).
- [x] **Czy ścieżka dla Awarii różni się od Premium?** → **TAK** — Awaria: SOS tel: + 3-krokowy wizard prewencyjny. Premium: 5-krokowy kalkulator kosztów.
- [x] **Czy konkurencja jest zmiażdżona?** → **TAK** — Oni mają generyczne quizy z gówno-treścią. My mamy inżynierski wizard z realnymi danymi i wartościowymi e-bookami.

**Ocena końcowa Manager QA:**
**✅ MAKIETY V2 ZATWIERDZONE — Wizardy zamiast formularzy, lead magnety w lejku.**
Zero generycznych formularzy. Zero lania wody. Gotowe do implementacji w Astro (po Task 5).