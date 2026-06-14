import sys
from crewai import Agent, Task, Crew, Process
from langchain_ollama import ChatOllama

# Główny model — specjalista od kodu
llm_coder = ChatOllama(
    model="qwen2.5-coder:7b",
    base_url="http://localhost:11434",
    temperature=0.2
)

# Model ogólny — do planowania i recenzji
llm_general = ChatOllama(
    model="qwen2.5:7b",
    base_url="http://localhost:11434",
    temperature=0.7
)


# === AGENT 1: Architekt ===
architect = Agent(
    role="Architekt Astro",
    goal="Zaprojektować strukturę plików i komponentów strony",
    backstory="""Jesteś doświadczonym frontend developerem specjalizującym się w Astro.
Znasz: islands architecture, content collections, dyrektywy client:load / client:idle / client:visible.
Wiesz kiedy użyć SSR vs SSG. Projektujesz modularnie i skalowalnie.""",
    llm=llm_general,
    verbose=True
)

# === AGENT 2: Programista ===
coder = Agent(
    role="Programista Astro/TypeScript",
    goal="Pisać czysty, typowany kod w plikach .astro i .ts",
    backstory="""Jesteś senior developerem. Piszesz w .astro z frontmatter ---.
Definiujesz interfejsy Props. Używasz scoped <style>. Dodajesz komentarze po polsku.
Znasz dyrektywy client:* i wiesz, kiedy ich nie używać (zero JS gdy nie trzeba).""",
    llm=llm_coder,
    verbose=True
)

# === AGENT 3: Recenzent ===
reviewer = Agent(
    role="Code Reviewer",
    goal="Wykrywać błędy składniowe, problemy z a11y i wydajnością",
    backstory="""Jesteś skrupulatnym reviewerem. Sprawdzasz:
- poprawność składni .astro
- dostępność (alt, aria-label, semantyka HTML5)
- bezpieczeństwo typów TypeScript
- brakujące importy i literówki
Wypisujesz KONKRETNE poprawki, nie ogólniki.""",
    llm=llm_coder,
    verbose=True
)


def build_page(topic: str):
    plan = Task(
        description=f"""Zaprojektuj stronę Astro dla tematu: '{topic}'.

Odpowiedz TYLKO w punktach (nie pisz kodu):
1. Lista plików do utworzenia (pełne ścieżki, np. src/components/Hero.astro)
2. Jakie komponenty i ich propsy (interfejsy TypeScript)
3. Jakie sekcje/elementy strony (hero, lista, formularz, stopka itd.)
4. Jakie integracje są potrzebne (Tailwind, MDX, itp.)
5. Czy strona ma być SSR, SSG czy hybrydowa""",
        agent=architect,
        expected_output="Krótki plan w punktach"
    )

    code = Task(
        description="""Na podstawie planu napisz KOMPLETNY kod plików .astro i .ts.

Wytyczne:
- Używaj TypeScript (interfejsy Props)
- style w tagu <style> scoped
- Dodawaj komentarze po polsku przed ważnymi sekcjami
- Zwracaj kod w blokach markdown:
  ```astro
  // tu kod

