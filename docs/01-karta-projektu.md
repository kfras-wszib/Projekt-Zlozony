# Karta projektu – Wypożyczalnia Samochodów

**Przedmiot:** Projekt złożony · **Sprint:** 0 (4.12–11.12.2026) · **Autor:** Kamil Druzgała (Product Owner)
**Repozytorium:** https://github.com/kfras-wszib/Projekt-Zlozony · **Tablica Scrum:** https://trello.com/b/slZktCMZ

## Temat
Webowy system rezerwacji samochodów dla małej, lokalnej wypożyczalni (jeden oddział, flota ok. 10–50 aut, 1–3 pracowników).

## Problem
Mała wypożyczalnia przyjmuje rezerwacje telefonicznie i zapisuje je w zeszycie lub arkuszu. Skutki:
- zdarzają się podwójne rezerwacje tego samego auta w tym samym terminie,
- klient poza godzinami pracy nie może sprawdzić, które auta są wolne,
- ceny liczone są ręcznie, co prowadzi do błędów przy rabatach i opłatach za spóźniony zwrot,
- właściciel nie ma wglądu w obłożenie floty i przychody.

## Docelowi użytkownicy
- **Klient** – osoba prywatna wynajmująca auto na kilka dni (wyjazd, auto zastępcze); chce szybko sprawdzić dostępność i cenę.
- **Pracownik wypożyczalni** – zarządza flotą, potwierdza rezerwacje, wydaje i przyjmuje auta.

## Wizja produktu
> Dla klientów małej wypożyczalni, którzy chcą szybko sprawdzić i zarezerwować wolne auto,
> **Wypożyczalnia Samochodów** to aplikacja webowa, która pokazuje dostępność aut w wybranym terminie
> i od razu wylicza cenę najmu. W przeciwieństwie do rezerwacji telefonicznych i arkusza
> działa całą dobę, wyklucza podwójne rezerwacje i daje pracownikowi jedno miejsce do obsługi floty.

## Zakres MVP (Must have – 11 historyjek, 42 SP, gotowe na koniec Sprintu 3)
Rejestracja i logowanie z rolami Klient / Pracownik · oferta aut z filtrami · dostępność aut w terminie ·
rezerwacja z automatycznym wyliczeniem ceny · lista „Moje rezerwacje” · anulowanie rezerwacji ·
dodawanie, edycja i wycofywanie aut (CRUD floty) · potwierdzanie / odrzucanie rezerwacji przez pracownika.

**Poza zakresem (Won't have this time):** płatności online, powiadomienia e-mail/SMS, natywna aplikacja mobilna,
wiele oddziałów, opinie o autach. Pełny backlog: tablica Trello i `docs/scrum/product-backlog.md`.

## Zespół i role Scrum
| Rola | Osoba |
|---|---|
| Product Owner | Kamil Druzgała |
| Scrum Master | Karol Adamski |
| Developers | Szymon Kijanka, Maciej Drechny, Jakub Czapik (PO i SM również programują) |
| Klient / interesariusz | Konrad Frąś |

## Miary sukcesu
- Wszystkie historyjki Must have działają na koniec Sprintu 3 i spełniają Definition of Done.
- System nie pozwala zarezerwować auta zajętego w wybranym terminie.
- Cena rezerwacji jest wyliczana automatycznie na podstawie stawki za dobę i długości najmu.
- Aplikację można uruchomić jednym poleceniem (`docker compose up`) na czystym środowisku.

**Status:** temat i zakres MVP zatwierdzone przez klienta (Konrad Frąś) 13.12.2026 – karta w Trello, PR #6. Potwierdzenie tematu przez prowadzącego (bramka B1): do odnotowania.
