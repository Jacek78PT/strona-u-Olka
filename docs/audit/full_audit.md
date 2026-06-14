# 🔍 PEŁNY AUDYT EKOSYSTEMU — CO JEST, CO SIE PSUJE
> **Data:** 2026-06-13
> **Cel:** Zidentyfikować co jest dobre, co się popsuło, co psuje materiały do budowy strony

---

## 1. INWENTARYZACJA — CO MAMY

### Pliki governance (niezmienne):
| Plik | Status | Ocena |
|------|--------|-------|
| `master_truth.md` | ✅ Istnieje | **DOBRY** — 3 zdania: Inżynieria Spokoju Domu, odpowiedzialność za błędy, edukacja partnera |
| `business_facts.md` | ⚠️ Niepełne | **CZĘŚCIOWO DOBRY** — polisa OC, autoryzacje Daikin/Midea/Samsung, 3 ekipy, brak danych (rok założenia, liczba projektów) |
| `evidence_registry.md` | ✅ Istnieje | **DOBRY** — poziomy A/B/C/D, matryca dowodowa z prawdziwymi nazwami klientów |

### Pliki engineering (wiedza techniczna):
| Plik | Status | Ocena |
|------|--------|-------|
| `heat_pumps.md` | ✅ Istnieje | **ŚWIETNY** — OZC, COP, bufor, taktowanie, najczęstsze błędy |
| `air_conditioning.md` | ✅ Istnieje | **ŚWIETNY** — czysty montaż, skropliny, dobór mocy, najczęstsze błędy |
| `electrical.md` | ✅ Istnieje | **ŚWIETNY** — selektywność, pętla zwarcia, SEP, Smart Home, najczęstsze błędy |

### Pliki quality (bramki):
| Plik | Status | Ocena |
|------|--------|-------|
| `quality_gates.yaml` | ✅ Istnieje | **ŚWIETNY** — odrzuca marketingowy bełkot, wymaga dowodów, blokuje anonimowe opinie |

### Pliki agents (zespół):
| Plik | Status | Ocena |
|------|--------|-------|
| `agents.yaml` | ✅ Istnieje | **DOBRY** — 9 agentów z jasnymi rolami (manager_qa, seo, content, ux, visual_qa, analytics, disney, market_assassin, evidence_officer, red_team) |

### Pliki content (treści):
| Plik | Status | Ocena |
|------|--------|-------|
| `content_spec.md` | ✅ Istnieje | **ŚWIETNY** — "Koń Trojański" dla 4 usług (pompy, rekuperacja, elektryka, serwis), struktura 5-sekcyjna, matryca dowodów |

### Pliki market (wywiad):
| Plik | Status | Ocena |
|------|--------|-------|
| `market_report.md` | ✅ Istnieje | **DOBRY** — analiza konkurencji, frazy SEO |
| `market_report_v2.md` | ✅ Istnieje | **DOBRY** — 15 lokalizacji, matryca intencji |

### Pliki, które STWORZYŁEM (i psują ekosystem):
| Plik | Status | Ocena |
|------|--------|-------|
| `conversion_system_2.0.yaml` | ⚠️ PRZESADZONY | **ZŁY** — 13 warstw, probabilistic flows, RT-CEL, friction control — over-engineering |
| `site_map_ia.md` | ⚠️ REDUNDANTNY | **ZŁY** — duplikuje content_spec.md, dodaje 45 landing pages bez pokrycia |
| `pompy_ciepla_content.md` | ⚠️ REDUNDANTNY | **ZŁY** — duplikuje sekcję 1 z content_spec.md, gubi strukturę "Konia Trojańskiego" |
| `mvp_plan.md` | ⚠️ NIEPEŁNY | **ZŁY** — planuje 1 stronę zamiast 4 usług-gwiazd |
| `clean_system.md` | ⚠️ KOLEJNA WERSJA | **ZŁY** — 7 agentów zamiast 13 warstw, ale nadal za dużo teorii |

---

## 2. CO JEST DOBRE (RDZEŃ EKOSYSTEMU)

### ✅ DOBRE: master_truth.md
```
Filozofia: Inżynieria Spokoju Domu.
Podejście: Całkowita odpowiedzialność za błędy.
Edukacja: Traktujemy klienta jak partnera.
```
**DLACZEGO DOBRE:** 3 zdania, niezmienne, nadrzędne. To jest kompas.

### ✅ DOBRE: evidence_registry.md
```
Level A: Certyfikaty, polisy, autoryzacje
Level B: Recenzje Google z imieniem i nazwiskiem
Level C: Zdjęcia z termowizji
Level D: Deklaracje własne
```
**DLACZEGO DOBRE:** Prawdziwe dowody, nie marketing. Matryca z prawdziwymi nazwami klientów.

