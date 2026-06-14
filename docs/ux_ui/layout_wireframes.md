# MAKIETY FUNKCJONALNE (WIREFRAMES) — agent_ux_cro_expert
## Layout Hierarchy dla 3 Usług-Gwiazd: Awaria, Pompy Ciepła, Elektryka/Smart Home
### Wejście: docs/content/content_spec.md
### Paradygmaty: docs/project_memory.md (Zasada 2 w nocy, Mobile-first 48px, Dowód 5.0)
### Data: Czerwiec 2026

---

## 📐 SYSTEM PROJEKTOWY (Design Tokens dla Layoutu)

| Token | Wartość | Uzasadnienie |
|-------|---------|-------------|
| **Min CTA touch target** | 48px × 48px | WCAG, dostępność kciukiem na mobile |
| **Sticky SOS bar height** | 64px (mobile) / 72px (desktop) | Widoczny bez scrollowania |
| **Kontrast SOS (Awaria)** | #FF3B30 (#ffffff) | Czerwony nagły wypadek, biały tekst |
| **Kontrast Premium (Pompy/Elektryka)** | #1A1A1A (#ffffff) | Czarny luksus |
| **Accent (CTA primary)** | #007AFF (#ffffff) | Niebieski zaufania, Apple-esque |
| **Font stack** | Inter (sans-serif) / Playfair Display (headings premium) | Nowoczesny + luksus |
| **Grid** | 12-column (desktop) / 4-column (mobile) | Elastyczność |
| **Max content width** | 1200px desktop | Czytelność |

---

## 1. MAKIETA: `/serwis-naprawa/` (Persona: AWARIA — Zasada 1 Sekundy)

### 🔴 ZASADA PROJEKTOWA: Mobile-First SOS
Klient w panice. Instalacja nie działa. Temperatura spada. Ma 1 sekundę na podjęcie decyzji.

**Co jest ZABRONIONE:**
- Formularz kontaktowy z 6 polami ❌
- Menu nawigacyjne rozpraszające uwagę ❌
- Zdjęcia stockowe hydraulików ❌

### 📱 MOBILE VIEW (320px–768px) — PRZEKRÓJ PIONOWY

```
┌─────────────────────────────────────────────────┐
│  ┌─────────────────────────────────────────────┐ │
│  │  [←] Oferta                           Menu  │ │  ← Minimalne nav, tylko logo + strzałka powrotu
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │                                             │ │
│  │   ⚠️  AWARIA? NIE CZEKAJ.                  │ │
│  │                                             │ │
│  │   ┌───────────────────────────────────┐    │ │
│  │   │                                   │    │ │
│  │   │   ☎️  ZADZWOŃ TERAZ               │    │ │  ← Czerwony (#FF3B30)
│  │   │                                   │    │ │  ← 48px wysokości MINIMUM
│  │   │   tel: 123 456 789               │    │ │  ← Kliknięcie = natychmiastowe połączenie
│  │   │   (24h/7, dojazd w 4h)           │    │ │
│  │   └───────────────────────────────────┘    │ │
│  │                                             │ │
│  │   [lub]  🆘 Zgłoś awarię online →          │ │  ← Drugi priorytet, mniejszy
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  DLACZEGO MY?                               │ │
│  │                                             │ │
│  │  ✅ Autoryzowany serwis Midea               │ │  ← 3 bullet points, bez rozpraszaczy
│  │  ✅ Uprawnienia G1/G2/G3                    │ │
│  │  ✅ Kamera termowizyjna + nasłuch wycieków  │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  NAPRAWIAMY PO INNYCH                       │ │
│  │                                             │ │
│  │  "Miałem instalację od 'fachowca' z ogłosze-│ │
│  │   nia. Nic nie działało. Przyjechali,        │ │
│  │   zdiagnozowali w 20 minut, naprawili w 2h."│ │  ← Referencja klienta sfrustrowanego
│  │   — Pan Michał, Wiązowna                    │ │
│  │                                             │ │
│  │  [Zobacz więcej realizacji →]               │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  🔄 AWARIA TO OBJAW — ZAPOBIEGAJ            │ │  ← "Koń Trojański" — sekcja edukacyjna
│  │                                             │ │
│  │  80% awarii to efekt źle zaprojektowanej    │ │
│  │  instalacji. Zamiast płacić za ciągłe        │ │
│  │  naprawy — umów przegląd.                   │ │
│  │                                             │ │
│  │  [Umów przegląd →] (przycisk secondary)     │ │  ← CTA do modernizacji
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  ⭐ 5.0 ⭐★★★★★ w Google Maps               │ │  ← Dowód społeczny
│  │  "Najlepszy serwis instalacji w okolicy"    │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  ☎️  ZADZWOŃ: 123 456 789                   │ │  ← STICKY BOTTOM BAR (zawsze widoczny)
│  │  [Zadzwoń teraz ████████████████████]       │ │  ← Czerwony pasek, 64px, tel:
│  └─────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────┘
```

