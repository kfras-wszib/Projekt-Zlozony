# Sprint 2 – Sprint Planning

- **Data:** 2026-12-18 · **Forma:** na żywo (po Retro S1), 6/6 osób · **Decyzja:** Kamil Druzgała (PO)
- **Okres sprintu:** 2026-12-18 (po Retro S1) – 2027-01-03 (Sprint Review)
- **Pojemność zespołu:** 6 osób, ok. 2 tygodnie (przerwa świąteczna) · **Velocity z poprzedniego sprintu:** 6 SP (sprint 5-dniowy, w większości analiza i architektura)

## Cel sprintu
> Klient może zarezerwować wolne auto.

Przyrost: tag `v0.2`.

## Wybrane pozycje backlogu

| ID | Pozycja | MoSCoW | SP | Osoby |
|---|---|---|---|---|
| US-03 | Oferta aut z filtrami | M | 5 | Kamil |
| US-08 | Dodanie auta (pracownik) | M | 3 | Jakub |
| US-04 | Dostępność aut w terminie | M | 5 | Kamil |
| US-05 | Rezerwacja z wyliczeniem ceny | M | 8 | Maciej |
| US-06 | Moje rezerwacje | M | 2 | Maciej |
| US-09 | Edycja auta | M | 2 | Jakub |

**Razem:** 25 SP.

**Decyzje PO:**
- zakres zgodny z `plan-sprintow.md`;
- Sprint Review przesunięte z 1.01 (Nowy Rok) na **3.01.2027**; koniec Sprintu 3 (MVP, bramka B3) bez zmian – 15.01.

## Daily Scrum w Sprincie 2
Asynchronicznie na karcie „Daily Scrum – wpisy Sprintu 2”, do 21:00: **pon 21.12 · czw 24.12 · pon 28.12 · czw 31.12**.

## Ryzyka / zależności
- przerwa świąteczna w środku sprintu – stąd pierwszy PR w ciągu 3 dni od rozpoczęcia pracy (działanie z Retro S1);
- US-04 i US-05 zależą od US-03 (oferta) i modeli z T-05;
- US-05 (8 SP) największa – review od Szymona wg `podzial-pracy.md`;
- velocity S1 (6 SP) nie jest miarodajne dla sprintu implementacyjnego – zgodnie z planem przy opóźnieniu PO przesuwa US-09 (i ew. US-06) do S3 bez zmiany MoSCoW.

## Działania z poprzedniej retrospektywy uwzględnione w tym sprincie
- pierwszy PR (może być draft) w ciągu 3 dni od rozpoczęcia pracy nad kartą, karta w „W trakcie” (każdy, pilnuje Karol);
- Daily 2× w tygodniu w ustalone dni, do 21:00 (każdy, pilnuje Karol);
- sekcja „Jak pushować” w README (Szymon, do 23.12).
