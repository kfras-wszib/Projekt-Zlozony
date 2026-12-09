# Dokumentacja Scrum

| Plik | Zawartość |
|---|---|
| [product-backlog.md](product-backlog.md) | Backlog startowy z MoSCoW, SP i planem sprintów |
| [plan-sprintow.md](plan-sprintow.md) | Cele sprintów, bramki, rozbicie na zadania, harmonogram wydarzeń |
| [podzial-pracy.md](podzial-pracy.md) | Właściciele obszarów kodu, przepływ GitHub Flow, kolejność PR |
| [definition-of-done.md](definition-of-done.md) | Wspólna Definition of Done |
| [zmiany-rol.md](zmiany-rol.md) | Role Scrum i rejestr ich zmian |
| [konfiguracja-github.md](konfiguracja-github.md) | Ochrona gałęzi i CI na GitHubie, organizacja tablicy Trello |
| [szablony/](szablony/) | Planning, Daily, Review, Retrospektywa |

## Struktura dokumentacji sprintów (tworzona na bieżąco)

```
docs/scrum/
  velocity.csv              # sprint,zaplanowane_sp,ukonczone_sp
  sprinty/sprint-N/
    planning.md             # z szablonu
    daily.md                # eksport wpisów
    review.md               # z szablonu
    retro.md                # z szablonu
    backlog.json / .png      # eksport (JSON) lub zrzut tablicy Trello na koniec sprintu
    burndown.csv            # data,pozostale_sp (uzupełniane codziennie)
    burndown.png            # python scripts/burndown.py docs/scrum/sprinty/sprint-N
```

Wykresy: `pip install matplotlib`, potem
`python scripts/burndown.py docs/scrum/sprinty/sprint-2` (burndown) i
`python scripts/velocity.py docs/scrum/velocity.csv` (velocity).
