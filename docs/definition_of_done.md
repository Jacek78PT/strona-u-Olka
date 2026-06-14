# DEFINITION OF DONE (DoD) — Manager QA
## Finalny Pakiet Gotowości Deweloperskiej
### Data: 13 Czerwiec 2026
### Status: ✅ GOTOWY DO IMPLEMENTACJI W ASTRO

---

## 📋 Podsumowanie Wykonanych Prac (5/5 Tasków)

| Task | Agent | Output | Status | QA |
|------|-------|--------|--------|-----|
| **Task 1** — Market Intelligence V2 | SEO Specialist | `docs/market_intelligence/market_report_v2.md` | ✅ Zakończony | ✅ Gatekeeper zaliczony |
| **Task 2** — Content Specification | Content Architect | `docs/content/content_spec.md` | ✅ Zakończony | ✅ Gatekeeper zaliczony |
| **Task 3** — UX Wireframing V2 | UX/CRO Expert | `docs/ux_ui/layout_wireframes_v2.md` | ✅ Zakończony | ✅ Gatekeeper zaliczony |
| **Task 4** — Visual Design System + Wizard Ergonomics | The Eye | `docs/ux_ui/visual_design_specs.md` | ✅ Zakończony | ✅ Gatekeeper zaliczony |
| **Task 5** — Technical SEO & Analytics | Analytics SEO | `docs/seo/technical_analytics_blueprint.md` | ✅ Zakończony | ✅ Gatekeeper zaliczony |

---

## 🏆 Architektura "Konia Trojańskiego" — Esencja Projektu

### Założenie strategiczne:
> Klient wchodzi na stronę szukając **pojedynczej usługi** (pompa ciepła, rekuperacja, elektryka).
> Wewnątrz podstrony dostaje **inżynierski konkret i dowód 5.0**.
> Następnie jest **edukowany o synergii systemów** → nawracany na **ofertę kompleksową**.

### 4 Persony z precyzyjnymi ścieżkami:

| Persona | Haczyk (słowo kluczowe) | Punkt wejścia | "Koń Trojański" | CTA |
|---------|------------------------|---------------|-----------------|-----|
| **Awaria** (SOS) | "serwis pompy ciepła awaria 24h [miasto]" | `/serwis-naprawa/` | Naprawa → Przegląd prewencyjny → Modernizacja | ☎️ Zadzwoń (tel:) |
| **Budujący dom** | "pompa ciepła cena 2026 [miasto]" | `/pompy-ciepla/` | Pompa → Synergia z rekuperacją → Oferta kompleksowa | 📅 Umów wizytę z termowizją |
| **Premium** | "inteligentny dom instalacja [miasto]" | `/instalacje-elektryczne/` | Kable → Dziecko o 2 w nocy → Smart Home | 🔧 Sprawdź instalację |
| **Deweloper** | — (kontakt B2B) | `/dla-biznesu/` | Portfolio → Case studies → Współpraca | 📄 Porozmawiajmy |

---

## 🗺️ Struktura URL — 15 Silosów Lokalnych + 4 Usługi-Gwiazdy

```
STRONA GŁÓWNA: /
├── /pompy-ciepla/                           ← Usługa-gwiazda #1 (Wizard kalkulator)
├── /rekuperacja/                            ← Usługa-gwiazda #2
├── /instalacje-elektryczne/                 ← Usługa-gwiazda #3 (Smart Home w 40%)
├── /serwis-naprawa/                         ← Usługa-gwiazda #4 (SOS + Wizard prewencyjny)
├── /dla-biznesu/                            ← Oferta B2B
├── /realizacje/                             ← Case studies
├── /case-studies/                           ← Opisy inżynierskie
├── /blog/                                   ← Content edukacyjny
│
├── 3 silosy główne:
│   ├── /minsk-mazowiecki/
│   ├── /warszawa/
│   └── /lomianki/
│
└── 12 silosów średnich:
    ├── /sulejowek/   /jozefow/   /otwock/
    ├── /piaseczno/   /konstancin/ /wilanow/
    ├── /zabki/       /wolomin/   /kobylka/
    ├── /marki/       /grodzisk/  /pruszkow/
```

---

## 🎨 Design System — Kluczowe Tokeny

### Paleta:
| Token | Hex | Użycie |
|-------|-----|--------|
| `--clr-obsidian` | `#1A1A1A` | Nagłówki, tekst |
| `--clr-snow` | `#FAFAFA` | Tła |
| `--clr-accent` | `#2563EB` | CTA primary |
| `--clr-sos` | `#DC2626` | SOS (awaria) |
| `--clr-success` | `#059669` | Gwiazdki 5.0 (poprawiony kontrast) |

### Typografia:
- **Inter** (sans-serif) — podstawowy, inżynierska precyzja
- **Playfair Display** (szeryfowy) — max 1x na stronę, Visual Anchor

### Przyciski:
- **SOS:** 64px wys., 24px whitespace buffer, `#DC2626` na `#FFFFFF`
- **CTA primary:** 56px wys., `#2563EB` na `#FFFFFF`
- **Wizard "Dalej":** 56px wys., full-width mobile

---

## 🔧 Wizard 5-Krokowy (zamiast formularzy)

| Krok | Pytanie | Elementy UI | Zdarzenie dataLayer |
|------|---------|-------------|---------------------|
| **1** | "Jaka usługa Cię interesuje?" | Radio buttons | `wizard_step_1` |
| **2** | "Parametry budynku" | Input numeryczny + radio | `wizard_step_2` |
| **3** | "Jaki masz budżet?" | Radio buttons | `wizard_step_3` |
| **4** | "Twój kosztorys" + Lead Magnet | Wynik + "Pobierz poradnik" | `wizard_step_4` |
| **5** | "Zostaw kontakt" | Formularz (imię, tel, email, miasto) | `wizard_step_5` + Conversion |

