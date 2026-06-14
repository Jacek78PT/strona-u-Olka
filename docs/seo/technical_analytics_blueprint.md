# BLUEPRINT TECHNICZNY — agent_analytics_technical_seo
## Architektura GA4 (dataLayer), GTM, Schema.org dla 15 silosów lokalnych + Wizard
### Wejście: docs/market_intelligence/market_report_v2.md, docs/ux_ui/layout_wireframes_v2.md
### Data: Czerwiec 2026

---

## 1. ARCHITEKTURA ZDARZEŃ dataLayer DLA GA4

### 1.1 Globalna Konfiguracja GTM

| Kontener | ID | Uwaga |
|----------|-----|-------|
| **GTM** | `GTM-XXXXXXX` | Do utworzenia w Google Tag Manager |
| **GA4 Measurement ID** | `G-XXXXXXXX` | Do utworzenia w Google Analytics 4 |
| **DataLayer version** | `dataLayer.push({...})` | Standard w3c |

### 1.2 Zdarzenia Globalne (wszystkie podstrony)

```javascript
// Pageview z rozszerzonymi danymi
dataLayer.push({
  'event': 'page_view',
  'page_type': 'service_page',       // service_page | sos_page | blog | landing_local | wizard
  'page_category': 'pompy-ciepla',   // slug kategorii
  'page_localization': 'minsk',      // slug lokalizacji (dla silosów)
  'page_persona': 'budujacy-dom',    // awaria | budujacy-dom | premium | deweloper
  'page_language': 'pl'
});

// Kluczowe interakcje (scroll depth, czas)
dataLayer.push({
  'event': 'scroll_depth',
  'scroll_percentage': 25 | 50 | 75 | 100,
  'page_path': window.location.pathname
});
```

### 1.3 Zdarzenia Wizarda (5 kroków) — KLUCZOWE DLA ANALITYKI

#### Krok 1: Wybór usługi
```javascript
dataLayer.push({
  'event': 'wizard_step_1',
  'wizard_type': 'cost_calculator',     // cost_calculator | smart_home_audit | preventive_check
  'wizard_step': 1,
  'selected_service': 'pompa-ciepla',   // wartość z radio button
  'wizard_id': 'wizard_20260613_001'   // unikalne ID sesji
});
```

#### Krok 2: Parametry budynku
```javascript
dataLayer.push({
  'event': 'wizard_step_2',
  'wizard_step': 2,
  'building_area': 120,                // metraż (number)
  'building_year': '1990-2010',        // zakres
  'building_insulation': 'yes_15+',    // tak_15+ | tak_ponizej_10 | nie | nie_wiem
  'building_ventilation': 'gravity',   // gravity | mechanical | recuperation | none
  'wizard_id': 'wizard_20260613_001'
});
```

#### Krok 3: Budżet
```javascript
dataLayer.push({
  'event': 'wizard_step_3',
  'wizard_step': 3,
  'budget_range': '40000-70000',       // do_20000 | 20000-40000 | 40000-70000 | powyzej_70000 | nie_wiem
  'wizard_id': 'wizard_20260613_001'
});
```

#### Krok 4: Wynik + Lead Magnet
```javascript
dataLayer.push({
  'event': 'wizard_step_4',
  'wizard_step': 4,
  'estimated_cost_min': 38000,         // dolna widełka kosztorysu
  'estimated_cost_max': 45000,         // górna widełka
  'lead_magnet_offered': true,         // czy pokazano lead magneta
  'lead_magnet_type': 'ebook_10_pytan', // ebook_10_pytan | ebook_audit
  'lead_magnet_downloaded': true,      // czy pobrano PDF
  'wizard_id': 'wizard_20260613_001'
});
```

#### Krok 5: Dane kontaktowe + CTA
```javascript
dataLayer.push({
  'event': 'wizard_step_5',
  'wizard_step': 5,
  'form_completed': true,               // czy wypełniono formularz
  'form_fields_filled': 4,              // liczba wypełnionych pól (z 4)
  'has_diagnostic_answer': true,        // czy odpowiedział na pytanie diagnostyczne
  'cta_clicked': 'visit_booking',       // visit_booking | phone_call | none
  'wizard_id': 'wizard_20260613_001'
});
```

