# Ewoluująca Pamięć Projektu (Context Ledger)
**Status:** Aktywny rejestr wiedzy zespołu. Agenci mają obowiązek aktualizować ten plik po każdej debacie.

## 📌 Kluczowe Paradygmaty Projektu (Niezmienne)
1. **Problem-First, Service-Second:** Nigdy nie prezentujemy suchej usługi. Zawsze wychodzimy od problemu/bólu klienta i pokazujemy inżynierskie rozwiązanie.
2. **Język Emocjonalnego Konkretu:** Piszemy językiem najlepszych copywriterów. Zamiast "inteligentne oświetlenie", piszemy o "przenoszeniu kwilącego dziecka o 2 w nocy bez wypalania oczu światłem".
3. **Konwersja albo Śmierć:** Zero lania wody. Każda sekcja ma funkcję konwersyjną.
4. **Claim → Evidence → Source:** Każda obietnica musi mieć dowód w Evidence Registry.
5. **Konstytucja Marki (master_truth.md):** Zamrożona. Niezmienna. Nadrzędna.

## 🧠 Historia Iteracji i Wnioski (Uzupełniane przez Agentów)

* **Iteracja 1 (Korekta COO):** Wykryto błąd — agenci sprzedawali "zintegrowane systemy premium", których ludzie nie szukają w Google. → Strona działa jak **Koń Trojański**.

* **Iteracja 2 (Task 2 — Content Specification):** Struktura 5-sekcyjna: Problem → Konkret → Edukacja → Dowód 5.0 → CTA. Najsilniejszy "Koń": historia o dziecku o 2 w nocy.

* **Iteracja 3 (Rozbudowa zespołu):** Dodano agent_visual_qa_critic i agent_analytics_technical_seo.

* **Iteracja 4 (Task 3 — UX Wireframing):** Makiety V1 z różnymi layoutami dla person (Awaria SOS, Pompy, Elektryka).

* **Iteracja 5 (Task 4 — Visual QA):** Design System — paleta, Inter/Playfair, anatomia przycisków, WCAG 2.1 AA.

* **Iteracja 6 (Audyt COO — Raport V2):** Wykryto 3 błędy: brak geotargetowania, brak inżynierii wstecznej lejków, brak psychologii. Powstał raport V2 z 15 lokalizacjami i matrycą intencji.

* **Iteracja 7 (Pętla SEO → Content → UX):** Lead magnety, Wizard 5-krokowy, makiety V2.

* **Iteracja 8 (PRO-TECH Enterprise Blueprint):** System 5-filarowy:
    - **Filar 1a:** master_truth.md — niezmienna tożsamość (Inżynieria Spokoju Domu)
    - **Filar 1b:** business_facts.md — zmienne fakty operacyjne
    - **Filar 2:** evidence_registry.md — poziomy wiarygodności A/B/C/D
    - **Filar 3:** quality_gates.yaml — zero-jedynkowe bramki logiczne
    - **Filar 4:** docs/engineering/ — baza wiedzy technicznej (pompy, klimatyzacja, elektryka)
    - **Filar 5:** business_metrics.md — KPI i pętla zwrotna
    - **Nowi agenci:** market_assassin, evidence_officer, red_team_customer
    - **Zmiana:** brutralny cynik → Disney Critic

* **Iteracja 9 (Red Team Penetration Test — /pompy-ciepla/ i /klimatyzacja/):**
    * agent_red_team_customer przeprowadził test penetracyjny koncepcji dla obu podstron.
    * **Test /pompy-ciepla/:** 3 luki: brak certyfikatu SEP w hero, brak OZC, opinia Rosińskiego nieprzypisana do tezy.
    * **Test /klimatyzacja/:** 3 luki: brak zdjęć zabezpieczonych mebli, CTA bez korzyści, brak wyróżnienia Pani Agnieszki.
    * *Status:* Luki zidentyfikowane. Poprawki wymagane przed implementacją.

* **Iteracja 10 (Conversion System 2.0 — PRZEŁOM ARCHITEKTONICZNY):**
    * COO zdiagnozował krytyczny brak: system stał się maszyną do weryfikacji prawdy, a nie maszyną do generowania telefonów.
    * Po dyskusji nad 4 zastrzeżeniami oraz audycie COO (3 warunki zadziałania, 5 ryzyk) wprowadzono **13-warstwowy system**.
    * Warstwy 7-9: RT-CEL, CTA State Machine, Friction Control.
    * **Warstwa 10a (NOWA):** Master KPI Lock — jedna nadrzędna metryka (phone_calls_7d). Żadna decyzja architektoniczna nie może obniżyć trust score poniżej baseline 0.85.
    * **Warstwa 10b (NOWA):** Probabilistic CTA (zamiast forward-only). Użytkownik nie awansuje liniowo — skacze. CTA to rozkład prawdopodobieństwa, nie stan. Allow regression, emergency overrides all.
    * **Warstwa 10c (NOWA):** Anti-Manipulation Safety Layer — max 2 agresywne prompty na sesję, cooldown 60s, never trigger before 30s na pierwszej wizycie, trzecie naruszenie = disable RT-CEL na 24h.
    * *Finalny pipeline (13 warstw):* truth → evidence → weight → priority → expand → memory → distribute → close → evolve → collapse → constrain → distribute → protect.
    * *Jedno zdanie prawdy:* System wygrywa tylko wtedy, gdy klient czuje, że "to jedyni, którzy ogarniają mój problem" — a nie "to najbardziej zoptymalizowana strona jaką widziałem".