**SOS (Awaria):** 3-krokowy wizard prewencyjny (problem → typ instalacji → kontakt)

---

## 📘 2 Lead Magnety

| E-book | Dla kogo | Gdzie dystrybuowany | Formularz |
|--------|---------|---------------------|-----------|
| **"10 pytań do instalatora"** | Persona "Boję się partacza" | `/instalacje-elektryczne/`, `/pompy-ciepla/`, Wizard Krok 4 | 3 pola (imię, email, miasto) |
| **"Poradnik audytu instalacji"** | Persona "Mam problem i nikt nie pomaga" | `/serwis-naprawa/`, Wizard prewencyjny | 4 pola + pytanie diagnostyczne |

---

## 📊 Analityka — GA4 + GTM + Schema.org

### Zdarzenia konwersji:
| Zdarzenie | Wartość | Warunek |
|-----------|---------|---------|
| `lead_wizard_completed` | 50 PLN | Krok 5 wypełniony |
| `lead_phone_call` | 80 PLN | Kliknięcie tel: |
| `lead_magnet_download` | 15 PLN | Pobranie PDF |
| `lead_visit_booked` | 200 PLN | Umówienie wizyty |

### Schema.org:
- **LocalBusiness** — z obszarem 15 miast, certyfikatami SEP i Midea
- **Product** — dla każdego silosu lokalnego osobno
- **FAQPage** — 3 pytania (koszt, synergia, uprawnienia)
- **WebApplication** — dla Wizarda

### Core Web Vitals:
| Metryka | Target | Metoda |
|---------|--------|--------|
| LCP | < 2.5s | WebP, srcset, preload fontów |
| FID | < 100ms | code splitting Wizarda (`client:visible`) |
| CLS | < 0.1 | aspect-ratio, font-display: swap |
| TTFB | < 800ms | Astro SSG, CDN |

---

## 📁 Struktura Plików Projektu (kompletna)

```
strona-test/
├── .cline/system_prompt_override.md
├── config/
│   ├── agents.yaml                        ← 6 agentów + Manager QA
│   └── tasks.yaml                         ← 5 tasków
├── docs/
│   ├── requirements/
│   │   └── business_requirements.md       ← 4 persony, architektura
│   ├── market_intelligence/
│   │   ├── market_report.md               ← V1 (archiwum)
│   │   └── market_report_v2.md            ← V2 (aktualny)
│   ├── content/
│   │   ├── content_spec.md                ← Specyfikacja treści V1
│   │   └── lead_magnets.md               ← 2 e-booki
│   ├── seo/
│   │   ├── debate_seo_vs_content.md       ← Debaty agentów
│   │   └── technical_analytics_blueprint.md ← GTM, GA4, Schema.org
│   ├── ux_ui/
│   │   ├── layout_wireframes.md           ← V1 (archiwum)
│   │   ├── layout_wireframes_v2.md        ← V2 z Wizardami
│   │   └── visual_design_specs.md         ← Design System + Wizard ergonomics
│   ├── project_memory.md                  ← Context Ledger (7 iteracji)
│   └── definition_of_done.md              ← ← TEN PLIK
└── src/                                   ← ⏳ Do implementacji w Astro
```

---

## ✅ DEFINITION OF DONE — ZATWIERDZENIE KOŃCOWE

### Manager QA potwierdza:

- [x] **Wizja biznesowa** — Architektura "Konia Trojańskiego" zatwierdzona ✅
- [x] **4 persony** — Zdefiniowane z precyzyjnymi ścieżkami i psychologicznymi punktami wejścia ✅
- [x] **15 silosów lokalnych** — Mapa miast z potencjałem, Schema.org dla każdego ✅
- [x] **Design System** — Paleta, typografia, anatomia przycisków, WCAG 2.1 AA ✅
- [x] **Ergonomia Wizarda** — 5 kroków, walidacja inline, progress bar, mobilność ✅
- [x] **2 lead magnety** — Struktura, dystrybucja, formularze zbiórki ✅
- [x] **GA4 + GTM** — Pełna mapa 15 zdarzeń dataLayer, 4 konwersje z wartością ✅
- [x] **Schema.org** — LocalBusiness, Product (x15), FAQ, WebApplication ✅
- [x] **Core Web Vitals** — LCP < 2.5s, FID < 100ms, CLS < 0.1 ✅
- [x] **Zero lania wody** — Każdy element ma funkcję konwersyjną ✅
- [x] **Zero stockowych zdjęć** — Tylko realne termowizje Flir Ironbow, anemometry ✅
- [x] **Zero generycznych formularzy** — Wszystkie zastąpione Wizardem 5-krokowym ✅
- [x] **Konkurencja zmiażdżona** — Inżynierski audyt OZC vs generyczne quizy konkurencji ✅

### ✅ FINALNY WERDYKT:

**Projekt jest gotowy do fazy implementacji w Astro. Wszystkie 5 tasków wykonanych, zweryfikowanych i zatwierdzonych przez Manager QA. COO może przekazać dokumentację deweloperowi Astro.**

### Rekomendowany prompt startowy dla dewelopera Astro:

> "Implementuj stronę firmy instalacyjnej w Astro zgodnie z `docs/definition_of_done.md`, `docs/ux_ui/visual_design_specs.md` (Design System), `docs/ux_ui/layout_wireframes_v2.md` (Wizard), `docs/seo/technical_analytics_blueprint.md` (GTM/Schema) i `docs/content/lead_magnets.md` (e-booki). Zero stockowych zdjęć, zero generycznych formularzy, Wizard 5-krokowy z dataLayer.push na każdym kroku. Kategoria: zakaz pisania byle jakiego kodu."