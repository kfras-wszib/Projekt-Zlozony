# Analiza wymagań (MoSCoW) – Wypożyczalnia Samochodów

**Wersja:** 1.0 · **Sprint:** 1 (bramka B2) · **Odpowiadają:** Kamil Druzgała (PO), Konrad Frąś (interesariusz)
**Źródła:** [karta projektu](01-karta-projektu.md) · Product Backlog na tablicy Trello · [docs/scrum/product-backlog.md](scrum/product-backlog.md)

Dokument jest aktualizowany do końca projektu. Każda zmiana kategorii MoSCoW trafia do [rejestru zmian](#7-rejestr-zmian-priorytetów-moscow).

## Spis treści
1. [Problem i docelowi użytkownicy](#1-problem-i-docelowi-użytkownicy)
2. [Persony](#2-persony)
3. [Wymagania funkcjonalne – historyjki użytkownika](#3-wymagania-funkcjonalne--historyjki-użytkownika)
4. [Kryteria akceptacji (Given / When / Then)](#4-kryteria-akceptacji-given--when--then)
5. [Wymagania niefunkcjonalne](#5-wymagania-niefunkcjonalne)
6. [Diagram przypadków użycia](#6-diagram-przypadków-użycia)
7. [Rejestr zmian priorytetów MoSCoW](#7-rejestr-zmian-priorytetów-moscow)

---

## 1. Problem i docelowi użytkownicy

Mała, lokalna wypożyczalnia (jeden oddział, flota ok. 10–50 aut, 1–3 pracowników) przyjmuje rezerwacje telefonicznie i zapisuje je w zeszycie lub arkuszu. Skutki:

- podwójne rezerwacje tego samego auta w tym samym terminie,
- klient poza godzinami pracy nie wie, które auta są wolne,
- ceny liczone ręcznie – błędy przy rabatach i opłatach za spóźnienie,
- brak wglądu w obłożenie floty i przychody.

**Użytkownicy i role w systemie (W4):**

| Rola | Kto | Uprawnienia |
|---|---|---|
| Gość | osoba niezalogowana | przegląda ofertę, zakłada konto |
| Klient | osoba prywatna wynajmująca auto | rezerwuje, widzi i anuluje swoje rezerwacje |
| Pracownik | obsługa wypożyczalni | zarządza flotą (CRUD), potwierdza/odrzuca rezerwacje, wydaje i przyjmuje auta |

## 2. Persony

### Persona 1 – Anna, klientka (34 lata, Kraków)
- **Sytuacja:** pracuje w biurze, auto wynajmuje 3–4 razy w roku na wyjazdy weekendowe i gdy jej samochód jest w serwisie.
- **Cel:** w 2–3 minuty, także wieczorem, sprawdzić, które auto jest wolne w danym terminie i ile zapłaci.
- **Frustracje:** dzwonienie w godzinach pracy wypożyczalni, „oddzwonimy, sprawdzimy dostępność”, niepewność ceny przy dłuższym najmie.
- **Co jej daje system:** oferta z filtrami i dostępnością w terminie, cena wyliczana od razu, status rezerwacji widoczny w aplikacji.

### Persona 2 – Marek, pracownik wypożyczalni (46 lat)
- **Sytuacja:** obsługuje klientów, przygotowuje auta, prowadzi zeszyt rezerwacji; średnio radzi sobie z komputerem.
- **Cel:** jedno miejsce, w którym widzi rezerwacje do potwierdzenia, auta do wydania i stan floty.
- **Frustracje:** podwójne rezerwacje, ręczne liczenie rabatów i opłat za spóźnienie, szukanie, które auto jest w trasie.
- **Co mu daje system:** blokada nakładających się rezerwacji, lista rezerwacji ze statusami, CRUD floty, automatyczne naliczanie cen.

## 3. Wymagania funkcjonalne – historyjki użytkownika

Kolejność zgodna z Product Backlogiem (Must na górze). Uzasadnienie podane dla kategorii **M** i **W**.

| ID | Historyjka | MoSCoW | SP | Sprint | Uzasadnienie |
|---|---|---|---|---|---|
| US-01 | Jako gość chcę założyć konto klienta, aby móc rezerwować samochody. | M | 3 | S1 | Bez konta nie da się przypisać rezerwacji do osoby. |
| US-02 | Jako użytkownik chcę zalogować się i wylogować, aby korzystać z funkcji mojej roli. | M | 3 | S1 | Rozdzielenie uprawnień klienta i pracownika jest warunkiem bezpieczeństwa (W4). |
| US-03 | Jako gość lub klient chcę przeglądać ofertę aut z filtrami (kategoria, skrzynia, cena), aby znaleźć auto dla siebie. | M | 5 | S2 | Bez oferty klient nie ma czego rezerwować. |
| US-08 | Jako pracownik chcę dodać samochód do floty, aby pojawił się w ofercie. | M | 3 | S2 | Bez zarządzania flotą oferta jest pusta (CRUD – W3). |
| US-04 | Jako klient chcę zobaczyć tylko auta wolne w wybranym terminie, aby nie trafiać na zajęte. | M | 5 | S2 | Rozwiązuje główny problem – podwójne rezerwacje i brak informacji o dostępności. |
| US-05 | Jako klient chcę zarezerwować auto na wybrany termin z automatycznie wyliczoną ceną, aby mieć pewność terminu i kosztu. | M | 8 | S2 | Główny cel aplikacji. |
| US-06 | Jako klient chcę widzieć listę moich rezerwacji ze statusem, aby wiedzieć, czy rezerwacja jest potwierdzona. | M | 2 | S2 | Klient musi znać stan swojej rezerwacji. |
| US-09 | Jako pracownik chcę edytować dane auta (cena, opis, parametry), aby oferta była aktualna. | M | 2 | S2 | Ceny i parametry się zmieniają (CRUD – W3). |
| US-07 | Jako klient chcę anulować rezerwację przed terminem odbioru, aby zwolnić auto, gdy zmienię plany. | M | 3 | S3 | Bez anulowania auta blokowałyby się w systemie. |
| US-10 | Jako pracownik chcę usunąć auto lub wycofać je z floty, aby nie było oferowane. | M | 3 | S3 | Domyka CRUD (W3) z zachowaniem historii rezerwacji. |
| US-11 | Jako pracownik chcę potwierdzać lub odrzucać rezerwacje, aby kontrolować, komu wydaję auto. | M | 5 | S3 | Wypożyczalnia musi zachować kontrolę nad najmem. |
| US-12 | Jako pracownik chcę oznaczyć wydanie auta i przyjąć jego zwrot, aby wiedzieć, które auta są w trasie. | S | 5 | S4 | |
| US-13 | Jako klient chcę otrzymać 10% rabatu przy najmie od 7 dni, aby taniej wynająć auto na dłużej. | S | 2 | S4 | |
| US-14 | Jako pracownik chcę oznaczyć auto jako „w serwisie”, aby czasowo wyłączyć je z oferty bez usuwania. | S | 3 | S4 | |
| US-15 | Jako klient chcę zobaczyć szczegóły auta (parametry, opis, cena), aby świadomie wybrać. | S | 2 | S4 | |
| US-16 | Jako twórca integracji chcę REST API z dokumentacją OpenAPI, aby korzystać z systemu bez interfejsu HTML. | S | 3 | S4 | |
| US-17 | Jako pracownik chcę widzieć statystyki (przychód, obłożenie, rezerwacje wg statusu), aby oceniać wyniki wypożyczalni. | C | 5 | S5 | |
| US-20 | Jako pracownik chcę, aby system naliczał opłatę za spóźniony zwrot (150% stawki za dobę), aby nie liczyć jej ręcznie. | C | 3 | S5 | |
| US-18 | Jako użytkownik chcę edytować swoje dane (imię, telefon), aby wypożyczalnia mogła się ze mną skontaktować. | C | 2 | S5 | |
| US-21 | Jako klient chcę poznać wycenę najmu przed złożeniem rezerwacji (API), aby porównać koszt różnych terminów. | C | 2 | S5 | |
| US-19 | Jako klient chcę sortować ofertę wg ceny lub marki, aby szybciej porównać auta. | C | 1 | S5 | |
| W-01 | Jako klient chcę zapłacić online kartą lub BLIK-iem. | W | – | – | Integracja z bramką płatności wymaga umowy i środowiska testowego operatora – poza zasięgiem semestru. |
| W-02 | Jako klient chcę dostawać e-mail/SMS o zmianie statusu rezerwacji. | W | – | – | Wymaga zewnętrznej usługi wysyłki i obsługi sekretów; status jest widoczny w aplikacji. |
| W-03 | Jako klient chcę natywnej aplikacji mobilnej. | W | – | – | Interfejs webowy jest responsywny; osobna aplikacja podwoiłaby zakres. |
| W-04 | Jako właściciel chcę obsługiwać kilka oddziałów z przekazywaniem aut. | W | – | – | Docelowy klient ma jeden oddział; zmieniłoby to model danych i logikę dostępności. |
| W-05 | Jako klient chcę wystawiać opinie o autach. | W | – | – | Nie rozwiązuje głównego problemu (rezerwacje i dostępność). |

**Podział nakładu (limity z wymagań):**

| Kategoria | Historyjki | SP | Udział | Limit |
|---|---|---|---|---|
| Must have (MVP) | 11 | 42 | 60% | ok. 60% |
| Should have | 5 | 15 | 21% | ok. 20% |
| Could have | 5 | 13 | 19% | ok. 20% |
| Won't have this time | 5 | – | – | min. 3 pozycje |
| **Razem** | **21 + 5 W** | **70** | | min. 15 historyjek |

**Rozłączne przypadki użycia realizujące główny cel (W1):** (1) przeglądanie oferty i dostępności – US-03, US-04; (2) rezerwacja i jej obsługa przez klienta – US-05, US-06, US-07; (3) zarządzanie flotą przez pracownika – US-08, US-09, US-10; (4) obsługa rezerwacji przez pracownika – US-11.

## 4. Kryteria akceptacji (Given / When / Then)

Kryteria są wymagane dla kategorii **M** i **S**. Dla kategorii **C** uzupełniamy je na Backlog Refinement przed wzięciem historyjki do sprintu. Te same kryteria są w kartach historyjek na Trello.

### Must have

**US-01 Rejestracja konta klienta**
- **Given** jestem na stronie rejestracji, **when** podam poprawne imię i nazwisko, e-mail, telefon i hasło (min. 8 znaków, litera i cyfra) dwa razy, **then** konto z rolą „Klient” zostaje utworzone i jestem zalogowany.
- **Given** e-mail jest już zarejestrowany, **when** wyślę formularz, **then** widzę przy polu e-mail komunikat „Ten adres e-mail jest już zarejestrowany.”.
- **Given** podam niepoprawne dane, **when** wyślę formularz, **then** przy każdym błędnym polu widzę komunikat po polsku, a wpisane dane (poza hasłem) zostają w formularzu.
- Hasło jest zapisane w bazie wyłącznie jako skrót bcrypt.

**US-02 Logowanie / wylogowanie, role**
- **Given** mam konto, **when** podam poprawny e-mail i hasło, **then** jestem zalogowany: klient trafia do oferty, pracownik do listy rezerwacji.
- **Given** podam błędne dane, **when** spróbuję się zalogować, **then** widzę „Nieprawidłowy e-mail lub hasło.” (bez informacji, które pole jest błędne).
- **Given** jestem zalogowany jako klient, **when** wejdę na adres panelu pracownika, **then** dostaję stronę „Brak dostępu” (HTTP 403).
- **Given** jestem zalogowany, **when** kliknę „Wyloguj”, **then** sesja jest usuwana.

**US-03 Oferta aut z filtrami**
- **Given** we flocie są auta dostępne, w serwisie i wycofane, **when** otwieram ofertę, **then** widzę tylko auta „Dostępne”.
- **Given** wybiorę kategorię, skrzynię i cenę maksymalną, **when** kliknę „Szukaj”, **then** lista zawiera tylko auta spełniające wszystkie warunki oraz ich liczbę.
- **Given** podam niepoprawną cenę (np. 0), **when** szukam, **then** widzę komunikat przy polu.

**US-08 Dodanie auta (pracownik)**
- **Given** jestem pracownikiem, **when** wypełnię formularz poprawnie, **then** auto pojawia się we flocie ze statusem „Dostępny” i w ofercie.
- **Given** numer rejestracyjny już istnieje, **when** zapisuję, **then** widzę komunikat przy polu rejestracji.
- **Given** rok < 1990 lub z przyszłości, liczba miejsc poza 2–9, cena ≤ 0, **when** zapisuję, **then** widzę komunikaty przy polach.

**US-04 Dostępność aut w terminie**
- **Given** auto ma rezerwację (oczekującą, potwierdzoną lub w trakcie) od 10 do 15 dnia, **when** szukam aut na 12–14, **then** to auto nie jest pokazane.
- **Given** ta sama rezerwacja, **when** szukam od 15 dnia, **then** auto jest pokazane (zwrot i odbiór tego samego dnia nie kolidują).
- **Given** rezerwacja została anulowana lub odrzucona, **when** szukam w jej terminie, **then** auto jest pokazane.
- **Given** podam tylko jedną datę lub datę zwrotu wcześniejszą niż odbioru, **when** szukam, **then** widzę komunikat błędu.

**US-05 Rezerwacja z wyliczeniem ceny**
- **Given** jestem zalogowany jako klient i auto jest wolne, **when** wybiorę poprawny termin i kliknę „Zarezerwuj”, **then** powstaje rezerwacja ze statusem „Oczekuje na potwierdzenie” i ceną = liczba dób × stawka (z rabatem wg US-13).
- **Given** data odbioru jest w przeszłości / data zwrotu nie jest późniejsza od odbioru / najem przekracza 30 dni / start jest dalej niż 365 dni, **when** rezerwuję, **then** widzę odpowiedni komunikat przy polu daty, a rezerwacja nie powstaje.
- **Given** auto jest już zarezerwowane w nakładającym się terminie, **when** rezerwuję, **then** widzę „Samochód jest już zarezerwowany w wybranym terminie…” (HTTP 409).
- **Given** nie jestem zalogowany, **when** chcę zarezerwować, **then** widzę odnośnik do logowania.

**US-06 Moje rezerwacje**
- **Given** mam rezerwacje, **when** otwieram „Moje rezerwacje”, **then** widzę numer, auto, termin, kwotę i status każdej z nich – i tylko swoje.

**US-09 Edycja auta**
- **Given** auto istnieje, **when** zmienię cenę i zapiszę, **then** nowa cena obowiązuje w nowych rezerwacjach, a wcześniejsze rezerwacje zachowują swoją cenę.

**US-07 Anulowanie rezerwacji przez klienta**
- **Given** moja rezerwacja jest oczekująca lub potwierdzona i termin odbioru jeszcze nie nastał, **when** kliknę „Anuluj” i potwierdzę, **then** status zmienia się na „Anulowana”, a auto znów jest dostępne w tym terminie.
- **Given** termin odbioru już nastał lub auto jest wydane, **when** próbuję anulować, **then** widzę „Tej rezerwacji nie można już anulować.”.
- **Given** rezerwacja należy do innego klienta, **when** próbuję ją anulować, **then** dostaję HTTP 403.

**US-10 Usunięcie / wycofanie auta**
- **Given** auto nie ma żadnych rezerwacji, **when** kliknę „Usuń” i potwierdzę, **then** auto znika z bazy.
- **Given** auto ma historię rezerwacji, **when** próbuję je usunąć, **then** widzę komunikat, by zmienić status na „Wycofany” – historia jest zachowana.

**US-11 Potwierdzanie / odrzucanie rezerwacji**
- **Given** rezerwacja oczekuje, **when** pracownik kliknie „Potwierdź” / „Odrzuć”, **then** status zmienia się na „Potwierdzona” / „Odrzucona”, a klient widzi go na swojej liście.
- **Given** rezerwacja ma inny status niż oczekująca, **when** pracownik próbuje ją potwierdzić, **then** widzi komunikat o niedozwolonej zmianie statusu.
- **Given** auto przeszło w międzyczasie do serwisu, **when** pracownik potwierdza, **then** operacja jest blokowana z komunikatem.

### Should have

**US-12 Wydanie i zwrot auta**
- **Given** rezerwacja jest potwierdzona i nadszedł dzień odbioru, **when** pracownik kliknie „Wydaj auto”, **then** status to „Wydana”, zapisana jest data wydania.
- **Given** jest przed dniem odbioru, **when** pracownik próbuje wydać auto, **then** widzi komunikat i status się nie zmienia.
- **Given** auto jest wydane, **when** pracownik kliknie „Przyjmij zwrot”, **then** status to „Zakończona”, zapisana jest data zwrotu.

**US-13 Rabat 10% od 7 dni**
- **Given** stawka 100 zł, **when** rezerwuję na 6 dób, **then** cena = 600,00 zł; **when** na 7 dób, **then** cena = 630,00 zł (−10%).

**US-14 Status „w serwisie”**
- **Given** auto ma status „W serwisie”, **when** klient przegląda ofertę lub wchodzi na adres auta, **then** auto nie jest widoczne ani dostępne do rezerwacji.
- **Given** auto wraca ze statusem „Dostępny”, **when** klient otwiera ofertę, **then** auto znów jest w niej widoczne.

**US-15 Szczegóły auta**
- **Given** auto jest w ofercie, **when** klikam „Szczegóły”, **then** widzę rok, kategorię, skrzynię, paliwo, liczbę miejsc, cenę za dobę, opis i informację o rabacie.

**US-16 REST API + OpenAPI**
- **Given** aplikacja działa, **when** otworzę `/docs`, **then** widzę dokumentację OpenAPI wszystkich endpointów `/api/v1`.
- **Given** wywołuję endpoint pracownika jako klient / bez logowania, **when** wysyłam żądanie, **then** dostaję 403 / 401 w JSON.
- **Given** wyślę niepoprawne dane, **when** wysyłam żądanie, **then** dostaję 422 z polskimi komunikatami przy polach.

## 5. Wymagania niefunkcjonalne

Każde wymaganie jest mierzalne i ma wskazany sposób weryfikacji. Sposób realizacji opisuje dokument architektury.

| ID | Obszar | Wymaganie (mierzalne) | MoSCoW | Weryfikacja |
|---|---|---|---|---|
| NFR-01 | Wydajność | Lista oferty z filtrami i sprawdzeniem dostępności ładuje się w < 2 s przy 1000 autach i 1000 rezerwacjach w bazie. | M | test integracyjny T-07 z pomiarem czasu |
| NFR-02 | Bezpieczeństwo | Hasła przechowywane wyłącznie jako skrót bcrypt; hasło min. 8 znaków, w tym litera i cyfra. | M | test jednostkowy + przegląd kodu (W10) |
| NFR-03 | Bezpieczeństwo | 100% endpointów pracownika zwraca 403 dla klienta i 401/przekierowanie do logowania dla gościa. | M | testy integracyjne autoryzacji |
| NFR-04 | Bezpieczeństwo | Brak sekretów w repozytorium: hasła do bazy i klucz sesji wyłącznie w zmiennych środowiskowych; formularze HTML chronione tokenem CSRF. | M | przegląd kodu, `.env.example` |
| NFR-05 | Niezawodność | Dane (konta, auta, rezerwacje) zachowują się po restarcie aplikacji i kontenera bazy – 0 utraconych rekordów. | M | test integracyjny „trwałość po restarcie” (W2) |
| NFR-06 | Użyteczność | Każde błędne pole formularza pokazuje komunikat po polsku przy tym polu; poprawne dane (poza hasłem) nie są czyszczone. | M | demonstracja błędnych danych (W5) |
| NFR-07 | Przenośność | Aplikacja uruchamia się na czystym środowisku jednym poleceniem `docker compose up` w < 3 min. | M | uruchomienie przez prowadzącego (W9) |
| NFR-08 | Jakość | Pokrycie testami logiki biznesowej (`app/domain`, `app/services`) ≥ 60%; CI blokuje PR z niższym pokryciem lub błędami lintera. | M | raport pokrycia w CI (W7) |
| NFR-09 | Dostępność / responsywność | Interfejs jest czytelny i w pełni obsługiwany przy szerokości ekranu od 360 px (telefon) do 1920 px. | S | test ręczny w trybie urządzenia mobilnego |

## 6. Diagram przypadków użycia

Diagram obejmuje wszystkie wymagania **Must have** (oraz najważniejsze Should, oznaczone `[S]`).

```mermaid
flowchart LR
    Gosc(("👤 Gość"))
    Klient(("👤 Klient"))
    Pracownik(("👤 Pracownik"))

    subgraph System["System – Wypożyczalnia Samochodów"]
        UC01(["Załóż konto<br/>US-01"])
        UC02(["Zaloguj / wyloguj<br/>US-02"])
        UC03(["Przeglądaj ofertę z filtrami<br/>US-03"])
        UC04(["Sprawdź dostępność w terminie<br/>US-04"])
        UC05(["Zarezerwuj auto z wyliczeniem ceny<br/>US-05"])
        UC06(["Przeglądaj moje rezerwacje<br/>US-06"])
        UC07(["Anuluj rezerwację<br/>US-07"])
        UC08(["Dodaj auto<br/>US-08"])
        UC09(["Edytuj auto<br/>US-09"])
        UC10(["Usuń / wycofaj auto<br/>US-10"])
        UC11(["Potwierdź / odrzuć rezerwację<br/>US-11"])
        UC12(["Wydaj auto / przyjmij zwrot [S]<br/>US-12"])
        UC15(["Zobacz szczegóły auta [S]<br/>US-15"])
    end

    Gosc --- UC01
    Gosc --- UC03
    Gosc --- UC15
    Klient --- UC02
    Klient --- UC03
    Klient --- UC04
    Klient --- UC05
    Klient --- UC06
    Klient --- UC07
    Pracownik --- UC02
    Pracownik --- UC08
    Pracownik --- UC09
    Pracownik --- UC10
    Pracownik --- UC11
    Pracownik --- UC12

    UC05 -. "«include»" .-> UC04
    UC05 -. "«include»" .-> UC02
    UC07 -. "«extend»" .-> UC06
```

**Opis relacji:** rezerwacja (US-05) zawsze obejmuje sprawdzenie dostępności (US-04) i wymaga zalogowania (US-02). Anulowanie (US-07) jest rozszerzeniem przeglądania własnych rezerwacji (US-06). Klient dziedziczy możliwości gościa (przeglądanie oferty).

## 7. Rejestr zmian priorytetów MoSCoW

Każda zmiana kategorii MoSCoW w trakcie projektu jest zapisywana z datą, sprintem i powodem. Przesunięcia historyjek między sprintami bez zmiany kategorii są odnotowane dla przejrzystości.

| Data | Sprint | Pozycja | Zmiana | Powód | Decyzja |
|---|---|---|---|---|---|
| 2026-12-10 | S0 | wszystkie | Ustalenie wstępnych kategorii (M 42 SP / S 15 / C 13, 5 × W) | Wstępny Product Backlog | Kamil (PO), akceptacja Konrad (interesariusz) |
| 2026-12-14 | S1 | US-03 | Sprint S1 → S2, **kategoria bez zmian (M)** | Sprint 1 skrócony do 5 dni; priorytetem jest bramka B2 (analiza i architektura) | Kamil (PO), Planning Sprintu 1 |