* **Iteracja 11 (CZYSTA ARCHITEKTURA — HVAC OS):**
    * **DIAGNOZA:** System miał dwa silniki, które się wzajemnie zagłuszały: "silnik decyzji" (13 warstw) + "silnik produkcji" (5 agentów).
    * **ROZWIĄZANIE:** Redefinicja ról — rozdzielenie "produkcji" od "optymalizacji".
    * **NOWY CREWAI (7 agentów, nie 13 warstw):**
        1. **Market Reality Agent** — psychologia rynku (mapuje 3 tryby: SOS, INVEST, COMPARE)
        2. **Trust Engine Agent** — CASE + FACT (nie marketing)
        3. **Problem Translator** — język klienta, nie branży (TO JEST KLUCZ)
        4. **Offer Architect** — 1 obietnica + 1 ryzyko + 1 dowód + 1 akcja
        5. **SEO Agent** — lokalne strony (pod PROBLEM, nie pod usługę)
        6. **Content Builder** — składa stronę (stała struktura: HERO → TRUST → EXPLANATION → RISK REVERSAL → CTA)
        7. **QA** — sprawdza konwersję (5s rozumie, 10s ufa, 15s wie co zrobić)
    * **STATUS:** System kompletny. Gotowy do implementacji.

* **Iteracja 12 (HVAC OS v8.2 — OSTATECZNA STRATEGIA):**
    * **CEL BIZNESOWY:** 24 zlecenia rocznie (pełne obłożenie), 3 linie produkcyjne ruchu:
        1. **Monolit 5 branż** (Full House): Pompa + Wod-Kan + Ogrzewanie + Rekuperacja + Elektryka w 14 dni. Target: Halinów, Cisie, Dębe Wielkie, Sulejówek, Wesoła.
        2. **Pompy ciepła i modernizacje:** Pojedyncze montaże / wymiana kotłów. Target: Mińsk Maz., Mrozy, Cegłów, Kałuszyn, Siennica.
        3. **Serwis SOS:** Awaria, przeglądy, usterki, czyszczenie. Target: cały promień 30km.
    * **GEOGRAFIA:** Promień 30km od Mińska Mazowieckiego (Oś A2 / DK92 / DK50). ZAPOMNIAĆ o Warszawie (Wilanów, Wawer, Otwock) — to błąd logistyczny.
    * **PRODUKT FLAGOWY:** Monolit 5 branż — kompletna instalacja w 14 dni dla domów do 100-150m². One-man responsibility, zero wojen między branżystami.
    * **ARCHITEKTURA WIDOCZNOŚCI (SEO Floodgate):** 3 pasy lokalizacji:
        - **Pas Prędkości A2:** Halinów, Cisie, Sulejówek, Dębe Wielkie, Wesoła → FULL HOUSE
        - **Pas Retrofit/Dom:** Mińsk, Mrozy, Cegłów, Kałuszyn, Siennica → ŚREDNIE
        - **Północny SOS:** Stanisławów, Jakubów, Dobre → SETKI MAŁYCH
    * **PLIKI WYJŚCIOWE (docs/output/):**
        - `monolit_5_branz_nowy_dom.md` — flagowy produkt, 5 branż w 14 dni
        - `pompy_ciepla_i_modernizacje.md` — montaż i modernizacja pomp ciepła
        - `rekuperacja_i_klimatyzacja.md` — czysty montaż rekuperacji i klimatyzacji
        - `serwis_sos_hvac.md` — serwis awaryjny, dojazd w 20 minut
    * **KONFIGURACJA AGENTÓW:** `config/crew_tasks_definition.yaml` (v8.0)
    * **BRAMKI QA:** `config/conversion_qa_gates.yaml` (v8.0)
    * **SZABLON:** `docs/templates/pure_conversion_landing.md` (v8.0)
    * **AUDYT:** `docs/audit/full_audit.md` — pełna inwentaryzacja ekosystemu
    * **STATUS:** Strategia ostateczna. Pliki gotowe do implementacji w Astro.
