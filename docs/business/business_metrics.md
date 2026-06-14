# 📈 BUSINESS METRICS & FEEDBACK LOOP
> **Rygor:** System mierzenia skuteczności lejka i wizardów. Analityka bez lania wody.

## 1. Główne KPI Lejka (Miesięczne)

| KPI | Definicja | Cel miesięczny | Skąd dane |
|-----|-----------|----------------|-----------|
| **Lead Generation** | Liczba unikalnych zapytań z 5-krokowego Wizarda (Krok 5 wypełniony) | > [X] / mc | GA4 event: `lead_wizard_completed` |
| **SOS Call Rate** | Liczba kliknięć `tel:` na mobile z `/serwis-naprawa/` | > [X] / mc | GA4 event: `sos_click` |
| **Lead Magnet Capture** | Pobranie e-booka z formularzem (3 pola) | > [X] / mc | GA4 event: `lead_magnet_download` |
| **Wizard Drop-off Rate** | Procent porzuceń na każdym kroku | Krok 3 < 40% | GA4 event: `wizard_dropout` |
| **Phone Call Conversion** | Rozmowa > 30s po kliknięciu tel: | > [X] / mc | GA4 event: `sos_phone_call` |
| **Visit Booking Rate** | Umówienie wizyty po wizardzie | > [X] / mc | GA4 event: `lead_visit_booked` |

## 2. Pętla Zwrotna (Feedback Loop)

| Warunek | Działanie | Odpowiedzialny |
|---------|-----------|----------------|
| Krok 3 Wizarda (budżet) Drop-off > 40% | UX Expert + Content: przeprojektować mikro-copy, rozbić na widełki cenowe z kotwiczeniem | UX + Content |
| Krok 1 Wizarda Drop-off > 50% | SEO: zmiana kolejności usług, dodanie najpopularniejszej (klimatyzacja) na pierwsze miejsce | SEO |
| Lead Magnet Capture < 20% | Content: skrócić formularz do 2 pól, wzmocnić value proposition | Content |
| SOS Call Rate spada > 30% m/m | UX: zwiększyć sticky bar, dodać drugi przycisk w hero | UX |
| Brak konwersji z silosu lokalnego > 60 dni | SEO: audyt widoczności, dodanie opinii lokalnych | SEO |

## 3. Pomiar Skuteczności Wizarda (dataLayer)

| Krok | Zdarzenie GA4 | Mierzone | Próg alarmowy |
|------|--------------|----------|---------------|
| 1 | `wizard_step_1` | Wybór usługi | Drop-off > 50% |
| 2 | `wizard_step_2` | Parametry budynku | Drop-off > 40% |
| 3 | `wizard_step_3` | Budżet | Drop-off > 40% |
| 4 | `wizard_step_4` | Wynik + Lead Magnet | Lead Magnet Capture < 20% |
| 5 | `wizard_step_5` | Dane kontaktowe | Drop-off > 30% |

## 4. Alokacja Wartości Konwersji (ROAS)

| Zdarzenie | Wartość (PLN) | Uzasadnienie |
|-----------|--------------|-------------|
| `lead_wizard_completed` | 50 PLN | Lead średniej jakości, wymaga kontaktu |
| `lead_phone_call` | 80 PLN | Lead wysokiej jakości, klient aktywny |
| `lead_magnet_download` | 15 PLN | Lead niskiej jakości, remarketing |
| `lead_visit_booked` | 200 PLN | Lead premium, wizyta = 60% szansy na kontrakt |