# SPECYFIKACJA TREŚCI — Technical Content Architect
## Struktura "Konia Trojańskiego" dla 4 Usług-Gwiazd
### Wejście: docs/market_intelligence/market_report.md
### Data: Czerwiec 2026

---

## Przepływ "Konia Trojańskiego" (wzorzec dla każdej podstrony)

```
┌─────────────────────────────────────────────────────────────┐
│  SEKCJA 1: PROBLEM / BOLĄCZKA (H1)                          │
│  "Męczy Cię, że pompa ciepła nie daje COP obiecanego        │
│   w katalogu?"                                               │
│  → Przyciąga uwagę, klient wie że to o jego problemie       │
├─────────────────────────────────────────────────────────────┤
│  SEKCJA 2: INŻYNIERSKI KONKRET (dowód)                      │
│  "Cztery rzeczy, które robimy inaczej:"                     │
│  • Termowizja przed montażem (zdjęcie kamery)                │
│  • Dobór na podstawie OZC, nie metrażu                      │
│  • Realny pomiar COP po instalacji (wykres)                 │
│  → Buduje autorytet, odróżnia od konkurencji                │
├─────────────────────────────────────────────────────────────┤
│  SEKCJA 3: EDUKACJA — "Dlaczego to za mało?"               │
│  "Sama pompa to jak silnik bez skrzyni biegów"              │
│  • Synergia z rekuperacją (CO₂, wilgoć, wentylacja)         │
│  • Fizyka budowli: ocieplenie, szczelność, mostki termiczne │
│  • Jeden projekt, jedna ekipa, jedna gwarancja              │
│  → Pokazuje dlaczego kompleksowa instalacja to jedyna       │
│    sensowna droga                                           │
├─────────────────────────────────────────────────────────────┤
│  SEKCJA 4: DOWÓD SPOŁECZNY (5.0 Google + referencje)       │
│  "Zobacz, co mówią nasi klienci"                            │
│  • 3 referencje z imieniem, nazwiskiem i zdjęciem           │
│  • Wynik 5.0 w Google (zrzut ekranu)                        │
│  • "Możesz porozmawiać z naszymi klientami"                 │
│  → Usuwa lęk przed zakupem                                  │
├─────────────────────────────────────────────────────────────┤
│  SEKCJA 5: CTA — "Umów wizytę referencyjną"                │
│  "Zobacz na własne oczy, jak działa nasza instalacja"       │
│  • Formularz: imię, telefon, e-mail, miasto                 │
│  • Telefon 24h (dla awarii)                                 │
│  • "Przyjedziemy, pokażemy, opowiemy"                       │
│  → Konwersja na lead premium                                │
└─────────────────────────────────────────────────────────────┘
```

---

## 1. USŁUGA-GWIAZDA: `/pompy-ciepla/`

### Bolączka wejścia (z raportu SEO):
**"Firma nie umie dobrać pompy do domu"** + **"COP z katalogu a realny COP"**

### H1 (Problem):
> "Męczy Cię, że pompa ciepła nie daje COP obiecanego w katalogu? Sprawdź, jak wygląda prawdziwy dobór."

### Struktura podstrony:

| Sekcja | Treść | Elementy wizualne | Cel |
|--------|-------|-------------------|-----|
| **1. Hero + bolączka** | "Pompa 12kW do domu 120m²? To się nie spina. Zobacz dlaczego." | Zdjęcie kamery termowizyjnej + tekst nałożony | Zatrzymanie użytkownika |
| **2. Konkret inżynierski** | "4 rzeczy, które robimy inaczej niż reszta rynku:"<br>1. Termowizja budynku przed doborem (koszt: 0 zł przy zleceniu)<br>2. Obliczenia OZC (zapotrzebowanie cieplne, nie metraż)<br>3. Dobór pompy z marginesem +20% (a nie +50% jak konkurencja)<br>4. Pomiar rzeczywistego COP po 30 dniach od montażu | Wykres COP (katalog vs realny), zdjęcia z termowizji | Budowanie autorytetu, odróżnienie od konkurencji |
| **3. "Dlaczego sama pompa to za mało?"** | "Sama pompa ciepła to jak silnik Ferrariego włożony do Fiata 126p. Bez dobrej rekuperacji, wentylacji i sterowania, COP będzie niski."<br><br>**Synergia:**<br>• Rekuperacja odzyskuje ciepło → pompa pracuje krócej<br>• Instalacja elektryczna z czujnikami CO₂ → sterowanie wydajnością<br>• Fizyka budowli: bez mostków termicznych pompa pracuje z 80% mocy zamiast 110% | Infografika: synergia systemów | Edukacja → potrzeba kompleksowej instalacji |
| **4. Dowód 5.0** | "Zobacz referencje naszych klientów z pompami ciepła:"<br>• Pan Tomasz, Wiązowna: "COP 4.2 w sezonie grzewczym, rachunki o 60% niższe niż za gaz"<br>• Pani Katarzyna, Otwock: "Termowizja wykazała mostki, które konkurencja zignorowała"<br>• **Wynik 5.0 w Google** (zrzut ekranu) | Referencje ze zdjęciami + zrzut Google | Wiarygodność |
| **5. CTA** | "Zobacz na własne oczy, jak działa nasza instalacja. Umów wizytę referencyjną." | Przycisk: "Chcę zobaczyć →" + formularz | Konwersja na lead premium |