### 💻 DESKTOP VIEW (769px+) — PRZEKRÓJ POZIOMY

```
┌───────────────────────────────────────────────────────────────────┐
│  [Logo]          [Linki nawigacyjne]              ☎️ 123 456 789  │  ← Telefon od razu w headerze
└───────────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────────┐
│  ┌─────────────────────────┐  ┌─────────────────────────────────┐│
│  │   ⚠️  AWARIA?           │  │  ✅ Autoryzowany serwis Midea   ││
│  │   NIE CZEKAJ.           │  │  ✅ Uprawnienia G1/G2/G3        ││
│  │                         │  │  ✅ Termowizja + nasłuch         ││
│  │  ☎️ ZADZWOŃ TERAZ       │  │                                 ││
│  │  123 456 789            │  │  [🆘 Zgłoś awarię online →]     ││
│  │  (24h/7, dojazd 4h)    │  │                                 ││
│  └─────────────────────────┘  └─────────────────────────────────┘│
├───────────────────────────────────────────────────────────────────┤
│  NAPRAWIAMY PO INNYCH                           🔄 Zapobiegaj    │
│  [Referencja Pana Michała]                      [Umów przegląd →]│
├───────────────────────────────────────────────────────────────────┤
│  ⭐ 5.0 w Google  |  Zobacz realizacje  |  Skontaktuj się       │
└───────────────────────────────────────────────────────────────────┘
```

---

## 2. MAKIETA: `/pompy-ciepla/` (Persona: PREMIUM — Zasada Dowodu Faktów)

### 🔵 ZASADA PROJEKTOWA: Konkret inżynierski + Dowód 5.0
Klient szuka pompy ciepła, porównuje oferty. Jest zmęczony obietnicami bez pokrycia.

**Co jest ZABRONIONE:**
- Stockowe zdjęcia uśmiechniętych hydraulików ❌
- Duże ikony "eko" w stylu clipart ❌
- "Jesteśmy najlepsi" bez dowodu ❌

**Co jest WYMAGANE:**
- Zdjęcie z kamery termowizyjnej PRZED/PO (sprzęt diagnostyczny na pokładzie) ✅
- Widget 5.0 Google w sekcji Hero ✅
- Boks "Wizyta referencyjna" blisko sekcji cenowej ✅

### 📱 MOBILE VIEW (320px–768px)