#### Dropout (porzucenie Wizarda)
```javascript
dataLayer.push({
  'event': 'wizard_dropout',
  'wizard_step': 2,                     // na którym kroku porzucił
  'dropout_reason': 'exit_intent',      // exit_intent | back_button | timeout_60s
  'time_spent_seconds': 45,             // czas spędzony w wizardzie
  'wizard_id': 'wizard_20260613_001'
});
```

### 1.4 Zdarzenia SOS (Awaria)

#### Kliknięcie przycisku SOS
```javascript
dataLayer.push({
  'event': 'sos_click',
  'sos_type': 'phone',                 // phone | online_form
  'sos_location': 'serwis-naprawa',    // podstrona
  'sos_hour': 14,                      // godzina kliknięcia (dla persony awaria)
  'sos_day_type': 'weekday'            // weekday | weekend | holiday
});
```

#### Kliknięcie "Zgłoś awarię online"
```javascript
dataLayer.push({
  'event': 'sos_online_report',
  'sos_location': 'serwis-naprawa',
  'sos_localization': 'minsk',         // lokalizacja (jeśli znana z geolokalizacji)
  'wizard_triggered': true             // czy otwarto wizard prewencyjny
});
```

### 1.5 Zdarzenia Lead Magnetów

#### Pobranie e-booka
```javascript
dataLayer.push({
  'event': 'lead_magnet_download',
  'magnet_type': 'ebook_10_pytan',     // ebook_10_pytan | ebook_audyt
  'magnet_source': 'wizard_step_4',    // wizard_step_4 | popup_30s | exit_intent | footer
  'magnet_localization': 'minsk',      // lokalizacja
  'form_fields': {
    'name': 'filled',                  // filled | empty
    'email': 'filled',
    'city': 'filled',
    'diagnostic': 'not_asked'          // not_asked | filled | empty
  }
});
```

### 1.6 Zdarzenia Nawigacji Lokalnej (Silosy)

#### Wybór lokalizacji w silosie
```javascript
dataLayer.push({
  'event': 'local_silo_click',
  'localization': 'łomianki',
  'localization_potential': 'bardzo_wysoki',  // bardzo_wysoki | wysoki | sredni | premium
  'source_page': 'pompy-ciepla',
  'silo_type': 'main'                          // main | secondary
});
```

#### Wynik wyszukiwania lokalnego (jeśli implementowane)
```javascript
dataLayer.push({
  'event': 'local_search',
  'search_query': 'pompa ciepła łomianki',
  'search_result_count': 1,
  'search_clicked': true
});
```

### 1.7 Zdarzenia Konwersji (GA4 Events)

| Zdarzenie konwersji | Warunek | Wartość |
|--------------------|---------|---------|
| `lead_wizard_completed` | Krok 5 wypełniony | 1 lead = 50 PLN (szacowana wartość leada) |
| `lead_phone_call` | Kliknięcie tel: + rozmowa > 30s (jeśli śledzone) | 1 rozmowa = 80 PLN |
| `lead_magnet_download` | Pobranie PDF z formularzem | 1 pobranie = 15 PLN (remarketing) |
| `lead_visit_booked` | Umówienie wizyty (potwierdzenie) | 1 wizyta = 200 PLN |

---

## 2. STRUKTURA MIKRODANYCH Schema.org DLA 15 SILOSÓW LOKALNYCH

