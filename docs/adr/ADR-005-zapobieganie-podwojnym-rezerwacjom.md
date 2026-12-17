# ADR-005: Zapobieganie podwójnym rezerwacjom

- **Status:** propozycja (zatwierdzenie przez review PR) · **Data:** <uzupełnić po zatwierdzeniu> · **Autorzy:** Szymon Kijanka, Maciej Drechny, Jakub Czapik

## Kontekst
Podwójne rezerwacje to główny problem klienta. Dwóch klientów może jednocześnie zarezerwować to
samo auto w nakładającym się terminie.

## Decyzja
1. Okres najmu to przedział **[start_date, end_date)** – zwrot i kolejny odbiór tego samego dnia nie kolidują.
2. W `ReservationService.create()` w jednej transakcji:
   - blokada wiersza auta `SELECT … FOR UPDATE` (`CarRepository.get_for_update`),
   - sprawdzenie nakładania z rezerwacjami w statusach blokujących (`PENDING`, `CONFIRMED`, `PICKED_UP`),
   - zapis rezerwacji i `COMMIT` (zwalnia blokadę).
3. Wyszukiwanie wolnych aut używa tego samego warunku nakładania w SQL.

## Rozważane alternatywy
| Alternatywa | Dlaczego odrzucona |
|---|---|
| Tylko sprawdzenie w kodzie, bez blokady | Wyścig: dwa równoległe żądania mogą przejść sprawdzenie jednocześnie. |
| Ograniczenie `EXCLUDE USING gist` w PostgreSQL | Najmocniejsza gwarancja, ale specyficzne dla PostgreSQL i niedostępne w SQLite używanym w testach. |
| Kolejka rezerwacji | Nadmiarowa złożoność dla małej wypożyczalni. |

## Konsekwencje
- (+) Brak podwójnych rezerwacji także przy równoległych żądaniach (PostgreSQL).
- (+) Reguła nakładania opisana i przetestowana jednostkowo w `domain/rules.py` (`periods_overlap`).
- (−) Ten sam warunek jest powtórzony w zapytaniach SQL repozytoriów – przy zmianie reguły trzeba zmienić oba miejsca (pokrywają to testy serwisów).
- (−) W SQLite blokada jest ignorowana – testy sprawdzają logikę, nie współbieżność.