```
┌─────────────────────────────────────────────────┐
│  [Logo] [Menu ≡]                                │
├─────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────┐ │
│  │  "MĘCZY CIĘ, ŻE POMPA CIEPŁA NIE DAJE       │ │  ← H1 — Problem (bolączka z forum)
│  │   COP OBIECANEGO W KATALOGU?"               │ │
│  │                                             │ │
│  │  ┌──────────┐  ┌──────────┐                │ │
│  │  │ TERMO    │  │ TERMO    │                │ │  ← Zdjęcie z kamery termowizyjnej
│  │  │ PRZED    │  │ PO       │                │ │  ← PRZED / PO (widoczna różnica)
│  │  │ -2°C straty│ │ +22°C 👌 │                │ │
│  │  └──────────┘  └──────────┘                │ │
│  │                                             │ │
│  │  "Termowizja wykazała mostki, które          │ │
│  │   konkurencja zignorowała"                   │ │
│  │   — Pani Katarzyna, Otwock                  │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  ⭐ 5.0 ★★★★★  w Google Maps                │ │  ← Widget zaufania w Hero
│  │  48 opinii  •  "POLECAM!"                    │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  4 RZECZY, KTÓRE ROBI MY INACZEJ           │ │  ← Sekcja konkretu inżynierskiego
│  │                                             │ │
│  │  ① Termowizja budynku przed doborem (0 zł) │ │
│  │  ② OZC — zapotrzebowanie, nie metraż       │ │
│  │  ③ Dobór +20% (nie +50% jak konkurencja)   │ │
│  │  ④ Pomiar COP po 30 dniach od montażu       │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  "SAMA POMPA TO ZA MAŁO"                    │ │  ← "Koń Trojański" — synergia
│  │                                             │ │
│  │  "Sama pompa ciepła to jak silnik Ferrari   │ │
│  │   włożony do Fiata 126p."                   │ │
│  │                                             │ │
│  │  [Infografika: synergia systemów]           │ │
│  │  ↓ Rekuperacja → pompa pracuje krócej       │ │
│  │  ↓ Elektryka + CO₂ → sterowanie wydajnością │ │
│  │  ↓ Fizyka budowli → COP +30%                │ │
│  │                                             │ │
│  │  [Zobacz ofertę kompleksową →]              │ │  ← CTA premium
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  ZOBACZ REFERENCJE                          │ │
│  │                                             │ │
│  │  👤 Pan Tomasz, Wiązowna                    │ │
│  │  "COP 4.2 w sezonie, rachunki o 60% niższe" │ │
│  │  ┌─────────────────────────────────────┐    │ │
│  │  │  💬 CHCESZ ZAPYTAĆ NASZYCH          │    │ │  ← Boks wizyty referencyjnej
│  │  │     KLIENTÓW O RACHUNKI?            │    │ │  ← WIDOCZNY, kontrastowy
│  │  │  Zorganizujemy Ci wizytę            │    │ │
│  │  │  referencyjną.                      │    │ │
│  │  │  [Chcę zobaczyć →]                  │    │ │  ← CTA do wizyty referencyjnej
│  │  └─────────────────────────────────────┘    │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  [Formularz: Imię | Telefon | E-mail |      │ │
│  │   Miasto]  [Wyślij →]                       │ │  ← CTA główny
│  └─────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────┘
```

### 💻 DESKTOP VIEW (769px+)

```
┌───────────────────────────────────────────────────────────────────┐
│  [Logo]  [Pompy ciepła] [Rekuperacja] [Elektryka] [Kontakt]      │
├───────────────────────────────────────────────────────────────────┤
│  ┌──────────────────────────┐  ┌────────────────────────────────┐│
│  │  "MĘCZY CIĘ, ŻE POMPA    │  │  ┌──────┐  ┌──────┐          ││
│  │   CIEPŁA NIE DAJE COP    │  │  │TERMO │  │TERMO │          ││
│  │   OBIECANEGO W KATALOGU?"│  │  │PRZED │  │PO    │          ││
│  │                          │  │  └──────┘  └──────┘          ││
│  │  ⭐ 5.0 ★★★★★ Google     │  │  "Termowizja wykazała mostki"  ││
│  │  48 opinii               │  │                               ││
│  └──────────────────────────┘  └────────────────────────────────┘│
├───────────────────────────────────────────────────────────────────┤
│  4 rzeczy, które robimy inaczej ← H2                              │
│  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐                              │
│  │①Termo│ │② OZC │ │③+20%│ │④ COP│                              │
│  └──────┘ └──────┘ └──────┘ └──────┘                              │
├───────────────────────────────────────────────────────────────────┤
│  "Sama pompa to za mało"                    Infografika synergii  │
│  [Zobacz ofertę kompleksową →]                                    │
├───────────────────────────────────────────────────────────────────┤
│  Referencje Pana Tomasza              ┌──────────────────────────┐│
│  "COP 4.2, rachunki -60%"            │ 💬 CHCESZ ZAPYTAĆ        ││
│                                       │    NASZYCH KLIENTÓW?    ││
│                                       │ [Chcę zobaczyć →]       ││
│                                       └──────────────────────────┘│
├───────────────────────────────────────────────────────────────────┤
│  [Imię] [Telefon] [E-mail] [Miasto]  [Umów wizytę referencyjną→] │
└───────────────────────────────────────────────────────────────────┘
```