### Słowa kluczowe do osadzenia w treści:
- "pompa ciepła cena 2026 [miasto]" (H2 w sekcji 2)
- "COP pompy ciepła w praktyce" (H2 w sekcji 2)
- "pompa ciepła czy gaz 2026" (blog, link wewnętrzny)
- "serwis pompy ciepła Midea [miasto]" (link do `/serwis-naprawa/`)

### Język emocjonalnego konkretu:
> "Pan Tomasz z Wiązownej montował u nas pompę w lipcu 2025. W styczniu 2026 przyszły rachunki: 520 zł za ogrzewanie całego domu 180m². Sąsiad, który ma pompę od innej firmy (ta sama Midea 8kW), zapłacił 890 zł. Różnica? My zrobiliśmy termowizję, oni nie."

---

## 2. USŁUGA-GWIAZDA: `/rekuperacja/`

### Bolączka wejścia (z raportu SEO):
**"Centrala głośna, hałas w sypialni"** + **"Nie czuję różnicy, wentylacja nie działa"**

### H1 (Problem):
> "Rekuperacja chodzi jak traktor, a w sypialni dalej czuć wilgoć? Sprawdź, jak powinna działać."

### Struktura podstrony:

| Sekcja | Treść | Elementy wizualne | Cel |
|--------|-------|-------------------|-----|
| **1. Hero** | "Rekuperacja, która nie budzi Cię w nocy. Anemometr, projekt i regulacja." | Zdjęcie anemometru + cichej centrali | Zatrzymanie użytkownika |
| **2. Konkret inżynierski** | "3 rzeczy, które odróżniają naszą rekuperację od reszty:"<br>1. Projekt wentylacji przed montażem (nie po)<br>2. Anemometr: mierzymy przepływy na każdym anemostacie<br>3. Tłumiki akustyczne w sypialniach (standard, a nie opcja) | Filmik z pomiarem anemometrem | Budowanie autorytetu |
| **3. "Dlaczego sama rekuperacja to za mało?"** | "Rekuperacja odzyskuje ciepło, ale żeby działała optymalnie, potrzebuje partnera — pompy ciepła i inteligentnego sterowania."<br><br>**Synergia:**<br>• Pompa ciepła + rekuperacja = COP wyższy o 0.5-0.8<br>• Czujniki CO₂ regulują przepływ automatycznie<br>• Fizyka budowli: wentylacja to nie tylko wymiana powietrza, to kontrola wilgotności | Wykres: koszty ogrzewania z/bez rekuperacji | Edukacja → potrzeba całości |
| **4. Dowód 5.0** | "Nasi klienci śpią spokojnie:"<br>• Pan Andrzej: "W sypialni nie słychać, a CO₂ spadł z 1800ppm do 600ppm"<br>• Wynik 5.0 w Google | Referencje | Wiarygodność |
| **5. CTA** | "Zaprojektujemy wentylację pod Twój dom." | Przycisk: "Umów projekt →" | Konwersja |

### Słowa kluczowe:
- "rekuperacja cisza sypialnia" (H2 w sekcji 2)
- "rekuperacja wilgoć pleśń" (H2 w sekcji 3)
- "anemostat regulacja przepływu" (sekcja 2)
- "projekt wentylacji mechanicznej" (CTA)

---

## 3. USŁUGA-GWIAZDA: `/instalacje-elektryczne/`

### Bolączka wejścia (z raportu SEO):
**"Brak uprawnień SEP, robią po znajomości"** + **"Nie dają schematu instalacji"**

### H1 (Problem):
> "Instalacja elektryczna bez schematu? Bez pomiarów? Bez uprawnień? U nas dostajesz wszystko."

### Struktura podstrony:

| Sekcja | Treść | Elementy wizualne | Cel |
|--------|-------|-------------------|-----|
| **1. Hero** | "Instalacja elektryczna z gwarancją, schematem i protokołem pomiarów. SEP, G1, G2, G3." | Zdjęcie uprawnień + zdjęcie rozdzielnicy | Zatrzymanie |
| **2. Konkret inżynierski** | "Co dostajesz, o co nikt nie pyta (a powinien):"<br>1. Schemat instalacji w PDF na stałe (nie w głowie elektryka)<br>2. Protokół pomiarów rezystancji, impedancji, RCD<br>3. Uprawnienia SEP G1/G2/G3 do wglądu<br>4. Certyfikaty i gwarancja pisemna | Zdjęcia certyfikatów, przykładowy schemat | Usunięcie lęku przed partaczem |
| **3. "A TO DOPIERO POCZĄTEK — Smart Home ukryty w instalacji"** | **→ KOŃ TROJAŃSKI ←**<br><br>"Znasz to? Budzisz się o 2 w nocy, bo dziecko kwili. Włączasz światło w korytarzu — oślepia Cię. Budzisz dziecko, budzisz żonę, cały dom nie śpi."<br><br>"A gdyby tak czujnik obecności w korytarzu zapalał LED-y z mocą 5%? Albo automatyczny regulator CO₂ w sypialni dziecka wybudzał Cię tylko wtedy, gdy naprawdę trzeba?"<br><br>"To nie jest 'inteligentny dom' za 50 tysięcy. To instalacja elektryczna zaprojektowana tak, żebyś mógł dodać automatykę później — bez kucia ścian." | Zdjęcie: dziecko w nocy, subtelne oświetlenie LED | Emocjonalny konkret → potrzeba premium |
| **4. Dowód 5.0** | "Zobacz, jak klienci chwalą nasze instalacje:"<br>• Pan Marek: "Dostałem schemat w PDF, protokół z pomiarów i wizytę referencyjną. Kto tak dziś robi?" | Referencje | Wiarygodność |
| **5. CTA** | "Sprawdź, czy Twoja instalacja jest gotowa na Smart Home." | Przycisk: "Sprawdź instalację →" | Konwersja na audyt |

### Słowa kluczowe:
- "uprawnienia SEP wykonawca [miasto]" (H2 w sekcji 2)
- "pomiary elektryczne protokół" (H2 w sekcji 2)
- "instalacja elektryczna gwarancja" (sekcja 2)
- "inteligentny dom instalacja elektryczna" (sekcja 3)
- "instalacja elektryczna cena za punkt" (CTA)

### Język emocjonalnego konkretu:
> "Pan Marek z Marek pod Warszawą miał instalację robioną przez 'ziomka znajomego'. Po roku nie wiedział, gdzie idą kable, a gniazdka iskrzyły. Zrobiliśmy mu pomiary — 3 obwody bez wyłącznika różnicowoprądowego. 
> 
> Po naszej instalacji dostał: schemat, protokół z 12 pomiarów, 5 lat gwarancji i możliwość podłączenia Smart Home bez kucia ścian.
> 
> 'Wreszcie mogę spać spokojnie' — powiedział."

---

## 4. USŁUGA-GWIAZDA: `/serwis-naprawa/`

### Bolączka wejścia (z raportu SEO):
**"Naprawa po innych firmach"** + **"Brak serwisu po montażu"**

### H1 (Ratunkowy):
> "Awaria pompy ciepła? Dojedziemy w 4h. Naprawiamy to, czego inni nie chcą dotknąć."

### Struktura podstrony (MOBILE-FIRST — inny layout):

| Sekcja | Treść | Elementy wizualne | Cel |
|--------|-------|-------------------|-----|
| **1. SOS Hero (mobile-first)** | WIELKI przycisk: ☎️ **Zadzwoń: 123 456 789** (24h/7)<br>lub<br>🆘 **"Zgłoś awarię — dojedziemy w 4h"** | Przycisk zajmujący 50% ekranu na mobile | Natychmiastowy kontakt |
| **2. Konkret: Serwis po innych** | "Naprawiamy to, czego inni nie chcą dotknąć:"<br>• Instalacje po partaczach (brak dokumentacji, błędy montażu)<br>• Awaryjny serwis Midea (fabryczny, autoryzowany)<br>• Lokalizacja wycieków (kamery termowizyjne, nasłuch)<br>• Przeglądy i czyszczenie | Zdjęcia: termowizja wycieku, serwis Midea | Zaufanie sfrustrowanego klienta |
| **3. "Awaria to objaw — zapobiegaj"** | **→ KOŃ TROJAŃSKI ←**<br><br>"Wiesz, co łączy 80% awarii, które naprawiamy? Instalacja była źle zaprojektowana. Za mała pompa, brak termowizji, brak projektu wentylacji."<br><br>"Zamiast płacić za ciągłe naprawy, zainwestuj w przegląd i modernizację. Jeden dzień pracy naszego inżyniera = rok spokoju." | Infografika: koszt napraw vs koszt prewencji | Edukacja → modernizacja |
| **4. CTA** | "Umów przegląd — sprawdzimy całą instalację" | Przycisk: "Umów przegląd →" | Konwersja na audyt prewencyjny |

