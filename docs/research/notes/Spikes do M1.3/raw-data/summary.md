## Linha de base (gerador de hoje, K = 4)

| Pedido | Total (s) | 1ª alternativa (s) | Notas |
|---|---|---|---|
| large-house | 257.2 | 57.7 | 0.9293, 0.9081, 0.9381, 0.9262 |
| three-bedroom | 205.3 | 48.4 | 0.9653, 0.9417, 0.9369, 0.9236 |

## S1

| Pedido | Configuração | Situação | Tentativa | Total (s) | Resoluções | Nota | Orientada | Sem compactness | Forma | Caixa (m) | Interiores | Sem janela | Prolongada 2 fach. | Sala e quartos 2 fach. | Inválida |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| large-house | comprido-6x6 | ok | todas, 1.5 | 63.0 | FEA 61.3 OPT 1.62 | 0.925 | 0.925 | 0.9134 | comprido | 8.25 x 15.15 | — | — | 4/8 | 2/4 | — |
| three-bedroom | comprido-6x6 | ok | todas, 1.5 | 57.1 | OPT 55.26 OPT 1.78 | 0.9653 | 0.9653 | 0.9599 | comprido | 6.65 x 12.85 | — | — | 3/6 | 2/4 | — |
| large-house | comprido-4x8 | ok | todas, 1.5 | 58.8 | FEA 56.4 OPT 2.38 | 0.8904 | 0.8904 | 0.8736 | comprido | 8.55 x 14.05 | jantar | — | 3/8 | 2/4 | — |
| three-bedroom | comprido-4x8 | ok | todas, 1.5 | 47.3 | OPT 43.27 OPT 3.97 | 0.9615 | 0.9615 | 0.9555 | comprido | 6.65 x 12.45 | — | — | 3/6 | 2/4 | — |
| large-house | largo-6x6 | ok | todas, 1.5 | 64.6 | FEA 61.45 OPT 3.14 | 0.9007 | 0.9007 | 0.8854 | largo | 11.65 x 10.05 | jantar | — | 3/8 | 1/4 | — |
| three-bedroom | largo-6x6 | ok | todas, 1.5 | 53.7 | FEA 53.65 OPT 0.04 | 0.934 | 0.934 | 0.9238 | largo | 8.95 x 7.75 | — | — | 3/6 | 2/4 | — |

## S2

| Pedido | Configuração | Situação | Tentativa | Total (s) | Resoluções | Nota | Orientada | Sem compactness | Forma | Caixa (m) | Interiores | Sem janela | Prolongada 2 fach. | Sala e quartos 2 fach. | Inválida |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| large-house | L-fixo-6x6 | ok | todas, 1.5 | 71.8 | FEA 67.21 OPT 4.46 | 0.9182 | 0.9182 | 0.9212 | L | 11.85 x 12.05 | — | — | 4/8 | 2/4 | — |
| three-bedroom | L-fixo-6x6 | ok | todas, 1.5 | 51.2 | FEA 49.46 OPT 1.72 | 0.9302 | 0.9302 | 0.9419 | L | 8.95 x 10.45 | — | — | 4/6 | 2/4 | — |
| large-house | livre2-6x6 | ok | todas, 1.5 | 73.0 | FEA 65.26 OPT 7.73 | 0.8563 | 0.8563 | 0.855 | L | 11.05 x 13.15 | jantar | — | 3/8 | 3/4 | — |
| three-bedroom | livre2-6x6 | ok | todas, 1.5 | 56.1 | FEA 54.03 OPT 2.07 | 0.9481 | 0.9481 | 0.9555 | L | 6.25 x 15.35 | — | — | 4/6 | 3/4 | — |
| large-house | L-canto-6x6 | ok | todas, 1.5 | 63.5 | FEA 59.84 OPT 3.57 | 0.8691 | 0.8691 | 0.8644 | L | 10.45 x 12.75 | — | — | 4/8 | 1/4 | — |
| three-bedroom | L-canto-6x6 | ok | todas, 1.5 | 54.5 | FEA 52.36 OPT 2.11 | 0.9481 | 0.9481 | 0.9555 | L | 6.25 x 15.35 | — | — | 4/6 | 3/4 | — |

## S3

