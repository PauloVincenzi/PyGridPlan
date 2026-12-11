# Medições do oráculo de encaixe (tarefa 4 do M1.2)

Criado em: 2026-12-10 · Origem: scratchpad da conversa do branch `feat/m1-2-furniture-sizing`; os scripts foram copiados com uma só mudança: em vez de caminhos absolutos do scratchpad, recebem argumentos e carregam o oráculo de `src/`. Máquina: i5-1335U, Windows 11, OR-Tools 9.15.6755. As medições rodaram em 2026-12-09 e 2026-12-10.

Sustentam três afirmações do plano ([docs/plans/m1-2-furniture-sizing.md](../../../../../../plans/m1-2-furniture-sizing.md)) e do design 7.2:

1. `PASSAGES = 2` basta: nenhum ponto tem "não cabe" com k = 2 e "cabe" com k = 4.
2. O oráculo `fits` é monótono (um cômodo maior que um que cabe também cabe) e todo "cabe" passa no verificador independente (`reachable`, `arrangement_errors`).
3. Contra uma força bruta independente do CP-SAT, o oráculo não tem falso negativo no `quarto_solteiro`.

O oráculo medido é o de `src/pygridplan/validation/furniture.py` (commits `e5da582` e `ae04283`). O corpo de `fits` e `reachable` é idêntico ao da cópia do scratchpad (`pass_r1.py`) com que os números foram obtidos; mudaram depois só o cabeçalho (imports e comentários) e o código da escada e do cache, que as medições não usam.

## Scripts

Todos rodam da raiz do repositório, com `PYTHONPATH=src` e o Python do venv do projeto. `P` abaixo é a pasta onde ficam os `.json` de saída (não versionados: 100 a 150 KB cada, regeneráveis).

| Script | O que mede |
|---|---|
| `sweep.py` | Um conjunto de mobiliário nos 4 perfis (nbr, mcmv, ergonomico, folgado), na grade de 100 mm com w ≤ d e a faixa do grupo do conjunto. Por ponto grava o desfecho de `fits` (`cabe`, `inviavel`, `largura`, `orcamento`), o tempo de parede e os erros do verificador (que roda fora do tempo medido). O 1.º argumento é `PASSAGES` (k). |
| `report.py` | Lê os `.json` de k = 2 e de k = 4 e conta: (a) pontos não-monótonos, (b) "cabe" reprovados no verificador, (c) pontos com None em k = 2 e "cabe" em k = 4 (e o inverso), (d) tempo por conjunto. |
| `recheck.py` | Refaz com k = 4 e orçamento de 120 s os pontos em que a referência k = 4 esgotou o orçamento de 1 s. |
| `brute_spec.py` | Força bruta independente do CP-SAT para o `quarto_solteiro`: posições em múltiplos de 50 mm, todos os giros, regras 1–5, 7 e 9 reescritas à parte, alcance pelo `reachable`. |
| `crosscheck.py` | Percorre a escada do oráculo no solteiro (passo 50, w de 1500 a 2600) e confere cada largura com `brute_spec.py`: em (w, hmin − 50) a força bruta não pode achar arranjo (senão é falso negativo); em (w, hmin) deve achar. |

### Comandos

```bash
# 1. varredura (10 conjuntos × 2 valores de k); ~1 h no total, k = 2 um conjunto por vez, k = 4 pode ir em paralelo
for set in quarto_casal quarto_duplo quarto_solteiro sala_estar sala_jantar copa cozinha banheiro lavabo lavanderia; do
  PYTHONPATH=src python "<esta pasta>/sweep.py" 2 $set P/c2_$set.json
  PYTHONPATH=src python "<esta pasta>/sweep.py" 4 $set P/r1k4_$set.json
done
# 2. contagens (a)–(d)
python "<esta pasta>/report.py" P/c2 P/r1k4 > report.log
# 3. os pontos em que k = 4 esgotou o orçamento, de novo com 120 s (no relatório: 20 pontos, até ~107 s cada)
PYTHONPATH=src python "<esta pasta>/recheck.py" P/c2 P/r1k4 > recheck.log
# 4. força bruta no solteiro (dezenas de minutos; usa 10 processos)
PYTHONPATH=src python "<esta pasta>/crosscheck.py" nbr mcmv ergonomico folgado > crosscheck.log
```

Os números da tabela de tempo de k = 2 vêm de uma rodada **sem concorrência** (um conjunto por vez); as chamadas com k = 4 rodaram 10 processos em paralelo e valem só como ordem de grandeza.

## Resultados

Logs versionados: `report.log` (saída do `report.py` nos `.json` de k = 2 e k = 4, com 19 124 chamadas por k), `recheck.log` (os 20 pontos refeitos) e `crosscheck.log` (força bruta no solteiro, mcmv e nbr com a escada; ergonomico e folgado só com o veredito). Os `.json` não foram versionados.

### Critérios (19 124 chamadas por valor de k, 10 conjuntos × 4 perfis)

