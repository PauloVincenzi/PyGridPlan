# Ventilação cruzada: potencial medido nas plantas geradas

Criado em: 2026-11-29 · Atualizado em: 2026-12-06 · Sessão: preparação da S12 (orquestradora), conferida e decidida na S12 · Status: medição exploratória; o responsável decidiu o critério na S12 (DECISOES.md)

## O que se mediu

Para cada cômodo com `window_need: required` (sala e quartos), quantos lados têm parede onde a lei permite janela: virada para a rua, ou com 1,50 m livres até a divisa (Código Civil, art. 1.301; mesma regra do gerador depois da calibração 2). Um cômodo com janela possível em **2 fachadas** tem potencial de ventilação cruzada **direta**. Fachadas **opostas** costumam ventilar melhor que **adjacentes** (nota da D1, `implantacao_conforto.md`, seção 2).

Não se mediu o caminho pelas portas (janela → porta → janela), porque o M1 ainda não tem portas (M4), nem a direção do vento, porque o pedido ainda não tem cidade.

Script e dados: [raw-data/](raw-data/) (`cross_ventilation.py`, `calibration-2.jsonl`, `s08-calibration.jsonl`).

**Conferência (S12, 2026-12-06):** o script foi executado de novo sobre `out/calibration-2/` e `out/calibration/` (as 16 plantas da S08), com o código da `main` `2eae499`. As duas saídas têm conteúdo idêntico ao dos arquivos guardados (que só diferem por começar com a marca BOM do UTF-8), e os totais da tabela abaixo foram recalculados a partir deles.

## Resultado

| Pedido | S08 (16 plantas conferidas) | Calibração 2 (20 plantas aprovadas) | Opostas (calibração 2) |
|---|---|---|---|
| 1 quarto | — | 8 de 8 | 5 |
| Programa básico | 11 de 12 | 10 de 12 | 0 |
| 3 quartos | 10 de 16 | 9 de 16 | 1 |
| Casa grande | 8 de 16 | 7 de 16 | 0 |
| Lote pequeno | 5 de 12 | 3 de 12 | 0 |
| **Os 4 pedidos comparáveis** | **34 de 56 (61 %)** | **29 de 56 (52 %)** | 1 |

Por tipo, na calibração 2: sala 13 de 20 (2 opostas), quartos 24 de 44 (4 opostas).

**A casa inteira** tem janela possível em 3 ou 4 fachadas em todas as plantas. O **potencial** para a exigência do MCMV (Portaria 725/2023: "escoamento de ar entre pelo menos duas fachadas diferentes, opostas ou adjacentes", para a edificação unifamiliar) existe em todas, no nível da casa. A conferência real depende de janelas e portas, que são do M4.

## Leitura

- **Fato:** a calibração 2 reduziu o potencial de 61 % para 52 % nos pedidos comparáveis. As plantas não são as mesmas, então isso é efeito do conjunto de mudanças, não de uma regra isolada.
- **Hipótese (não testada):** com a janela antes de tudo (DEC-0146), banheiros e lavabos passaram a ocupar cantos e fachadas que antes ficavam com quartos e sala. Para testar: contar quem ocupa os cantos nos dois conjuntos.
- **Limite geométrico (fato de geometria):** um bloco retangular tem 4 cantos, então no máximo 4 cômodos têm 2 fachadas adjacentes. Os demais só ganham ventilação cruzada direta atravessando a casa de um lado ao outro (fachadas opostas), o que exige casa estreita. Com 4 ou mais cômodos que pedem janela, mais os molhados que agora também a pedem, os cantos não bastam. Formas L e comprida (M1.3) aumentam os cantos e as casas de uma só fileira.
- **Consequência para a decisão:** um critério de ventilação cruzada aplicado antes do M1.3 só redistribuiria os 4 cantos entre quartos e banheiros, em disputa direta com a regra da janela. Depois da E1 ele passa a ter forma para trabalhar.

## Perguntas em aberto (na mensagem da orquestradora de 2026-11-29)

Respondidas pelo responsável na S12 (DECISOES.md): as quatro recomendações abaixo foram aceitas, e a trilha de vento e zona bioclimática por cidade fica para o M4. A pergunta 5 não teve resposta registrada.

1. Exigência ou critério (recomendação: critério; exigência só num perfil MCMV).
2. Que cômodos contam (recomendação: sala e quartos).
3. Quando entra (recomendação: informação no relatório e medição na E0; critério na E1).
4. Trilha de dados de vento e zona bioclimática por cidade (recomendação: sim, sem pressa).
5. Preferências específicas do responsável.
