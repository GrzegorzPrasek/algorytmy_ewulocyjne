# Roadmap — Zadanie 16: DE/rand/1/bin z adaptacją F (MSR i PSR)

## Benchmark: CEC 2017, D ∈ {10, 30}
## Biblioteka CEC: cecxx (https://codeberg.org/ewarchul/cecxx) — wymaganie prowadzącego

---

## Etap 0: Środowisko i zależności
- [ ] Zainicjalizować repozytorium git
- [ ] Skonfigurować środowisko Python (venv/conda)
- [ ] Zainstalować cecxx (Python bindings — `cecpy`)
- [ ] Zainstalować pozostałe zależności (numpy, scipy, matplotlib)
- [ ] **Checkpoint:** Wywołać dowolną funkcję CEC 2017 z cecpy i sprawdzić, czy zwraca poprawną wartość

## Etap 1: Implementacja bazowego DE/rand/1/bin
- [ ] Zaimplementować klasyczny DE/rand/1/bin ze stałym F
- [ ] Obsługa ograniczeń box-constraints (bouncing/clipping)
- [ ] Logowanie historii: najlepsza wartość, średnia, F w każdej iteracji
- [ ] **Checkpoint:** Uruchomić na 2–3 funkcjach CEC 2017 (D=10), sprawdzić czy zbiega do rozsądnych wartości

## Etap 2: Implementacja MSR (Median Success Rule)
- [ ] Zaimplementować mechanizm MSR do adaptacji F
- [ ] Wariant DE-MSR jako podklasa/wariant bazowego DE
- [ ] **Checkpoint:** Porównać przebieg F w czasie z wartością stałą; sprawdzić czy adaptacja reaguje sensownie na łatwe/trudne funkcje

## Etap 3: Implementacja PSR (Population Success Rule)
- [ ] Zaimplementować mechanizm PSR do adaptacji F
- [ ] Wariant DE-PSR jako podklasa/wariant bazowego DE
- [ ] **Checkpoint:** Analogicznie jak dla MSR — wizualizacja przebiegu F, porównanie z bazowym

## Etap 4: Framework eksperymentalny
- [ ] Skrypt do uruchamiania pełnych eksperymentów (wszystkie funkcje CEC 2017, oba wymiary, wiele powtórzeń)
- [ ] Zapisywanie ziaren PRNG dla powtarzalności
- [ ] Zapisywanie wyników do plików CSV/JSON
- [ ] Budżet ewaluacji: 10^4 * D
- [ ] **Checkpoint:** Uruchomić mini-eksperyment (3 funkcje, 5 powtórzeń, D=10) dla wszystkich 3 wariantów, sprawdzić czy pipeline działa end-to-end

## Etap 5: Pełne eksperymenty numeryczne
- [ ] Uruchomić pełne eksperymenty: 3 algorytmy × 30 funkcji × 2 wymiary × N powtórzeń
- [ ] Zebrać dane: błąd końcowy, przebieg zbieżności, przebieg F
- [ ] **Checkpoint:** Sprawdzić kompletność danych, brak NaN/inf, sensowność wyników

## Etap 6: Analiza statystyczna i wizualizacje
- [ ] Tabele zbiorcze: mean, median, std, best, worst dla każdej funkcji/wymiaru/algorytmu
- [ ] Testy Wilcoxona (pairwise) + ranking zbiorczy (np. Friedman)
- [ ] Wykresy zbieżności (convergence curves)
- [ ] Wykresy przebiegu F w czasie
- [ ] Analiza zachowania F w zależności od typu funkcji (unimodal/multimodal/hybrid/composition)
- [ ] **Checkpoint:** Przejrzeć wykresy i tabele — czy wyniki są spójne i dają się zinterpretować?

## Etap 7: Dokumentacja końcowa (Springer Nature template)
- [ ] Opis problemu i algorytmów
- [ ] Opis eksperymentów
- [ ] Wyniki i dyskusja
- [ ] Różnice względem dokumentacji wstępnej (jeśli są)
- [ ] Sekcja o użyciu LLM (jeśli dotyczy)
- [ ] Skrypt odtwarzający eksperymenty i wykresy
- [ ] **Checkpoint:** Sprawdzić czy PDF ≤ 8 stron, czy wszystko się kompiluje

## Etap 8: Pakowanie i oddanie
- [ ] git bundle
- [ ] Nazewnictwo plików wg wymagań: wae-end-16-2026l-329923-327394.{pdf,bundle}
- [ ] Sprawdzić przenośność (Linux)
- [ ] **Checkpoint:** Sklonować bundle na czysto, uruchomić skrypt odtwarzający

---

## Kluczowe terminy
| Co | Kiedy |
|---|---|
| Prezentacja wyników cząstkowych | 28.05.2026 |
| Dokumentacja końcowa + kod | 11.06.2026 |