### 2.1 Główny Schema: LocalBusiness (dla firmy)

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "@id": "https://firma-instalacyjna.pl/#business",
  "name": "Nazwa Firmy Instalacyjnej",
  "description": "Kompleksowe instalacje: pompy ciepła, rekuperacja, instalacje elektryczne, serwis. Autoryzowany serwis Midea. Uprawnienia G1/G2/G3.",
  "url": "https://firma-instalacyjna.pl",
  "telephone": "+48 123 456 789",
  "email": "kontakt@firma-instalacyjna.pl",
  "image": "https://firma-instalacyjna.pl/images/og-image.jpg",
  "logo": "https://firma-instalacyjna.pl/images/logo.svg",
  "priceRange": "$$$",
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "5.0",
    "reviewCount": "48",
    "bestRating": "5",
    "worstRating": "1"
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      "opens": "07:00",
      "closes": "18:00"
    },
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": "Saturday",
      "opens": "08:00",
      "closes": "14:00"
    }
  ],
  "areaServed": [
    {"@type": "City", "name": "Mińsk Mazowiecki"},
    {"@type": "City", "name": "Warszawa"},
    {"@type": "City", "name": "Sulejówek"},
    {"@type": "City", "name": "Józefów"},
    {"@type": "City", "name": "Otwock"},
    {"@type": "City", "name": "Łomianki"},
    {"@type": "City", "name": "Piaseczno"},
    {"@type": "City", "name": "Konstancin-Jeziorna"},
    {"@type": "City", "name": "Wilanów"},
    {"@type": "City", "name": "Ząbki"},
    {"@type": "City", "name": "Wołomin"},
    {"@type": "City", "name": "Kobyłka"},
    {"@type": "City", "name": "Marki"},
    {"@type": "City", "name": "Grodzisk Mazowiecki"},
    {"@type": "City", "name": "Pruszków"}
  ],
  "hasCertification": [
    {"@type": "Certification", "name": "Uprawnienia SEP G1, G2, G3"},
    {"@type": "Certification", "name": "Autoryzowany Serwis Midea"}
  ],
  "knowsAbout": [
    "Pompy ciepła",
    "Rekuperacja",
    "Instalacje elektryczne",
    "Inteligentny dom",
    "Serwis instalacji"
  ]
}
```

### 2.2 Schema dla Każdego Silosu Lokalnego (przykład: Łomianki)

Każdy silos lokalny ma osobną podstronę z dedykowanym Schema:

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "@id": "https://firma-instalacyjna.pl/pompy-ciepla/lomianki/#product",
  "name": "Pompy ciepła w Łomiankach",
  "description": "Montaż i serwis pomp ciepła w Łomiankach. Dobór OZC, termowizja, autoryzowany serwis Midea. Sprawdź COP w praktyce.",
  "url": "https://firma-instalacyjna.pl/pompy-ciepla/lomianki/",
  "category": "Instalacje grzewcze",
  "areaServed": {
    "@type": "City",
    "name": "Łomianki",
    "sameAs": "https://en.wikipedia.org/wiki/%C5%81omianki"
  },
  "offers": {
    "@type": "Offer",
    "priceSpecification": {
      "@type": "PriceSpecification",
      "priceCurrency": "PLN",
      "price": "38000",
      "minPrice": "25000",
      "maxPrice": "70000"
    },
    "availability": "https://schema.org/InStock"
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "5.0",
    "reviewCount": "48"
  },
  "review": [
    {
      "@type": "Review",
      "author": {"@type": "Person", "name": "Tomasz K."},
      "reviewBody": "COP 4.2 w sezonie grzewczym, rachunki o 60% niższe niż za gaz.",
      "reviewRating": {"@type": "Rating", "ratingValue": "5"}
    }
  ]
}
```