| Pedido | Configuração | Situação | Tentativa | Total (s) | Resoluções | Nota | Orientada | Sem compactness | Forma | Caixa (m) | Interiores | Sem janela | Prolongada 2 fach. | Sala e quartos 2 fach. | Inválida |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| large-house | U-8x8 | ok | todas, 1.5 | 68.6 | FEA 64.75 OPT 3.72 | 0.8923 | 0.8923 | 0.8969 | U | 11.95 x 11.35 | — | — | 5/8 | 2/4 | — |
| three-bedroom | U-8x8 | ok | todas, 1.5 | 54.2 | FEA 52.22 OPT 1.91 | 0.9265 | 0.9265 | 0.9307 | U | 8.65 x 10.95 | — | — | 5/6 | 3/4 | — |
| large-house | U-raso-8x8 | ok | todas, 1.5 | 64.3 | FEA 62.3 OPT 1.92 | 0.8622 | 0.8622 | 0.8644 | U | 11.95 x 10.95 | — | — | 4/8 | 3/4 | — |
| three-bedroom | U-raso-8x8 | ok | todas, 1.5 | 55.4 | FEA 53.02 OPT 2.35 | 0.9386 | 0.9386 | 0.9449 | U | 8.15 x 11.25 | — | — | 5/6 | 3/4 | — |

## S5 — plantas salvas

| Conjunto | Pedido | Formas | Com cômodo interior | Cômodos interiores | Sem janela possível | Prolongada 2 fach. | Sala e quartos 2 fach. |
|---|---|---|---|---|---|---|---|
| calibration-2 | basic-program | comprido 4 | 1/4 | closet | 0 | 14/20 | 10/12 |
| calibration-2 | large-house | largo 1, comprido 1, quase quadrada 2 | 2/4 | closet, jantar | 0 | 13/32 | 7/16 |
| calibration-2 | one-bedroom | comprido 4 | 0/4 | — | 0 | 9/12 | 8/8 |
| calibration-2 | small-lot | comprido 4 | 0/4 | — | 0 | 7/16 | 3/12 |
| calibration-2 | three-bedroom | comprido 2, quase quadrada 2 | 0/4 | — | 0 | 13/24 | 9/16 |
| s08-calibration | basic-program | comprido 4 | 2/4 | banheiro, banheiro | 2 | 15/20 | 11/12 |
| s08-calibration | large-house | largo 3, quase quadrada 1 | 4/4 | banheiro, banho_suite, banheiro, escritorio, banheiro, jantar, banheiro, banho_suite, jantar | 7 | 15/32 | 8/16 |
| s08-calibration | small-lot | comprido 4 | 0/4 | — | 2 | 7/16 | 5/12 |
| s08-calibration | three-bedroom | comprido 2, quase quadrada 2 | 1/4 | banheiro, banho_suite | 2 | 15/24 | 10/16 |

## S5 — quem ocupa os 4 cantos da caixa (hipótese da DEC-0180), nos 4 pedidos dos dois conjuntos

| Conjunto | Plantas | Sala e quartos | Banheiro e lavabo | Outros |
|---|---|---|---|---|
| calibration-2 | 16 | 35 | 6 | cozinha 11, lavanderia 5, closet 5, escritorio 2 |
| s08-calibration | 16 | 38 | 5 | cozinha 9, lavanderia 7, escritorio 3, closet 1, sala_jantar 1 |

## Ventilação cruzada por forma (cômodos com janela possível em 2 fachadas)

Protótipos: semente 0, plantas distintas (configurações que deram a mesma planta contam uma vez).

| Origem | Forma | Plantas | Prolongada | Opostas | Sala e quartos | Opostas |
|---|---|---|---|---|---|---|
| calibration-2 | comprido | 15 | 39/68 (57%) | 6 | 27/44 (61%) | 6 |
| calibration-2 | largo | 1 | 4/8 (50%) | 0 | 2/4 (50%) | 0 |
| calibration-2 | quase quadrada | 4 | 13/28 (46%) | 0 | 8/16 (50%) | 0 |
| s08-calibration | comprido | 10 | 29/48 (60%) | 2 | 20/32 (62%) | 2 |
| s08-calibration | largo | 3 | 11/24 (46%) | 0 | 6/12 (50%) | 0 |
| s08-calibration | quase quadrada | 3 | 12/20 (60%) | 0 | 8/12 (67%) | 0 |
| spikes (large-house) | L | 3 | 11/24 (46%) | 1 | 6/12 (50%) | 1 |
| spikes (large-house) | U | 2 | 9/16 (56%) | 5 | 5/8 (62%) | 2 |
| spikes (large-house) | comprido | 2 | 7/16 (44%) | 0 | 4/8 (50%) | 0 |
| spikes (large-house) | largo | 1 | 3/8 (38%) | 0 | 1/4 (25%) | 0 |
| spikes (three-bedroom) | L | 2 | 8/12 (67%) | 2 | 5/8 (62%) | 2 |
| spikes (three-bedroom) | U | 2 | 10/12 (83%) | 5 | 6/8 (75%) | 2 |
| spikes (three-bedroom) | comprido | 2 | 6/12 (50%) | 2 | 4/8 (50%) | 2 |
| spikes (three-bedroom) | largo | 1 | 3/6 (50%) | 0 | 2/4 (50%) | 0 |

