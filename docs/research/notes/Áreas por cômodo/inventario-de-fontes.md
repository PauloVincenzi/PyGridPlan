# Áreas por cômodo: inventário de fontes (passo 1 da trilha D5)

Criado em: 2026-11-29 · Atualizado em: 2026-12-06 · Sessão: preparação da S12 (orquestradora) · Status: **inventário**, primeiro passo do processo de `data/README.md`. Nenhum valor foi lido nem promovido. Na S12, o responsável decidiu que a área de um cômodo é preferência de quem usa o programa, e o agente propôs esta trilha como D5 (DECISOES.md); o método abaixo espera aprovação.

> **Atualização (2026-12-06, S13).** O método proposto no fim desta nota foi aprovado (DEC-0187), com duas mudanças registradas no relatório: o padrão baixo foi dividido em era MCMV e antes de 2009, e o intervalo de confiança, por bootstrap por planta, é calculado para o P10 e a mediana (a média e o desvio padrão entram sem intervalo). A pesquisa está no [relatório da D5](<../../Áreas por cômodo.md>).

## Por que esta trilha

Na conferência da calibração 2, o responsável disse que o tamanho de um cômodo (a sala de 7,7 m² do lote pequeno) é preferência de quem usa o programa. O papel das trilhas D é coletar dados para essa escolha: **mínimo, média e faixa de área por cômodo**, por renda (padrão) e por função, com **intervalo de confiança** e atenção especial ao **mínimo**.

Hoje o catálogo tem, por tipo, um mínimo com fonte (norma, MCMV ou município) e uma área de conforto (quase sempre `logsdon-2019`). Não tem distribuição, nem recorte por renda, nem medida de incerteza.

## O que já existe no projeto

- **D1, categoria 2:** os projetos-padrão da NBR 12721 (R1-B 58,64 m², R1-N 106,4 m², R1-A 224,8 m²) dão a **área total** e a **lista de cômodos** por padrão, via IBAPE. Não dão área por cômodo. O R1-N está incompleto na fonte lida.
- **D2:** mínimos pelo mobiliário (base do M1.2), não estatística de mercado.

## Fontes candidatas (só resultados de busca; nenhuma aberta)

Classificação pelo que prometem. Todas precisam ser abertas e conferidas na pesquisa.