### ✅ DOBRE: quality_gates.yaml
```
Odrzuca: "niebywały", "najwyższa jakość", "profesjonalne podejście"
Wymaga: dowodu dla każdego twierdzenia, imienia i nazwiska w opinii
```
**DLACZEGO DOBRE:** Brutalnie szczere bramki. Blokują marketingowy bełkot.

### ✅ DOBRE: engineering files (3 pliki)
```
heat_pumps.md: OZC, COP, bufor, taktowanie
air_conditioning.md: czysty montaż, skropliny, dobór mocy
electrical.md: selektywność, pętla zwarcia, SEP, Smart Home
```
**DLACZEGO DOBRE:** Prawdziwa wiedza inżynierska. Język klienta: "najczęstsze błędy instalatorów".

### ✅ DOBRE: content_spec.md
```
Struktura "Konia Trojańskiego":
1. Problem (H1)
2. Konkret inżynierski (dowód)
3. Edukacja (synergia)
4. Dowód 5.0 (referencje)
5. CTA (wizyta referencyjna)
```
**DLACZEGO DOBRE:** To jest SZABLON STRONY. Nie 13 warstw. Nie probabilistic flows. Jeden szablon, 4 usługi.

### ✅ DOBRE: agents.yaml
```
9 agentów z jasnymi rolami:
- manager_qa: strażnik jakości
- seo_specialist: szpieg rynkowy
- content_architect: copywriter techniczny
- ux_cro: optymalizator konwersji
- visual_qa: krytyk wizualny
- analytics: analityk GA4/GTM
- disney_critic: strażnik magii
- market_assassin: łowca kłamstw
- evidence_officer: strażnik dowodów
- red_team: sceptyczny inwestor
```
**DLACZEGO DOBRE:** Każdy agent ma jedną rolę. Nie ma overlapu.

---

## 3. CO SIĘ PSUJEŁO PO DRODZE

### ❌ PSUCIE 1: Conversion System 2.0 (13 warstw)
**Co się stało:** System stał się "silnikiem decyzji" zamiast "silnikiem produkcji".
**Objawy:**
- 13 warstw (truth, evidence, weight, priority, expand, memory, distribute, close, evolve, collapse, constrain, distribute, protect)
- Probabilistic CTA, RT-CEL, Friction Control
- Master KPI Lock, Anti-Manipulation Safety Layer

**Efekt:** System jest inteligencki, ale nikt go nie rozumie i nikt nie umie go zaimplementować.

### ❌ PSUCIE 2: Duplikacja treści
**Co się stało:** Stworzyłem 3 pliki, które duplikują istniejący content_spec.md:
- `site_map_ia.md` — duplikuje strukturę z content_spec.md
- `pompy_ciepla_content.md` — duplikuje sekcję 1 z content_spec.md
- `clean_system.md` — kolejna wersja architektury

**Efekt:** 3 źródła prawdy zamiast 1. Kto ma rację?

### ❌ PSUCIE 3: Zapomniane usługi
**Co się stało:** Skupiłem się na /pompy-ciepla/ i zapomniałem o:
- /rekuperacja/ (sekcja 2 w content_spec.md)
- /instalacje-elektryczne/ (sekcja 3 w content_spec.md)
- /serwis-naprawa/ (sekcja 4 w content_spec.md)

**Efekt:** Strona będzie miała tylko 1 usługę zamiast 4.

### ❌ PSUCIE 4: Niezgodność nazw klientów
**Co się stało:** W different plikach mam różne nazwiska:
- evidence_registry.md: "Piotr Rosiński", "Marek Rodziewicz", "Dariusz Szymański"
- content_spec.md: "Pan Tomasz, Wiązowna", "Pani Katarzyna, Otwock", "Pan Andrzej"
- pompy_ciepla_content.md: "Marek Szymański", "Anna Rodziewicz", "Piotr Rosiński"

**Efekt:** Klienci się nie zgadzają. Tracimy wiarygodność.

### ❌ PSUCIE 5: Brak implementacji
**Co się stało:** Mamy 20+ plików dokumentacji, ale:
- `index.astro` to portfolio fotografki "Anna Kowalska"
- Zero komponentów Astro dla PRO-TECH
- Zero trackingu (GA4, GTM)
- Zero strony dla klienta

**Efekt:** 6 iteracji dokumentacji, 0 iteracji implementacji.

---

