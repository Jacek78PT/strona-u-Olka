# 📄 SZABLON — Pure Conversion Landing Page
> **Wersja:** 8.0
> **Zasada:** Klient widzi tylko: PROBLEM → DOWÓD → TELEFON
> **Backend:** Filtry (evidence, quality, engineering, master_truth) niewidoczne dla klienta

---

## STRUKTURA (stała dla każdej podstrony)

```markdown
# 1. HERO BLOCK (Czas: 5 sekund na zrozumienie)

## NAGŁÓWEK (H1):
Uderzenie w konkretny problem + lokalizacja
Format: "[Problem klienta] w [Lokalizacja]? [Obietnica]."

Przykłady:
- "Przeplacasz za prąd przez źle dobraną pompę w Sulejówku? Poprawiamy w 1 dzień."
- "Rekuperacja hałasuje w nocy w Mińsku? Cisza po 2h regulacji."
- "Twój elektryk nie dał Ci schematu w Otwocku? My dajemy — i protokół pomiarów."
- "Awaria pompy ciepła o 3 w nocy w Halinowie? Przyjedziemy w 4h."

## PODNAGŁÓWEK:
Prosta deklaracja: Kto za to odpowiada, brak podwykonawców, stała cena.
Format: "[Nazwa firmy]. [Fakt]. [Gwarancja]."

Przykłady:
- "PRO-TECH. 3 ekipy, 0 podwykonawców. Polisa OC 1 000 000 PLN."
- "Certyfikowany instalator Daikin. Dojazd w 4h. Gwarancja 5 lat."

## TRUST SIGNALS:
- ⚡ Dojazd w 4h
- 🛡️ Polisa OC 1 000 000 PLN
- ⭐ 50+ opinii Google
- 🏆 Autoryzowany instalator Daikin

## PRIMARY CTA:
**Zadzwoń: [NUMER TELEFONU]**
- Sticky, 64px, #DC2626
- Telefon: tel:+48[NUMER]

---

# 2. TRUST BLOCK (Czas: 10 sekund na zaufanie)

## EVIDENCE CASE (Historia klienta):
Format: "[Imię] w [Lokalizacja] miał [problem]. [Co zrobiliśmy]. [Efekt]."

Przykłady:
- "U Piotra w Mińsku pompa taktowała 40 razy na dobę. Przebudowaliśmy hydraulikę, rachunki spadły o 42%."
- "U Ani w Otwocku elektryk nie dał schematu. Zrobiliśmy pomiary — 3 obwody bez RCD. Po naszej instalacji dostała schemat, protokół i 5 lat gwarancji."
- "U Marka w Sulejówku rekuperacja głośna jak traktor. Wymieniliśmy tłumiki akustyczne. cisza w sypialni: 28 dB."

## HARD FACT (Twardy dowód):
Format: "[Fact] + [Numer/Wartość]"

Przykłady:
- "Polisa OC na 1 000 000 PLN — bierzemy odpowiedzialność za Twój dom."
- "Dobór wyłącznie przez inżynierskie OZC (PN-EN 12831), nie z metrażu."
- "3 ekipy monterskie, 0 podwykonawców — nasze ręce, nasza jakość."
- "Uprawnienia SEP G1/G2/G3 do wglądu — nie wierzymy na słowo."

---

# 3. EXPLANATION & RISK REVERSAL (Jak rozwiązujemy problem)

## PROCEDURA:
Format: "Krok 1: [Co robimy]. Krok 2: [Co robimy]. Krok 3: [Co robimy]."

Przykłady:
- "Krok 1: Diagnostyka (termowizja, pomiary, analiza OZC) — 0 zł przy zleceniu."
- "Krok 2: Projekt instalacji (hydraulika, elektryka, automatyka) — zatwierdzasz przed montażem."
- "Krok 3: Montaż (czysty, bez pyłu, z folią ochronną) — 1-2 dni."

## DLACZEGO INNI PSUJĄ:
Format: "[Typowy błąd konkurencji]. [Co my robimy inaczej]."

Przykłady:
- "Konkurencja dobiera pompę z metrażu (12kW do domu 120m²). My robimy OZC — i wiemy, że 8kW wystarczy."
- "Inni elektrycy robią 'na dzika' — bez schematu, bez pomiarów. My dajemy schemat PDF, protokół z 12 pomiarów i 5 lat gwarancji."
- "Firmy montują rekuperację bez projektu wentylacji. My projektujemy przed montażem — i wiemy, że w sypialni będzie cicho."

## RISK REVERSAL (Kto bierze odpowiedzialność):
Format: "[Gwarancja]. [Polisa]. [Poprawki]."

Przykłady:
- "5 lat gwarancji na instalację. Polisa OC 1 000 000 PLN. Poprawki w cenie."
- "Jeśli coś nie działa — przyjeżdżamy i naprawiamy. Nasz koszt, nie Twój."
- "Nie dajemy Ci rachunku bez protokołu. Dostajesz: schemat, protokół, kartę gwarancyjną, kopię polisy."

---

# 4. CTA MACHINE (Co mam zrobić teraz?)

## JEDNA AKCJA:
Format: "Zadzwoń teraz pod numer [X]. [Kto odbierze]. [Co zrobimy]."

Przykład:
"Zadzwoń teraz pod numer [NUMER]. Odbierze inżynier, nie bot i nie handlowiec. Zdiagnozujemy problem w 5 minut przez telefon."

## SECONDARY CTA:
"Nie lubisz dzwonić? Umów wizytę online — przyjedziemy w ciągu 48h."

---

# 5. FAQ (Edukacja SEO)

## Format:
Pytanie klienta → Krótka odpowiedź → Dowód (CASE lub FACT)

Przykłady:
- "Ile kosztuje pompa ciepła? Od 25 000 do 45 000 PLN z montażem. Przykładowa realizacja: dom 150m², pompa 10 kW, koszt: 32 000 PLN. Oszczędność: 2 500 PLN/rok vs gaz."
- "Czy pompa ciepła działa w zimie? Tak — nawet przy -25°C. Case study: awaria w styczniu, -12°C, przyjechali w 3h."
- "Czy dajecie gwarancję? 5 lat na instalację. Gwarancja producenta: Daikin 5 lat, Midea 3 lata. Polisa OC: 1 000 000 PLN."
```

---

## ZASADY (niezmienne):

1. **Każda podstrona = jeden problem → jeden dowód → jeden telefon**
2. **Zakaz marketingowego bełkotu** (quality_gates.yaml)
3. **Każde twierdzenie = dowód** (evidence_registry.md)
4. **Język klienta, nie branży** (problem_translator)
5. **Primary CTA = telefon (tel:)**, nie formularz
6. **Sticky CTA na mobile i desktop** (zawsze widoczny)
7. **Schema.org LocalBusiness** na każdej podstronie lokalnej
8. **Unikalna treść dla każdej lokalizacji** (zakaz duplikacji)