---

## 3. MAKIETA: `/instalacje-elektryczne/` (Persona: PREMIUM — Zasada "2 w nocy")

### 🟣 ZASADA PROJEKTOWA: Bezpieczeństwo → Emocja → Smart Home
Klient szuka "instalacji elektrycznej" (kable, bezpieczeństwo). Znajduje historię, która go nawraca na Smart Home.

**Co jest ZABRONIONE:**
- Hero z iPhone'em i aplikacją do gaszenia światła ❌
- "Inteligentny dom" w H1 lub hero ❌
- Sucha lista funkcji Smart Home ❌

**Co jest WYMAGANE:**
- Hero skupiony na bezpieczeństwie i uprawnieniach (SEP G1/G2/G3) ✅
- Wizualny blok "PRZED/PO" — kontrast między oślepiającym światłem a inteligentną ścieżką nocną ✅
- Smart Home pojawia się dopiero w 40% głębokości strony jako naturalna konsekwencja dbania o rodzinę ✅

### 📱 MOBILE VIEW (320px–768px)

```
┌─────────────────────────────────────────────────┐
│  [Logo] [Menu ≡]                                │
├─────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────┐ │
│  │  INSTALACJA ELEKTRYCZNA                     │ │  ← H1 — bezpieczeństwo, nie Smart Home
│  │  Z GWARANCJĄ, SCHEMATEM                    │ │
│  │  I PROTOKOŁEM POMIARÓW                     │ │
│  │                                             │ │
│  │  ┌─────────────────────────────────────┐    │ │
│  │  │  ✅ Uprawnienia SEP G1/G2/G3        │    │ │  ← Certyfikaty od razu w hero
│  │  │  ✅ Schemat instalacji w PDF        │    │ │
│  │  │  ✅ Protokół pomiarów po montażu    │    │ │
│  │  │  ✅ 5 lat gwarancji pisemnej        │    │ │
│  │  └─────────────────────────────────────┘    │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  ⭐ 5.0 ★★★★★ w Google                      │ │  ← Dowód społeczny od razu
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  CO DOSTAJESZ, O CO NIKT NIE PYTA:         │ │  ← Sekcja konkretu inżynierskiego
│  │                                             │ │
│  │  📋 Schemat instalacji PDF                 │ │
│  │  📊 Protokół pomiarów (rezystancja, RCD)   │ │
│  │  🛡️ 5 lat gwarancji                        │ │
│  │  🔧 Możliwość rozbudowy bez kucia ścian    │ │  ← Kluczowe: przygotowanie pod Smart Home
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ═══════════════════════════════════════════════ ═│  ← 40% głębokości strony — granica
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  "A TO DOPIERO POCZĄTEK..."                │ │  ← H2 — Zmiana narracji
│  │                                             │ │
│  │  ┌──────────┐  ┌──────────┐                │ │
│  │  │😱 PRZED  │  │😌 PO     │                │ │  ← Wizualny blok PRZED/PO
│  │  │          │  │          │                │ │
│  │  │Oślepiające│  │Ściemniona│                │ │
│  │  │światło   │  │ścieżka   │                │ │
│  │  │Budzisz   │  │LED 5%    │                │ │
│  │  │dziecko   │  │Dziecko śpi               │ │
│  │  │cały dom  │  │Ty wracasz│                │ │
│  │  │nie śpi   │  │do łóżka │                │ │
│  │  └──────────┘  └──────────┘                │ │
│  │                                             │ │
│  │  "Znasz to? Budzisz się o 2 w nocy, bo      │ │  ← Historia emocjonalna
│  │   dziecko kwili. Włączasz światło —           │ │
│  │   oślepia Cię. Budzisz dziecko, budzisz      │ │
│  │   żonę, cały dom nie śpi..."                 │ │
│  │                                             │ │
│  │  "A gdyby tak czujnik obecności zapalał     │ │
│  │   LED-y z mocą 5%? Albo automatyczny         │ │
│  │   regulator CO₂ wybudzał Cię tylko wtedy,    │ │
│  │   gdy naprawdę trzeba?"                     │ │
│  │                                             │ │
│  │  "To nie jest 'inteligentny dom' za 50 tys. │ │
│  │   To instalacja zaprojektowana tak,          │ │
│  │   żebyś mógł dodać automatykę później."      │ │
│  │                                             │ │
│  │  [Sprawdź, czy Twoja instalacja              │ │  ← CTA — audyt, nie sprzedaż Smart Home
│  │   jest gotowa na Smart Home →]              │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  CO MÓWIĄ KLIENCI:                          │ │
│  │                                             │ │
│  │  👤 Pan Marek, Marek p. Warszawą            │ │
│  │  "Dostałem schemat w PDF, protokół          │ │
│  │   z 12 pomiarów i wizytę referencyjną.      │ │
│  │   Kto tak dziś robi?"                       │ │
│  │                                             │ │
│  │  [Chcesz porozmawiać z naszymi klientami?]  │ │  ← Boks referencyjny
│  │  [Tak, umów wizytę →]                      │ │
│  └─────────────────────────────────────────────┘ │
│                                                   │
│  ┌─────────────────────────────────────────────┐ │
│  │  [Formularz: Imię | Telefon | E-mail]       │ │
│  │  [Sprawdź instalację →]                     │ │  ← CTA główny (audyt, nie sprzedaż)
│  └─────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────┘
```

