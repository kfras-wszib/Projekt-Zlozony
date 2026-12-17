# ADR-004: Sesja w podpisanym cookie zamiast JWT; ochrona CSRF formularzy

- **Status:** propozycja (zatwierdzenie przez review PR) · **Data:** <uzupełnić po zatwierdzeniu> · **Autorzy:** Szymon Kijanka, Maciej Drechny, Jakub Czapik

## Kontekst
Wymagane jest logowanie i co najmniej 2 role (W4) oraz brak sekretów w repozytorium (W10).
Głównym klientem jest przeglądarka (HTML), dodatkowo REST API.

## Decyzja
- Po zalogowaniu identyfikator użytkownika trafia do **sesji Starlette** (cookie podpisane
  `SECRET_KEY`, `HttpOnly`, `SameSite=Lax`, ważność 8 h, opcjonalnie `Secure`).
- Role: `CUSTOMER` i `EMPLOYEE` w kolumnie `users.role`; sprawdzanie w zależnościach FastAPI.
- Każdy formularz HTML zawiera **token CSRF** przechowywany w sesji.
- Hasła hashowane bcryptem (cost 12); `SECRET_KEY` tylko ze zmiennej środowiskowej
  (gdy brak – losowy klucz przy starcie).

## Rozważane alternatywy
| Alternatywa | Dlaczego odrzucona |
|---|---|
| JWT w `Authorization: Bearer` | Wymaga JavaScriptu do dołączania nagłówka w każdym żądaniu z przeglądarki; trudne unieważnienie (wylogowanie). |
| JWT w cookie | Podobna ochrona jak sesja, a więcej kodu (odświeżanie tokenów). |
| OAuth2 / logowanie przez Google | Wymaga rejestracji aplikacji i sekretów klienta – poza zakresem. |

## Konsekwencje
- (+) Jeden mechanizm dla HTML i API; wylogowanie = wyczyszczenie sesji.
- (+) `SameSite=Lax` + token CSRF chronią przed atakami CSRF.
- (−) Zmiana `SECRET_KEY` unieważnia wszystkie sesje (akceptowalne).
- (−) Klienci API spoza przeglądarki muszą przechowywać cookie.