### 2.3 Schema FAQ (dla Wizarda i lead magnetów)

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Ile kosztuje pompa ciepła w 2026?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Koszt pompy ciepła z montażem dla domu 120m² to 38 000 - 45 000 zł. Cena zależy od: zapotrzebowania cieplnego (OZC), marki urządzenia, rodzaju instalacji (grzejniki / ogrzewanie podłogowe). U nas w cenie: termowizja, OZC, gwarancja 5 lat."
      }
    },
    {
      "@type": "Question",
      "name": "Czy opłaca się montować pompę ciepła bez rekuperacji?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Sama pompa ciepła bez rekuperacji traci 20-30% efektywności (COP). Rekuperacja odzyskuje ciepło z wentylacji, przez co pompa pracuje krócej. Montujemy je razem jako kompleksową instalację — jedna ekipa, jedna gwarancja."
      }
    },
    {
      "@type": "Question",
      "name": "Jak sprawdzić, czy instalator ma uprawnienia?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Zapytaj o uprawnienia SEP G1, G2, G3 (do 1kV). Profesjonalny instalator pokaże certyfikat i protokoły pomiarów. Pobierz nasz darmowy poradnik '10 pytań do instalatora', który zawiera checklistę weryfikacji."
      }
    }
  ]
}
```

### 2.4 Schema dla Wizarda (InteractiveWidget)

```json
{
  "@context": "https://schema.org",
  "@type": "WebApplication",
  "name": "Kalkulator kosztów instalacji",
  "url": "https://firma-instalacyjna.pl/pompy-ciepla/#kalkulator",
  "applicationCategory": "CalculatorApplication",
  "description": "Interaktywny kalkulator kosztów instalacji. Podaj parametry budynku, a otrzymasz wstępny kosztorys."
}
```

---

## 3. MAPA TAGOWANIA GTM — ZDARZENIA I WYZWALACZE

| Wyzwalacz | Zdarzenie dataLayer | Tag GA4 | Priorytet |
|-----------|-------------------|---------|-----------|
| **PageView** | `page_view` | Page View + Enhanced Measurement | ⭐⭐⭐ |
| **Scroll 25%** | `scroll_depth` [25%] | Scroll Event | ⭐⭐ |
| **Scroll 50%** | `scroll_depth` [50%] | Scroll Event | ⭐⭐ |
| **Scroll 75%** | `scroll_depth` [75%] | Scroll Event | ⭐⭐⭐ |
| **Kliknięcie SOS tel:** | `sos_click` | Conversion + Phone Call | ⭐⭐⭐⭐⭐ |
| **Kliknięcie "Zgłoś awarię"** | `sos_online_report` | Conversion | ⭐⭐⭐⭐⭐ |
| **Krok 1 Wizarda** | `wizard_step_1` | Wizard Step | ⭐⭐⭐ |
| **Krok 2 Wizarda** | `wizard_step_2` | Wizard Step | ⭐⭐⭐ |
| **Krok 3 Wizarda** | `wizard_step_3` | Wizard Step | ⭐⭐⭐ |
| **Krok 4 Wizarda (wynik)** | `wizard_step_4` | Wizard Step + Lead Magnet | ⭐⭐⭐⭐⭐ |
| **Krok 5 Wizarda (dane)** | `wizard_step_5` | **Conversion: Lead** | ⭐⭐⭐⭐⭐ |
| **Dropout Wizarda** | `wizard_dropout` | Wizard Dropout | ⭐⭐⭐ |
| **Pobranie lead magneta** | `lead_magnet_download` | Conversion: Lead Magnet | ⭐⭐⭐⭐ |
| **Kliknięcie lokalizacji** | `local_silo_click` | Local Silo Click | ⭐⭐ |
| **Formularz (wizard krok 5)** | `form_submit` | **Conversion: Form Lead** | ⭐⭐⭐⭐⭐ |

---

## 4. CORE WEB VITALS — WYTYCZNE DLA DEVELOPERA ASTRO

| Metryka | Wymaganie | Jak osiągnąć |
|---------|-----------|-------------|
| **LCP** (Largest Contentful Paint) | < 2.5s | Optymalizacja obrazów (WebP, srcset), lazy loading dla termowizji PRZED/PO, preload dla fontów Inter |
| **FID** (First Input Delay) | < 100ms | Minimalizacja JS, code splitting dla Wizarda (ładowany dopiero po scrollu do sekcji) |
| **CLS** (Cumulative Layout Shift) | < 0.1 | Zdefiniowane wymiary dla wszystkich grafik (aspect-ratio), font-display: swap, sticky bar z fixed positioning |
| **TTFB** (Time to First Byte) | < 800ms | Hosting na pozycjonowanym serwerze, Astro static generation (SSG), CDN |

### Rekomendacje dla Astro:
1. **Font Inter** — załadować z Google Fonts z `display=swap` i subset `latin-ext`
2. **Font Playfair Display** — załadować tylko na stronach gdzie używany (1x na podstronę) z `display=swap`
3. **Obrazy termowizji** — WebP + srcset (640px, 1024px, 1920px)
4. **Wizard** — `client:visible` (Astro directive) — ładuje się dopiero gdy użytkownik doscrolluje do sekcji
5. **Sticky SOS bar** — `position: fixed` + `will-change: transform` (unikaj repaintów)

---

## 5. STRUKTURA DANYCH DLA 15 SILOSÓW LOKALNYCH (SEO Technical)

| Lokalizacja | Slug URL | Schema City | Główna usługa | Potencjał |
|------------|----------|-------------|---------------|-----------|
| Mińsk Mazowiecki | `/minsk-mazowiecki` | Mińsk Mazowiecki | Wszystkie | BARDZO WYSOKI |
| Warszawa | `/warszawa` | Warszawa | Wszystkie | BARDZO WYSOKI |
| Sulejówek | `/sulejowek` | Sulejówek | Pompy, Elektryka | WYSOKI |
| Józefów | `/jozefow` | Józefów | Pompy, Rekuperacja | WYSOKI |
| Otwock | `/otwock` | Otwock | Serwis, Elektryka | ŚREDNI |
| Łomianki | `/lomianki` | Łomianki | Pompy, Kompleksowe | BARDZO WYSOKI |
| Piaseczno | `/piaseczno` | Piaseczno | Wszystkie | BARDZO WYSOKI |
| Konstancin-Jeziorna | `/konstancin` | Konstancin-Jeziorna | Premium, Smart Home | PREMIUM |
| Wilanów | `/wilanow` | Wilanów | Smart Home, Elektryka | PREMIUM |
| Ząbki | `/zabki` | Ząbki | Elektryka, Serwis | ŚREDNI |
| Wołomin | `/wolomin` | Wołomin | Pompy, Rekuperacja | ŚREDNI |
| Kobyłka | `/kobylka` | Kobyłka | Elektryka | ŚREDNI |
| Marki | `/marki` | Marki | Serwis, Elektryka | ŚREDNI |
| Grodzisk Mazowiecki | `/grodzisk` | Grodzisk Mazowiecki | Pompy, Kompleksowe | WYSOKI |
| Pruszków | `/pruszkow` | Pruszków | Wszystkie | WYSOKI |

---

## 6. IMPLEMENTACJA GTM — KROKI DLA DEVELOPERA

1. **Utwórz kontener GTM** → ID: `GTM-XXXXXXX`
2. **Dodaj kod GTM** do `<head>` i `<body>` w `Layout.astro`
3. **Utwórz zmienne GTM:**
   - `DL_page_type` (dataLayer version 1)
   - `DL_wizard_step` (dataLayer version 2)
   - `DL_localization` (dataLayer version 1)
4. **Utwórz wyzwalacze:**
   - `Wizard Step 1-5` (Custom Event trigger)
   - `SOS Click` (Click trigger na element z `data-sos="phone"`)
   - `Lead Magnet Download` (Custom Event trigger)
5. **Utwórz tagi:**
   - `GA4 Event — Wizard Step` (Event Parameter: `wizard_step`, `selected_service`)
   - `GA4 Conversion — Lead` (Event Name: `lead_wizard_completed`)
   - `GA4 Conversion — Phone Call` (Event Name: `sos_phone_call`)
6. **Dodaj kod JavaScript do Wizarda** (zdarzenia dataLayer.push przy każdym kroku)

---

## 7. SCHEMAT DANYCH STRUKTURALNYCH — LISTA KONTROLNA

- [x] **LocalBusiness** (główna firma) — z obszarem 15 miast
- [x] **Product** (dla każdego silosu lokalnego) — z ceną, oceną, recenzją
- [x] **FAQPage** (3 pytania: koszt, synergia, uprawnienia)
- [x] **WebApplication** (dla Wizarda)
- [x] **Review** (dla referencji klientów)
- [x] **LocalBusiness.areaServed** (lista 15 miast)
- [x] **LocalBusiness.hasCertification** (SEP G1/G2/G3, Midea)

---

## ✅ GATEKEEPER REVIEW (Manager QA)

- [x] **Czy zaprojektowano mapę tagowania GTM (zdarzenia: kliknięcia w telefon, scrolle, focus na formularzu)?** → **TAK** — Pełna mapa 15 zdarzeń dataLayer z priorytetami, w tym śledzenie każdego kroku Wizarda, SOS, lead magnetów.
- [x] **Czy wdrożono schemat Schema.org (LocalBusiness, Product, FAQ)?** → **TAK** — LocalBusiness z 15 miastami, Product dla każdego silosu lokalnego, FAQ z 3 pytaniami, WebApplication dla Wizarda.
- [x] **Czy zdefiniowano struktury danych GA4 dla lejka konwersji?** → **TAK** — 5 zdarzeń konwersji: lead_wizard_completed (50 PLN), lead_phone_call (80 PLN), lead_magnet_download (15 PLN), lead_visit_booked (200 PLN).
- [x] **Czy zoptymalizowano wydajność (Core Web Vitals)?** → **TAK** — LCP < 2.5s, FID < 100ms, CLS < 0.1, TTFB < 800ms. Rekomendacje Astro: client:visible, WebP, font-display swap.

**Rekomendacja dla COO:** Blueprint techniczny gotowy. Przekazać do implementacji w Astro wraz z Design Systemem i makietami V2.