- (a) Não-monótonos: **0** nos 10 conjuntos.
- (b) Verificador: os 12 549 "cabe" passam em `reachable` e em `arrangement_errors`, **0** reprovados.
- (c) k = 4 como referência: **0** pontos com None em k = 2 e "cabe" em k = 4, e 0 no sentido contrário. A k = 4 esgotou o orçamento de 1,0 s em 20 pontos, todos inviáveis em k = 2; refeitos com k = 4 e 120 s (`recheck.log`), todos deram INFEASIBLE (de 1,7 a 93 s de tempo determinístico). Logo k = 2 basta, e k não subiu.

| Conjunto | pontos | cabe | inviável | largura | k = 2 média | k = 2 máx | k = 4 média | k = 4 máx |
|---|---|---|---|---|---|---|---|---|
| quarto_casal | 1292 | 260 | 1032 | 0 | 30,6 ms | 446 ms | 304 ms | 26,5 s |
| quarto_duplo | 1292 | 485 | 807 | 0 | 68,3 ms | 407 ms | 478 ms | 38,3 s |
| quarto_solteiro | 1292 | 994 | 298 | 0 | 50,7 ms | 171 ms | 345 ms | 8,9 s |
| sala_estar | 2444 | 1292 | 0 | 1152 | 29,2 ms | 250 ms | 149 ms | 6,6 s |
| sala_jantar | 2444 | 1292 | 0 | 1152 | 30,9 ms | 230 ms | 143 ms | 5,4 s |
| copa | 2444 | 1720 | 724 | 0 | 39,9 ms | 142 ms | 176 ms | 4,6 s |
| cozinha | 2444 | 2280 | 59 | 105 | 44,4 ms | 188 ms | 188 ms | 5,5 s |
| banheiro | 1824 | 1103 | 223 | 498 | 23,0 ms | 128 ms | 195 ms | 4,9 s |
| lavabo | 1824 | 1590 | 234 | 0 | 22,7 ms | 113 ms | 178 ms | 4,7 s |
| lavanderia | 1824 | 1533 | 291 | 0 | 25,3 ms | 74 ms | 196 ms | 4,3 s |
| **total** | 19 124 | 12 549 | 3668 | 2907 | **35,3 ms** | 446 ms | 214 ms | 38,3 s |

"largura": None antes do solver, pela largura mínima do conjunto. Em k = 2 nenhuma chamada esgotou o orçamento.

### Força bruta no solteiro

Escada do oráculo no `quarto_solteiro` (passo de 50 mm, 23 larguras de 1500 a 2600) contra `brute_spec.py`: **0 falsos negativos** nos quatro perfis, e a força bruta acha arranjo em toda fronteira (hmin). No mcmv a escada dá hmin = 2450 de w = 2200 a 2350 e hmin = 2200 em w = 2450, os pontos que antes davam falso negativo.

### Calibração de k e da simetria (varredura de 3876 pontos)

| Variante | cabe | inviável | orçamento | média | mediana | p95 | p99 | máx |
|---|---|---|---|---|---|---|---|---|
| k = 2, com simetria (commit) | 1739 | 2137 | 0 | 48,5 ms | 49,9 ms | 107 ms | 154 ms | 417 ms |
| k = 2, sem simetria | 1739 | 2137 | 0 | 52,4 ms | 50,2 ms | 111 ms | 176 ms | 1629 ms |
| tarefa 3 (933f373, sem alcance) | 1768 | 2108 | — | 20 ms | — | 43 ms | 61 ms | 91 ms |

Os desfechos com e sem simetria são idênticos nos 3876 pontos; sem o modelo de alcance (tarefa 3) há 29 "cabe" a mais, porque ele não confere o alcance. Os números desta tabela vêm de `sweep_json.py`/`sweep2.py` e do oráculo da tarefa 3 (`t3_oracle.py`), que **não** foram versionados (veja abaixo); estão aqui como foram registrados em `task-4-report.md` (seção 11.3).

## O que não foi versionado

- Os `.json` de saída (`c2_*.json`, `r1k4_*.json`, `r1k2_*.json`): 100 a 150 KB cada, regeneráveis com os comandos acima (~1 h).
- Variantes do oráculo (`pass_sym.py`, `pass_nosym.py`, `pass_r1.py`, `t3_oracle.py`, `old_oracle.py`, `targeted_only.py`): o resultado que cada uma deu está nas tabelas acima ou no relatório da tarefa 4. São **históricas**: `pass_r1.py` é o oráculo atual (por isso os scripts carregam o de `src/`); `pass_nosym.py` é o oráculo sem a quebra de simetria; `t3_oracle.py` é o da tarefa 3 (commit `933f373`); `old_oracle.py` e `targeted_only.py` são os do laço de cortes, que saiu.
- Os scripts de diagnóstico que levaram ao modelo de passagens (`fn_*.py`, `anchor_probe.py`, `diag*.py`, `brute.py`, `crosscheck_mod.py`, `sweep2.py`, `sweep_json.py` e outros): sustentam decisões intermediárias, já superadas pelo modelo de passagens. `crosscheck_mod.py` é a versão em série do `crosscheck.py` (a mesma conferência).