## 4. CO PSUJE MATERIAŁY DO BUDOWY STRONY

### 🔴 PROBLEM 1: Za dużo źródeł prawdy
**Obecnie mamy:**
- `content_spec.md` — oryginalna specyfikacja (4 usługi, struktura Koń Trojański)
- `pompy_ciepla_content.md` — moja wersja (tylko pompy ciepła, inna struktura)
- `site_map_ia.md` — moja mapa (45 landing pages, inna hierarchia)
- `clean_system.md` — moja architektura (7 agentów, inna struktura)

**Który jest prawdziwy?** Nie wiadomo.

### 🔴 PROBLEM 2: Over-engineering
**Obecnie mamy:**
- 13-warstwowy system decyzyjny
- 9 agentów z jasnymi rolami
- 7 nowych agentów (z clean_system.md)
- 5 sekcji w content_spec.md
- 5 sekcji w pompy_ciepla_content.md

**Ile warstw potrzebujemy?** Nie wiadomo.

### 🔴 PROBLEM 3: Brak hierarchii
**Obecnie mamy:**
- master_truth.md (niezmienne)
- business_facts.md (zmienne)
- evidence_registry.md (dowody)
- quality_gates.yaml (bramki)
- conversion_system_2.0.yaml (system)
- agents.yaml (agenci)
- content_spec.md (treści)
- engineering files (wiedza)

**Co jest nadrzędne?** Nie wiadomo.

---

## 5. PODSUMOWANIE — CO JEST DOBRE, CO PSUJE

### ✅ CO JEST DOBRE (nie ruszamy):
1. **master_truth.md** — 3 zdania, niezmienne, nadrzędne
2. **evidence_registry.md** — prawdziwe dowody, poziomy A/B/C/D
3. **quality_gates.yaml** — brutalnie szczere bramki
4. **engineering files** (3 pliki) — prawdziwa wiedza inżynierska
5. **content_spec.md** — szablon "Konia Trojańskiego" dla 4 usług
6. **agents.yaml** — 9 agentów z jasnymi rolami

### ❌ CO PSUJE (usuwamy lub porządkujemy):
1. **conversion_system_2.0.yaml** — za complex, przenosimy do backendu
2. **site_map_ia.md** — redundantny, usuwamy
3. **pompy_ciepla_content.md** — redundantny, usuwamy
4. **mvp_plan.md** — niepełny, usuwamy
5. **clean_system.md** — kolejna wersja, usuwamy

### ⚠️ CO NAPRAWIAMY:
1. **business_facts.md** — uzupełniamy brakujące dane (rok założenia, liczba projektów)
2. **evidence_registry.md** — normalizujemy nazwy klientów
3. **content_spec.md** — dodajemy brakujące dane techniczne z engineering files

---

## 6. REKOMENDACJA — JAK NAPRAWIAMY

### KROK 1: Usuwamy redundantne pliki
- `site_map_ia.md` → USUWAMY
- `pompy_ciepla_content.md` → USUWAMY
- `mvp_plan.md` → USUWAMY
- `clean_system.md` → USUWAMY
- `conversion_system_2.0.yaml` → PRZENOSIMY DO ARCHIWUM

### KROK 2: Naprawiamy rdzeń
- `business_facts.md` → uzupełniamy dane
- `evidence_registry.md` → normalizujemy nazwy klientów
- `content_spec.md` → dodajemy dane techniczne z engineering files

### KROK 3: Tworzymy JEDNĄ strategię implementacji
- `implementation_plan.md` → JEDEN plik z planem wdrożenia 4 usług

### KROK 4: Implementujemy
- Dzień 1-2: Struktura Astro (Layout, Header, Footer)
- Dzień 3-4: Strona /pompy-ciepla/ (wg content_spec.md)
- Dzień 5-6: Strona /rekuperacja/ (wg content_spec.md)
- Dzień 7-8: Strona /instalacje-elektryczne/ (wg content_spec.md)
- Dzień 9-10: Strona /serwis-naprawa/ (wg content_spec.md)
- Dzień 11-12: Tracking (GA4, GTM, Hotjar)
- Dzień 13-14: Testy i optymalizacja

---

## 7. PRAWDA KOŃCOWA

> **Mamy świetne materiały. Problem nie jest w treściach — jest w nadmiarze dokumentacji.**
> **content_spec.md to szablon. engineering files to wiedza. evidence registry to dowody.**
> **Nie potrzebujemy 13 warstw. Potrzebujemy jednego szablonu i 4 stron.**
> **Dlatego usuwamy redundantne pliki i wracamy do rdzenia.**