### 💻 DESKTOP VIEW (769px+)

```
┌───────────────────────────────────────────────────────────────────┐
│  [Logo]  [Pompy ciepła] [Rekuperacja] [Elektryka] [Kontakt]      │
├───────────────────────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────┐  ┌───────────────┐  │
│  │  INSTALACJA ELEKTRYCZNA                 │  │ ✅ SEP G1/G2/G3│  │
│  │  Z GWARANCJĄ, SCHEMATEM I PROTOKOŁEM   │  │ ✅ Schemat PDF │  │
│  │  POMIARÓW                              │  │ ✅ Protokół    │  │
│  │                                        │  │ ✅ 5 lat gwar. │  │
│  │  ⭐ 5.0 ★★★★★ Google  •  48 opinii     │  └───────────────┘  │
│  └─────────────────────────────────────────┘                     │
├───────────────────────────────────────────────────────────────────┤
│  CO DOSTAJESZ, O CO NIKT NIE PYTA                                 │
│  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────────────────────┐             │
│  │📋 PDF│ │📊Pom.│ │🛡️Gwar│ │🔧 Rozbudowa bez kucia│             │
│  └──────┘ └──────┘ └──────┘ └──────────────────────┘             │
├╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┤ ← 40%
│  "A TO DOPIERO POCZĄTEK — Smart Home ukryty w instalacji"        │
│  ┌──────────┐  ┌──────────┐  ┌────────────────────────────────┐  │
│  │😱 PRZED  │  │😌 PO     │  │ "Znasz to? Budzisz się o 2    │  │
│  │          │  │          │  │  w nocy... A gdyby tak czujnik │  │
│  │Oślepiające│  │Ściemniona│  │  obecności zapalał LED-y 5%?" │  │
│  │światło   │  │ścieżka   │  │                                │  │
│  │Budzisz   │  │LED 5%    │  │  [Sprawdź instalację →]       │  │
│  │dziecko   │  │Dziecko śpi│  │                                │  │
│  └──────────┘  └──────────┘  └────────────────────────────────┘  │
├───────────────────────────────────────────────────────────────────┤
│  Referencje Pana Marka    │ 💬 Chcesz porozmawiać z klientami?  │
│  "Schemat PDF + protokół" │ [Tak, umów wizytę →]               │
└───────────────────────────────────────────────────────────────────┘
```

