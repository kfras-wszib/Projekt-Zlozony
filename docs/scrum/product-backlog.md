# Product Backlog

Uporządkowany przez Product Ownera: najpierw **Must have**, potem **Should**, **Could**; pozycje **Won't**
na dole. Kryteria akceptacji: [analiza wymagań, sekcja 4](../02-analiza-wymagan.md#4-kryteria-akceptacji-given--when--then).
Ten plik to punkt startowy – właściwy backlog prowadzimy na tablicy Trello „Wypożyczalnia Samochodów” (lista „Product Backlog”, etykiety MoSCoW, SP w tytule karty),
a na koniec każdego sprintu eksportujemy go do `docs/scrum/sprinty/sprint-N/` (eksport JSON lub zrzut ekranu tablicy).

| Kol. | ID | Tytuł | MoSCoW | SP | Sprint (plan) | Właściciel |
|---|---|---|---|---|---|---|
| 1 | US-01 | Rejestracja konta klienta | M | 3 | S1 | Dev C |
| 2 | US-02 | Logowanie / wylogowanie, role | M | 3 | S1 | Dev C |
| 3 | US-03 | Oferta aut z filtrami | M | 5 | S1 | PO (Dev A) |
| 4 | US-08 | Dodanie auta (pracownik) | M | 3 | S2 | Dev E |
| 5 | US-04 | Dostępność aut w terminie | M | 5 | S2 | PO (Dev A) |
| 6 | US-05 | Rezerwacja z wyliczeniem ceny | M | 8 | S2 | Dev D |
| 7 | US-06 | Moje rezerwacje | M | 2 | S2 | Dev D |
| 8 | US-09 | Edycja auta | M | 2 | S2 | Dev E |
| 9 | US-07 | Anulowanie rezerwacji przez klienta | M | 3 | S3 | Dev D |
| 10 | US-10 | Usunięcie / wycofanie auta | M | 3 | S3 | Dev E |
| 11 | US-11 | Potwierdzanie / odrzucanie rezerwacji | M | 5 | S3 | Interesariusz (Dev F) |
| 12 | US-12 | Wydanie i zwrot auta | S | 5 | S4 | Interesariusz (Dev F) |
| 13 | US-13 | Rabat 10% od 7 dni | S | 2 | S4 | Dev D |
| 14 | US-14 | Status „w serwisie” | S | 3 | S4 | Dev E |
| 15 | US-15 | Szczegóły auta | S | 2 | S4 | PO (Dev A) |
| 16 | US-16 | REST API + OpenAPI | S | 3 | S4 | Dev C |
| 17 | US-17 | Statystyki dla pracownika | C | 5 | S5 | Interesariusz (Dev F) |
| 18 | US-20 | Opłata za spóźniony zwrot | C | 3 | S5 | Interesariusz (Dev F) |
| 19 | US-18 | Edycja profilu | C | 2 | S5 | SM (Dev B) |
| 20 | US-21 | Wycena przed rezerwacją (API) | C | 2 | S5 | Dev D |
| 21 | US-19 | Sortowanie oferty | C | 1 | S5 | PO (Dev A) |
| – | W-01 | Płatności online | W | – | – | – |
| – | W-02 | Powiadomienia e-mail/SMS | W | – | – | – |
| – | W-03 | Natywna aplikacja mobilna | W | – | – | – |
| – | W-04 | Wiele oddziałów | W | – | – | – |
| – | W-05 | Opinie o autach | W | – | – | – |

**Suma:** M = 42 SP (60%) · S = 15 SP (21%) · C = 13 SP (19%) · razem 70 SP.

## Zadania techniczne (bez kategorii MoSCoW, realizowane w ramach DoD)

| ID | Zadanie | Sprint | Właściciel |
|---|---|---|---|
| T-01 | Repozytorium, ochrona gałęzi `main`, szablon PR, tablica Trello | S0 | SM (Dev B) + Dev E |
| T-02 | Szkielet aplikacji (warstwy, konfiguracja ze zmiennych środowiskowych) | S0 | Dev E |
| T-03 | CI: ruff + pytest + pokrycie + build Docker | S0 | SM (Dev B) + Dev C |
| T-04 | Dockerfile + docker-compose (PostgreSQL, healthcheck, wolumen) | S1 | Dev E |
| T-05 | Modele danych User/Car/Reservation + seed danych demo | S1 | Dev E + Dev C |
| T-06 | Szablon bazowy HTML, CSS, komunikaty flash, CSRF | S1 | Dev C |
| T-07 | Testy integracyjne: trwałość po restarcie, wydajność 1000 rekordów | S3 | Dev F |
| T-08 | Scenariusz demo, raport końcowy, prezentacja | S5 | cały zespół |