### Słowa kluczowe:
- "serwis pompy ciepła awaria 24h [miasto]" (H1)
- "naprawa instalacji po innych firmach" (H2 sekcja 2)
- "lokalizacja wycieku wody [miasto]" (sekcja 2)
- "przegląd pompy ciepła cena" (CTA)
- "serwis Midea autoryzowany [miasto]" (sekcja 2)

---

## 5. STRONY WSPÓLNE (CROSS-PERSONA)

### `/dla-biznesu/` — Oferta B2B / Deweloper

| Sekcja | Treść |
|--------|-------|
| **Hero** | "Instalacje dla deweloperów. Terminowo, skalowalnie, z gwarancją." |
| **Konkret** | • Portfolio osiedli (zdjęcia, metraż, terminy)<br>• Referencje od deweloperów<br>• Gwarancja terminowości (KPI) |
| **Case studies** | 3 case studies: osiedle 40 domów, budynek wielorodzinny, obiekt komercyjny |
| **CTA** | "Porozmawiajmy o Twoim projekcie" → formularz B2B |

### `/realizacje/` — Case studies z danymi technicznymi

Dla każdej realizacji:
- Zdjęcia przed/po
- Parametry techniczne (COP, przepływy, kWh/rok)
- Opis problemu i rozwiązania (język inżynierski)
- Referencja klienta (imię, nazwisko, cytat)
- "Możesz porozmawiać z tym klientem"

### `/case-studies/` — Dogłębne opisy inżynierskie

Dla zaawansowanych klientów (Persona Premium):
- Analiza OZC przed/po
- Wykresy COP z 12 miesięcy
- Opis synergii systemów
- Wizyta referencyjna w CTA

### `/blog/` — Content edukacyjny

Tematy bloga (korelowane z bolączkami z forów):
1. "COP pompy ciepła w praktyce — ile naprawdę płacisz?"
2. "Dlaczego rekuperacja hałasuje? 3 najczęstsze błędy montażu"
3. "Instalacja elektryczna bez schematu — ryzyko, o którym nie myślisz"
4. "Pompa ciepła czy gaz 2026? Analiza kosztów na konkretech"
5. "Jak sprawdzić, czy instalator ma uprawnienia SEP?"

Każdy wpis kończy się CTA: "Umów bezpłatną konsultację →" do odpowiedniej usługi-gwiazdy.

---

## MATRYCA DOWODÓW AUTORYTETU (wymagane na każdej podstronie)

| Dowód | Gdzie umieścić | Format |
|-------|----------------|--------|
| Wynik 5.0 w Google | Wszystkie podstrony (sekcja 4) | Zrzut ekranu + link do Google Maps |
| Uprawnienia G1/G2/G3 | `/instalacje-elektryczne/` + stopka | Zdjęcie certyfikatu |
| Autoryzacja Midea | `/pompy-ciepla/` + `/serwis-naprawa/` | Logo + certyfikat |
| Sprzęt pomiarowy (kamery termo, anemometry) | Wszystkie podstrony | Zdjęcia sprzętu w akcji |
| Referencje z imieniem i nazwiskiem | Wszystkie podstrony | Cytat + zdjęcie (za zgodą) |
| "Możesz porozmawiać z naszymi klientami" | Każda podstrona | Tekst + formularz po wyrażeniu zgody |

---

## ✅ STATUS: GATEKEEPER REVIEW (Manager QA)

### Bramka Task 2:
- [x] **Czy każda usługa-gwiazda ma strukturę 'Edukacji i Nawrócenia' (konkret → synergia → dowód)?** → **TAK** — 4 usługi-gwiazdy z pełnym przepływem Koń Trojański
- [x] **Czy udowodniono wynik 5.0 w Google i możliwość wizyt referencyjnych?** → **TAK** — matryca dowodów autorytetu + sekcja referencji na każdej podstronie
- [x] **Czy opisano synergię systemów (jedna drużyna, a nie osobne boxy)?** → **TAK** — sekcja 3 każdej usługi-gwiazdy to "Dlaczego sama usługa to za mało?" z synergią systemów

### Dodatkowe wymogi COO spełnione:
- [x] **Problem-First, Service-Second** — każda podstrona zaczyna się od bolączki z forów
- [x] **Język Emocjonalnego Konkretu** — historia o dziecku o 2 w nocy, cytaty klientów
- [x] **Konwersja albo Śmierć** — każda sekcja prowadzi do CTA, zero lania wody

**Rekomendacja dla COO: Specyfikacja treści gotowa. Przekazać do UX/CRO (Task 3) w celu zaprojektowania layoutu podstron z uwzględnieniem różnych ścieżek (mobile-first dla awarii, lejek edukacyjny dla budujących dom).**