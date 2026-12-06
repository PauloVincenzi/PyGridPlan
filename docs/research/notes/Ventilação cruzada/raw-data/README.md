# Ventilação cruzada: dados brutos

Medição exploratória do potencial de ventilação cruzada direta (DEC-0141: dados e scripts de experimentos ficam aqui). Leitura e resultado: [../medicao-do-potencial.md](../medicao-do-potencial.md).

| Arquivo | O que é |
|---|---|
| `cross_ventilation.py` | script: para cada planta, os lados de sala e quartos com parede onde a lei permite janela (`window_sides`) e as fachadas da casa inteira |
| `calibration-2.jsonl` | saída sobre as 20 plantas da calibração 2 (`out/calibration-2/`, 5 pedidos) |
| `s08-calibration.jsonl` | saída sobre as 16 plantas conferidas na S08 (`out/calibration/`, iguais às congeladas em `tests/fixtures/plans/s08-calibration/`) |

Cada linha é um cômodo com `window_need: required` (`two_facades`, `opposite`) ou, com `room: null`, a casa inteira (`house_facades`).

Para repetir, da raiz do repositório, com o ambiente do projeto:

```bash
PYTHONPATH=src python "docs/research/notes/Ventilação cruzada/raw-data/cross_ventilation.py" out/calibration-2 > calibration-2.jsonl
```

As plantas de `out/` não vão para o git. As da S08 estão versionadas: o script rodado sobre `tests/fixtures/plans/s08-calibration/` repete `s08-calibration.jsonl`. As da calibração 2 se refazem com `python -m pygridplan generate` sobre os 5 pedidos de `tests/fixtures/requests/` (semente 0, 9 lotes). Conferido na S12: as novas execuções repetem o conteúdo dos dois arquivos; os guardados só diferem por começar com a marca BOM do UTF-8.
