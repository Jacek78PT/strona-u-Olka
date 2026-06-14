# Business Requirements — Firma Instalacyjna (Architektura "Konia Trojańskiego")

## Filozofia Strony: System "Konia Trojańskiego"

Zamiast abstrakcyjnych podstron premium tworzymy **podstrony pod usługi-gwiazdy**, które wewnątrz posiadają strukturę "Edukacji i Nawrócenia".

### Schemat przepływu klienta:
```
[Klient szuka: "Pompa ciepła Mińsk"]
         │
         ▼
  ┌─────────────────────────────┐
  │  /pompy-ciepla/             │  ← Usługa-gwiazda (punkt wejścia)
  │  (inżynierski konkret,      │
  │   parametry COP,            │
  │   dowód 5.0 w Google)       │
  └──────────┬──────────────────┘
             │
             ▼
  ┌─────────────────────────────┐
  │  Sekcja Edukacyjna:         │  ← "Wnętrze Konia"
  │  "Dlaczego sama pompa       │
  │   to za mało?"              │
  │  (synergia z rekuperacją,   │
  │   fizyką budynku, fakty)    │
  └──────────┬──────────────────┘
             │
             ▼
  ┌─────────────────────────────┐
  │  CTA: Kompleksowa instalacja│  ← Nawrócenie na ofertę premium
  │  pod klucz / wizyta         │
  │  referencyjna               │
  └─────────────────────────────┘
```

## 4 Persony Klientów

### Persona 1: AWARIA (haczyk: `/serwis-naprawa/`)
**Opis:** Klient z nagłą awarią instalacji (zalanie, brak ogrzewania, awaria pieca).
**Intencja:** Natychmiastowy kontakt, szybka diagnoza, naprawa.
**Punkt wejścia:** "serwis pompy ciepła [miasto]", "naprawa instalacji awaria 24h"
**Kanał:** Mobile-first, telefon widoczny w 1 sekundę.
**Haczyk "Koń Trojański":** Szuka naprawy → dostaje serwis + ofertę prewencyjną (modernizacja).

### Persona 2: BUDUJĄCY DOM (haczyk: `/pompy-ciepla/` lub `/rekuperacja/`)
**Opis:** Inwestor indywidualny budujący dom jednorodzinny.
**Intencja:** Szuka konkretnej technologii, porównuje parametry.
**Punkt wejścia:** "pompa ciepła cena", "rekuperacja dom", "instalacje elektryczne projekt"
**Kanał:** Desktop + mobile, lejek edukacyjny.
**Haczyk "Koń Trojański":** Szuka pompy → dostaje wykres COP + synergię z rekuperacją → ofertę kompleksową.

### Persona 3: PREMIUM (haczyk: ukryty w elektryce — Smart Home)
**Opis:** Klient wymagający, inwestujący w inteligentny dom / systemy premium.
**Intencja:** Szuka autorytetu, certyfikatów, referencji.
**Punkt wejścia:** "instalacje elektryczne [miasto]" → znajduje Smart Home.
**Kanał:** Desktop, case study.
**Haczyk "Koń Trojański":** Szuka kabli → dostaje historię o dziecku o 2 w nocy, automatyce CO₂ i czujnikach obecności obniżających rachunki.

### Persona 4: DEWELOPER / BIZNES (ścieżka: `/dla-biznesu/`)
**Opis:** Firma deweloperska / generalny wykonawca.
**Intencja:** Partner B2B do instalacji na osiedlach / budynkach wielorodzinnych.
**Punkt wejścia:** bezpośredni kontakt, polecenie, portfolio.
**Kanał:** Desktop, dedykowana oferta B2B.

## Architektura URL (Struktura Silosów)

```
STRONA GŁÓWNA: /
├── /pompy-ciepla/              ← Usługa-gwiazda nr 1 (największy ruch)
│   ├── sekcja: parametry COP, dobór termowizją
│   ├── sekcja: "Dlaczego sama pompa to za mało?" ← edukacja → synergia
│   └── CTA: Kompleksowa instalacja / wizyta referencyjna
├── /rekuperacja/               ← Usługa-gwiazda nr 2
│   ├── sekcja: anemometr, wyliczenia przepływów
│   ├── sekcja: synergia z pompą ciepła i fizyką budynku
│   └── CTA: Projekt instalacji wentylacyjnej
├── /instalacje-elektryczne/    ← Usługa-gwiazda nr 3 (wewnątrz: Smart Home)
│   ├── sekcja: bezpieczeństwo, norma SEP
│   ├── sekcja: "Smart Home ukryty w instalacji" ← historia o dziecku o 2 w nocy
│   └── CTA: Inteligentny dom / systemy premium
├── /serwis-naprawa/            ← Haczyk na personę Awaria
│   ├── sekcja: naprawy po innych ekipach
│   ├── sekcja: fabryczny serwis Midea
│   ├── sekcja: lokalizacja wycieków
│   └── CTA: Umów przegląd / Zapobiegaj awariom
├── /dla-biznesu/               ← Oferta B2B / Deweloper
│   ├── portfolio realizacji
│   ├── referencje
│   └── case studies skalowanych projektów
├── /realizacje/                ← Case studies z danymi technicznymi
├── /case-studies/              ← Dogłębne opisy inżynierskie
└── /blog/                      ← Content edukacyjny
```

## Usługi-Gwiazdy i Ich "Konie Trojańskie"

| Usługa-gwiazda | URL | Haczyk wejścia | "Koń" w środku |
|---------------|-----|----------------|----------------|
| Pompy ciepła | `/pompy-ciepla/` | COP, parametry, cena | Synergia z rekuperacją → oferta kompleksowa |
| Rekuperacja | `/rekuperacja/` | Przepływy, wentylacja, CO₂ | Fizyka budowli → projekt całościowy |
| Elektryka | `/instalacje-elektryczne/` | Bezpieczeństwo, kable | Smart Home → systemy premium, automatyka |
| Serwis/Naprawa | `/serwis-naprawa/` | Awaria 24h | Przegląd prewencyjny → modernizacja |

## Cel Biznesowy
Pozyskanie **10-12 kontraktów premium rocznie** poprzez stronę internetową z wykorzystaniem systemu "Konia Trojańskiego" — klient wchodzi po konkretną usługę, a wychodzi z ofertą kompleksową.