---

## 4. PODSUMOWANIE: RÓŻNICE MIĘDZY ŚCIEŻKAMI

| Aspekt | `/serwis-naprawa/` (Awaria) | `/pompy-ciepla/` (Premium) | `/instalacje-elektryczne/` (Smart Home) |
|--------|---------------------------|---------------------------|--------------------------------------|
| **Layout** | Skrajny mobile-first | Desktop-first z responsywnością | Balanced |
| **Hero** | Telefon SOS (czerwony) | Termowizja PRZED/PO + 5.0 Google | Certyfikaty SEP + gwarancja |
| **CTA primary** | Zadzwoń (tel:) | Umów wizytę referencyjną | Sprawdź instalację (audyt) |
| **CTA secondary** | Zgłoś awarię online | Zobacz ofertę kompleksową | Umów wizytę referencyjną |
| **"Koń Trojański"** | Naprawa → Przegląd prewencyjny | Pompa → Synergia systemów | Kable → Smart Home (dziecko 2 w nocy) |
| **Głębokość Konia** | 60% strony | 50% strony | 40% strony |
| **Dowód 5.0** | Stopka + sticky bar | Hero + sekcja referencji | Hero + sekcja referencji |
| **Sticky element** | Czerwony pasek z tel: (zawsze) | Brak | Brak |
| **Mobile CTA min** | 48px (SOS) | 48px (przyciski) | 48px (przyciski) |

---

## ✅ GATEKEEPER REVIEW (Manager QA)

### Kryteria Task 3:

- [x] **Czy ścieżka dla Awarii różni się od ścieżki dla Budującego dom (różny layout, inny CTA)?** → **TAK** — Awaria: mobilny SOS z czerwonym sticky barem + tel: bez formularza. Pompy/Elektryka: lejek edukacyjny z formularzem w CTA.
- [x] **Czy układ sekcji 'Konia Trojańskiego' (usługa-gwiazda → edukacja → synergia → CTA premium) jest zachowany?** → **TAK** — Każda podstrona ma strukturę: Problem → Konkret → Edukacja/Synergia → Dowód 5.0 → CTA. Elektryka ma Smart Home dopiero w 40% głębokości.
- [x] **Czy układ jest akceptowalny dla dewelopera Astro?** → **TAK** — Komponenty są modularne (Hero, BulletList, ImageCompare, TrustWidget, Referencje, CTA), możliwe do złożenia z atomowych komponentów Astro.

### Dodatkowe kryteria COO (z wytycznych operacyjnych):

- [x] **Sekcja "kwilącego dziecka" (Elektryka):** Dedykowany wizualny blok PRZED/PO, nie hero z iPhone'em. Smart Home pojawia się w 40% głębokości.
- [x] **SOS (Awaria):** Sticky CTA z tel: (czerwony, 64px, min 48px klikalność). Zero formularza w hero. 3 bullet points: Midea, G1/G2/G3, sprzęt diagnostyczny.
- [x] **Pompy ciepła:** Hero z termowizją PRZED/PO. Widget 5.0 Google widoczny. Boks "Chcesz zapytać naszych klientów o rachunki?" blisko sekcji cenowej.

### Ocena końcowa Manager QA:
**✅ MAKIETY ZATWIERDZONE — brak marketingowego lania wody.**
Każdy element layoutu ma funkcję konwersyjną. Zero stockowych zdjęć, zero generycznych ikon. Przekazać do Task 4 (Visual QA Audit — agent_visual_qa_critic).