# Áreas por cômodo: dados brutos

Transcrição, valor a valor, das áreas por cômodo lidas nas fontes da trilha D5 (DEC-0141: dados e scripts ficam aqui). Leitura e resultado: [relatório](<../../../Áreas por cômodo.md>) e as notas da pasta acima.

| Prefixo | Recorte | Nota |
|---|---|---|
| `social-*.csv` | habitação social e MCMV, 1ª rodada | [habitacao-social-e-mcmv.md](../habitacao-social-e-mcmv.md) |
| `social2-*.csv` | habitação social e MCMV, 2ª rodada | [habitacao-social-segunda-rodada.md](../habitacao-social-segunda-rodada.md) |
| `social3-*.csv` | habitação social e MCMV, 3ª rodada (Limeira) | [habitacao-social-terceira-rodada.md](../habitacao-social-terceira-rodada.md); Barcelos 2011 sem dado em [habitacao-social-terceira-rodada-barcelos.md](../habitacao-social-terceira-rodada-barcelos.md) |
| `apto-*.csv` | apartamentos de mercado, 1ª e 2ª rodadas | [apartamentos-de-mercado.md](../apartamentos-de-mercado.md), [apartamentos-urbanos-segunda-rodada.md](../apartamentos-urbanos-segunda-rodada.md) |
| `apto3-*.csv` | apartamentos urbanos de mercado, 3ª rodada (Natal; resumo de Vitória e João Pessoa) | [apartamentos-urbanos-terceira-rodada.md](../apartamentos-urbanos-terceira-rodada.md) |
| `casa-*.csv`, `nbr12721-*.csv` | casas de mercado e projeto-padrão R1-N | [casas-e-projetos-padrao.md](../casas-e-projetos-padrao.md) |
| `*-summary.csv` | estatísticas publicadas pelas fontes (média, desvio, faixa), fora do cálculo | as mesmas notas |

Colunas dos arquivos por planta: `source_id, unit_id, housing (casa | apartamento), standard (baixo | normal | alto | indefinido), city, year, room_label_original, room_type (ids do catálogo ou outro), area_m2, locator (página, tabela ou figura), reading (prim | sec | derivado)`. Dos resumos: `source_id, housing, standard, city, years, room_type, stat, value, locator, reading`. Todos em UTF-8 sem BOM, com ponto decimal.

O padrão e o tipo de cômodo vêm da fonte quando ela os declara; quando não, o mapeamento é do agente [X] e está explicado na nota. "Derivado" é área calculada pelo agente a partir das cotas, com a conta no `locator`.

Para refazer a estatística, da raiz do repositório, só com a biblioteca padrão:

```bash
python -I "docs/research/notes/Áreas por cômodo/estatistica.py"
```

O script lê todos os CSVs por planta, aplica as exclusões descritas no seu cabeçalho e grava `estatistica.csv` e `estatistica.md` na pasta acima. A semente do bootstrap é fixa e própria de cada recorte × tipo: a mesma entrada dá a mesma saída, e acrescentar uma fonte não muda o intervalo dos recortes em que ela não entra.

Teste de sensibilidade: `python -I "docs/research/notes/Áreas por cômodo/estatistica.py" <source_id> [...]` tira essas fontes, imprime o recorte "baixo · desde 2009" e não grava nada. O relatório usa `gabe-unicruz-2018` (Ibirubá) e `dezen-kempter-miranda-2018-entac` (Limeira).