## Mínimo proposto para um aviso: sala e ao menos um quarto com janela possível em 2 fachadas

Protótipos: semente 0, plantas distintas.

| Origem | Grupo | Plantas que cumprem |
|---|---|---|
| calibration-2 | basic-program | 4/4 |
| calibration-2 | large-house | 2/4 |
| calibration-2 | one-bedroom | 4/4 |
| calibration-2 | small-lot | 0/4 |
| calibration-2 | three-bedroom | 3/4 |
| s08-calibration | basic-program | 4/4 |
| s08-calibration | large-house | 3/4 |
| s08-calibration | small-lot | 1/4 |
| s08-calibration | three-bedroom | 4/4 |
| protótipos, semente 0 | large-house, L | 2/3 |
| protótipos, semente 0 | large-house, U | 2/2 |
| protótipos, semente 0 | large-house, comprido | 1/2 |
| protótipos, semente 0 | large-house, largo | 0/1 |
| protótipos, semente 0 | three-bedroom, L | 1/2 |
| protótipos, semente 0 | three-bedroom, U | 2/2 |
| protótipos, semente 0 | three-bedroom, comprido | 2/2 |
| protótipos, semente 0 | three-bedroom, largo | 0/1 |

## S6 — sonda de 2 lotes contra o orçamento completo (9 lotes)

Notas orientadas, como o gerador entregaria.

| Pedido | Configuração | Sonda: nota | Completo: nota | Sonda (s) | Completo (s) |
|---|---|---|---|---|---|
| large-house | comprido-6x6 | 0.8502 | 0.925 | 12.9 | 63.0 |
| three-bedroom | comprido-6x6 | 0.9523 | 0.9653 | 9.7 | 57.1 |
| large-house | comprido-4x8 | 0.871 | 0.8904 | 13.2 | 58.8 |
| three-bedroom | comprido-4x8 | 0.9561 | 0.9615 | 10.0 | 47.3 |
| large-house | largo-6x6 | 0.8919 | 0.9007 | 11.1 | 64.6 |
| three-bedroom | largo-6x6 | timeout | 0.934 | 15.4 | 53.7 |
| large-house | L-fixo-6x6 | 0.8472 | 0.9182 | 12.2 | 71.8 |
| three-bedroom | L-fixo-6x6 | 0.8784 | 0.9302 | 10.9 | 51.2 |
| large-house | livre2-6x6 | 0.7897 | 0.8563 | 11.8 | 73.0 |
| three-bedroom | livre2-6x6 | 0.8525 | 0.9481 | 10.5 | 56.1 |
| large-house | L-canto-6x6 | 0.7935 | 0.8691 | 10.4 | 63.5 |
| three-bedroom | L-canto-6x6 | 0.9194 | 0.9481 | 11.1 | 54.5 |
| large-house | U-8x8 | 0.8246 | 0.8923 | 11.2 | 68.6 |
| three-bedroom | U-8x8 | 0.7421 | 0.9265 | 10.1 | 54.2 |

- large-house: 7 pares; Spearman 0.61; diferença média 0.055; melhor pela sonda largo-6x6, pelo completo comprido-6x6; a sonda descartaria pelo limiar de 0,10: livre2-6x6 (0.102 abaixo na sonda, 0.069 no completo)
- three-bedroom: 6 pares; Spearman 0.84; diferença média 0.063; melhor pela sonda comprido-4x8, pelo completo comprido-6x6; a sonda descartaria pelo limiar de 0,10: livre2-6x6 (0.104 abaixo na sonda, 0.017 no completo), U-8x8 (0.214 abaixo na sonda, 0.039 no completo)

## Ruído de semente (S1 e S2): sementes 0, 1 e 2, orçamento completo, notas orientadas

| Pedido | Configuração | Notas (s0, s1, s2) | Média | Tempo médio (s) | Sem janela | Formas |
|---|---|---|---|---|---|---|
| large-house | L-fixo-6x6 | 0.9182, 0.9205, 0.8748 | 0.904 | 66.4 | 0 | L |
| large-house | comprido-4x8 | 0.8904, 0.9349, 0.9423 | 0.923 | 61.2 | 0 | comprido |
| large-house | comprido-6x6 | 0.925, 0.8783, 0.9225 | 0.909 | 66.1 | 0 | comprido |
| large-house | livre2-6x6 | 0.8563, 0.8967, 0.8764 | 0.876 | 67.2 | 0 | L, U |
| three-bedroom | L-fixo-6x6 | 0.9302, 0.9481, 0.9302 | 0.936 | 52.2 | 0 | L |
| three-bedroom | comprido-4x8 | 0.9615, 0.9615, 0.9615 | 0.962 | 41.2 | 0 | comprido |
| three-bedroom | comprido-6x6 | 0.9653, 0.9653, 0.9653 | 0.965 | 51.9 | 0 | comprido |
| three-bedroom | livre2-6x6 | 0.9481, 0.9481, 0.9481 | 0.948 | 56.8 | 0 | L |