| Fonte | O que pode dar | Escopo | Utilidade provável |
|---|---|---|---|
| Brandão, "Plan types and morphological aspects of apartments in the context of Brazilian real estate supply", *Ambiente Construído* ([PDF](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3441/1855/11807)) | banco de ~3.000 plantas de lançamentos de 1995 a 2000 em mais de 50 cidades; classifica tipologias pela frequência | apartamentos, mercado | alta para frequência de tipologia; área por cômodo não confirmada |
| Mercado paulistano 2000 a 2008, *Ambiente Construído* ([PDF](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/7413/5486/30455)) | áreas úteis médias de lançamentos | apartamentos, SP | média; recorte por cômodo a confirmar |
| Silva, dissertação, UFPA, 2024 ([PDF](https://www.ppgec.propesp.ufpa.br/ARQUIVOS/dissertacoes/2024/LUANNE%20TORRES%20SILVA.pdf)) | regressão (MQO) entre área dos apartamentos e fatores socioeconômicos e urbanos em Belém, 2005 a 2017 | apartamentos, Belém | **método** para "área por renda" |
| Apartamentos de 2 e 3 quartos em Belém, 2000 a 2020 ([PDF](https://www.bdm.ufpa.br/bitstreams/ab96df7b-9789-4022-a8af-b50fbb7ed7d6/download)) | média da área dos setores | apartamentos, Belém | média por setor (social, íntimo, serviço) |
| Dissertação da UFC, 2014 ([PDF](https://repositorio.ufc.br/ri/bitstream/riufc/25103/1/2014_dis_bboliveira.pdf)) | área útil e perímetro dos ambientes, compacidade | Ceará | possível área por ambiente |
| Conjuntos da região metropolitana de Porto Alegre, *Ambiente Construído* ([PDF](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755)) | 374 unidades em 12 conjuntos; dormitórios de 5 a 6 m² | habitação social | **mínimo praticado** (cauda inferior) |
| Análise das exigências de área do MCMV, LNEC ([PDF](https://repositorio.lnec.pt/bitstream/123456789/1003015/1/Cn04%20-%20An%c3%a1lise%20das%20exig%c3%aancias%20de%20%c3%a1rea%20aplic%c3%a1veis%20%c3%a0s%20habita%c3%a7%c3%b5es%20do%20programa%20MCMV.pdf)) | planta de referência com áreas por cômodo (sala ≈ 9,9 m², casal ≈ 7,7 m², segundo quarto ≈ 7,2 m², cozinha ≈ 5,7 m², pelo resumo da busca) | MCMV | ponto de referência do padrão baixo |
| Geometria mínima dos cômodos do MCMV em Aracaju, *Projetar* (UFRN) ([PDF](https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277)) | sala, dormitórios, cozinha e banheiro, renda até R$ 1.800; cita Elvan Silva (1982) | MCMV | mínimo funcional |
| Área mínima em HIS, *Topos* (Unesp) ([PDF](https://revista.fct.unesp.br/index.php/topos/article/download/2187/1993/6378)) | crítica das normas de área mínima | HIS | contexto |
| TCC do IF Sertão PE sobre o R1-N em BIM ([PDF](https://releia.ifsertaope.edu.br/jspui/bitstream/123456789/1684/1/TCC%20-%20C%c3%81LCULO%20DOS%20COEFICIENTES%20DE%20%c3%81REA%20EQUIVALENTE%20DA%20NBR%2012721%20COM%20USO%20DA%20METODOLOGIA%20BIM.pdf)) | figura com a área de cada ambiente do projeto-padrão R1-N | NBR 12721 | **área por cômodo do padrão normal**; completaria a lacuna da D1 |
| Lançamentos do MCMV em São Paulo ([notícia](https://jcconcursos.com.br/noticia/brasil/minha-casa-minha-vida-em-sp-imoveis-estao-cada-vez-menores-indica-estudo-107697)) | área útil média de 40,9 m² (2018) para 35,6 m² (2022) | MCMV, SP | tendência; secundária |
| CubiCasa5K ([artigo](https://arxiv.org/abs/1904.01920), [dados](https://zenodo.org/records/2613548)) | 5.000 plantas anotadas em polígonos, quase todas finlandesas | estrangeiro | área por tipo calculável; **não é Brasil**, serve só de comparação e para o M7 |
| RPLAN (citado em levantamentos de conjuntos de plantas, ex. [ModRes](https://arxiv.org/pdf/2610.17178)) | ~80.000 plantas residenciais asiáticas, por pixel | estrangeiro | idem; licença a conferir |

## Lacunas já visíveis

- **Casa térrea** quase não aparece: as fontes de mercado são de apartamentos. A trilha precisa procurar casas (MCMV casa, loteamentos, catálogos de projetos prontos) e declarar o viés se ficar só com apartamentos.
- **Renda:** só o MCMV (faixas) e a NBR 12721 (padrões) ligam área a renda de forma explícita. O resto liga por preço ou por região.
- **Estatística:** nenhuma fonte encontrada publica desvio padrão ou intervalo por cômodo. Se houver amostra de plantas (Brandão, UFC, POA), o intervalo é calculado na trilha (percentis com bootstrap), com o método registrado.
- **Censo e POF (IBGE)** contam cômodos e dormitórios por domicílio e renda, não área. Servem para o **programa típico** por renda, não para a área.

## Proposta de método (para o responsável aprovar no início da trilha)

1. Tipos e recortes: os tipos do catálogo × padrão (baixo, normal, alto, alinhados à NBR 12721 e às faixas do MCMV) × casa ou apartamento.
2. Por recorte, guardar `n`, mínimo observado, P10, **média** e desvio padrão, mediana, P90 e máximo, com a fonte de cada amostra. Intervalo de confiança da média (ou da mediana, se a distribuição for assimétrica) e do P10, o "mínimo praticado", que pede atenção maior; os dois por bootstrap, com o método registrado.
3. O mínimo **normativo** (catálogo atual) continua separado do **praticado**. O praticado nunca vira piso: é referência e preferência (DEC-0108).
4. Saída prevista: um arquivo de `data/` com essas faixas, lido pelo pedido para propor alvos de área por padrão, só depois de aprovado.
