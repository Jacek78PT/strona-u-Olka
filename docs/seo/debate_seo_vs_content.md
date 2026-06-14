# DEBATA: SEO Specialist vs Technical Content Architect
## Temat: Struktura silosów URL pod 4 persony (Task_1)

---

## 🔹 GŁOS 1: SEO & Market Research Specialist

**Propozycja struktury URL — 4 osobne silosy landingowe:**

```
/awaria/
/budujacy-dom/
/premium/
/deweloper/
```

Dodatkowo silosy usługowe typu:
```
/oferta/instalacje-elektryczne/
/oferta/instalacje-hydrauliczne/
/oferta/ogrzewanie/
/oferta/klimatyzacja/
/oferta/oze-fotowoltaika/
/oferta/inteligentny-dom/
```

Oraz cross-silosowe wpisy blogowe:
```
/blog/...
```

**Uzasadnienie SEO:**
1. Każda persona ma inną intencję wyszukiwania (Search Intent):
   - Awaria → [search intent: ratunkowy, transakcyjny natychmiast]
   - Budujący dom → [informacyjny → transakcyjny, długi lejek]
   - Premium → [informacyjny zaawansowany → transakcyjny]
   - Deweloper → [B2B, transakcyjny, specyficzne frazy]
2. Osobne silosy pozwalają na precyzyjne targetowanie fraz kluczowych bez kanibalizacji.
3. Linkowanie wewnętrzne między silosami buduje autorytet tematyczny (Topic Authority).

**Ryzyko (które widzę sam):** Mogę chcieć upchać zbyt dużo fraz w jednej sekcji kosztem UX.

---

## 🔹 GŁOS 2: Technical Content Architect

**Odpowiedź na propozycję SEO Specialist:**

Twoja struktura URL jest poprawna SEO, ale mam poważne zastrzeżenia inżynierskie:

### Zastrzeżenie 1: Użytkownik nie myśli silosami — myśli synergią

Klient budujący dom (Persona 2) nie szuka osobno "instalacji elektrycznej", "hydraulicznej" i "ogrzewania". On szuka **kompleksowej firmy, która zrobi wszystko pod klucz**. Rozbijanie na silosy usług osobno tworzy wrażenie, że jesteśmy subwykonawcą punktowym, a nie generalnym wykonawcą instalacji.

**Propozycja:** Zamiast osobnych `/oferta/instalacje-.../` proponuję jedną sekcję `/kompleksowe-instalacje/` z opisem synergii systemów.

### Zastrzeżenie 2: Osobny landing "Awaria" — tak, ale z przestrogą

Landing `/awaria/` ma sens biznesowy (szybki kontakt). Ale z inżynierskiego punktu widzenia awarie to objaw błędów projektowych. Powinniśmy pokazać, że **dobrze zaprojektowana instalacja minimalizuje ryzyko awarii**. Inaczej promujemy fix zamiast prewencji.

**Kompromis:** Landing `/awaria/` istnieje, ale zawiera sekcję "Dlaczego warto zapobiegać?" kierującą do oferty kompleksowej.

### Zastrzeżenie 3: Deweloper nie kliknie w "premium"

Deweloper (Persona 4) to B2B. On nie będzie szukał na stronie zakładki `/deweloper/`. On szuka:
- Portfolio realizacji
- Referencji od innych deweloperów
- Gwarancji terminowości

**Propozycja:** Zamiast `/deweloper/` → `/dla-biznesu/` z case studies i danymi o skali projektów.

### Zastrzeżenie 4: Blog to za mało na dowód autorytetu

Blog jest dobry, ale nie sprzedaje premium. Potrzebujemy sekcji `/case-studies/` i `/realizacje/`, gdzie inżyniersko opisujemy parametry techniczne (COP pompy, rekuperacja CO2, oszczędności kWh/rok).

---

## 🔹 KOMPROMIS (po dyskusji — consensus)

| Persona | Struktura URL | Uzasadnienie |
|---------|--------------|--------------|
| **Awaria** | `/awaria/` | Landing błyskawiczny, mobile-first, telefon 24h na samej górze. Z sekcją prewencyjną na dole. |
| **Budujący dom** | `/dla-domu/` | Zamiast osobnych podstron usług — jedna ścieżka kompleksowa opisująca synergię systemów. |
| **Premium** | `/systemy-premium/` | Osobny silos dla zaawansowanych technologii (OZE, smart home, rekuperacja). |
| **Deweloper / Biznes** | `/dla-biznesu/` | Portfolio B2B, case studies skalowanych projektów, referencje. |

**Wspólne silosy (cross-persona):**
```
/realizacje/           → case studies z danymi technicznymi
/case-studies/         → dogłębne opisy inżynierskie
/blog/                 → content edukacyjny
```

**1 główna strona oferty (zamiast rozbicia na 6 podstron usług):**
```
/oferta/               → strona główna oferty z opisem synergii systemów
                         (wszystkie instalacje pod klucz)
```

**Ustalenia końcowe:**
- Landing `/awaria/` **musi** się różnić layoutem od ścieżki `/dla-domu/` — to wymóg UX/CRO
- Opisy techniczne na `/case-studies/` muszą być przetłumaczone na język korzyści — to wymóg Content Architekta
- Żadna podstrona nie może być pusta treściowo (SEO vs Content — warunek wzajemny)

---

## ✅ STATUS: GATEKEEPER REVIEW (Manager QA)

**Zatwierdzenie bramki Task 1:**
- [x] Czy struktura silosów URL uwzględnia osobne landingi pod 4 persony? → **TAK** (`/awaria/`, `/dla-domu/`, `/systemy-premium/`, `/dla-biznesu/`)
- [x] Czy Content Architect zgadza się, że te frazy da się opisać inżyniersko? → **TAK**, przy warunku synergii systemów zamiast osobnych boxów usługowych

**Rekomendacja dla COO: Przyjąć kompromis i przejść do Task 2 (Content Specification).**