## S4 — implantação (tempo até o ótimo por esquema)

| Grade (mm) | Configuração | Família | Esquema | Situação | 1ª solução (s) | Melhor achada (s) | Prova (s) | Objetivo | Assinatura |
|---|---|---|---|---|---|---|---|---|---|
| 100 | rep | largo | 1 | OPTIMAL | 0.179 | 1.665 | 5.258 | 7.2298 | edicula_left, oficina_right, piscina_back |
| 100 | rep | largo | 2 | OPTIMAL | 0.161 | 1.279 | 6.479 | 7.2298 | edicula_right, oficina_left, piscina_back |
| 100 | rep | largo | 3 | OPTIMAL | 0.275 | 2.487 | 13.37 | 7.147 | edicula_left, oficina_left, piscina_back |
| 100 | rep | largo | 4 | OPTIMAL | 0.169 | 1.758 | 9.128 | 7.147 | edicula_right, oficina_right, piscina_back |
| 100 | rep | comprido | 1 | OPTIMAL | 0.161 | 2.626 | 10.598 | 7.3265 | edicula_right, oficina_right, piscina_right |
| 100 | rep | comprido | 2 | OPTIMAL | 0.174 | 1.452 | 10.551 | 7.3265 | edicula_left, oficina_left, piscina_left |
| 100 | rep | comprido | 3 | OPTIMAL | 0.172 | 0.775 | 12.805 | 7.3098 | edicula_right, oficina_right, piscina_right, piscina_back |
| 100 | rep | comprido | 4 | OPTIMAL | 0.19 | 3.53 | 10.7 | 7.3098 | edicula_left, oficina_left, piscina_left, piscina_back |
| 500 | rep | largo | 1 | OPTIMAL | 0.161 | 0.408 | 1.099 | 6.9728 | edicula_left, oficina_right, piscina_back |
| 500 | rep | largo | 2 | OPTIMAL | 0.157 | 0.306 | 1.194 | 6.9728 | edicula_right, oficina_left, piscina_back |
| 500 | rep | largo | 3 | OPTIMAL | 0.159 | 0.275 | 2.11 | 6.8772 | edicula_left, oficina_left, piscina_back |
| 500 | rep | largo | 4 | OPTIMAL | 0.194 | 0.453 | 1.742 | 6.8772 | edicula_right, oficina_right, piscina_back |
| 500 | rep | comprido | 1 | OPTIMAL | 0.152 | 0.445 | 5.24 | 7.2601 | edicula_right, oficina_right, piscina_right, piscina_back |
| 500 | rep | comprido | 2 | OPTIMAL | 0.153 | 0.531 | 4.949 | 7.2601 | edicula_left, oficina_left, piscina_left, piscina_back |
| 500 | rep | comprido | 3 | OPTIMAL | 0.148 | 0.495 | 5.36 | 7.2601 | edicula_right, oficina_right, piscina_right |
| 500 | rep | comprido | 4 | OPTIMAL | 0.154 | 0.73 | 4.91 | 7.2601 | edicula_left, oficina_left, piscina_left |
| 100 | padrao | largo | 1 | OPTIMAL | 0.155 | 0.499 | 0.522 | 7.2298 | edicula_left, oficina_right, piscina_back |
| 100 | padrao | largo | 2 | OPTIMAL | 0.135 | 0.474 | 0.489 | 7.2298 | edicula_right, oficina_left, piscina_back |
| 100 | padrao | largo | 3 | OPTIMAL | 0.131 | 0.378 | 0.43 | 7.147 | edicula_left, oficina_left, piscina_back |
| 100 | padrao | largo | 4 | OPTIMAL | 0.195 | 0.746 | 0.757 | 7.147 | edicula_right, oficina_right, piscina_back |
| 100 | padrao | comprido | 1 | OPTIMAL | 0.136 | 0.805 | 1.422 | 7.3265 | edicula_left, oficina_left, piscina_left |
| 100 | padrao | comprido | 2 | OPTIMAL | 0.142 | 1.982 | 2.173 | 7.3265 | edicula_right, oficina_right, piscina_right |
| 100 | padrao | comprido | 3 | OPTIMAL | 0.218 | 1.266 | 3.547 | 7.3098 | edicula_right, oficina_right, piscina_right, piscina_back |
| 100 | padrao | comprido | 4 | OPTIMAL | 0.135 | 0.732 | 1.736 | 7.3098 | edicula_left, oficina_left, piscina_left, piscina_back |
