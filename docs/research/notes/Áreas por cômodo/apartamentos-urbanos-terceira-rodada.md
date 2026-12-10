Criado em: 2026-12-10 · Trilha D5, terceira rodada · Status: nota de pesquisa (sem promoção para data/)

# Áreas por cômodo em apartamentos urbanos de mercado (Brasil), terceira rodada

Complementa `apartamentos-de-mercado.md` (primeira rodada) e `apartamentos-urbanos-segunda-rodada.md` (segunda rodada), sem repetir o que elas já registraram. Rótulos: **[A]** acadêmico, **[P]** prática ou mercado, **[X]** inferência ou cálculo do agente. Leitura: **prim.** = tabela aberta e lida na imagem da página renderizada; **sec.** = via outra obra; **derivado** = cálculo do agente. Trechos de busca não são dado e não entram em CSV.

Resultado em uma linha: o "anexo 12" de Lapetina (2007) **não** está publicado em lugar aberto. Achado principal da rodada: a dissertação de **Macedo (2018, UFRN)**, com a área útil por ambiente de **15 plantas de 2 dormitórios** do mercado de Natal (2005–2015), destinadas ao "público de renda média", em tabela impressa. Isso leva o estrato "apartamento · mercado · urbano" de 4 para **19 plantas**, com 2 fontes independentes com n ≥ 3 (Macedo e Mendonça). Achei também duas estatísticas-resumo: médias por cômodo de Vitória-ES (Kapitzky et al., 2019) e mínimo e máximo da cozinha em 240 apartamentos de João Pessoa (Costa et al., 2012).

## Arquivos de dados brutos (`raw-data/`)

| Arquivo | Fonte | Conteúdo | Linhas de dado | Leitura |
|---|---|---|---|---|
| `apto3-macedo2018-ufrn.csv` | Macedo (2018), dissertação PPGAU-UFRN | 15 apartamentos de 2 dormitórios, Natal-RN, 2005–2015, padrão `normal` (mapeado [X] de "público de renda média") | 117 | prim. (imagem da tabela de dados do Gráfico 5, p. 138, PDF p. 140) |
| `apto3-summary.csv` | Kapitzky, Muniz e Cunha (2019), SBQP; Costa et al. (2012), IFPB | médias por cômodo (Vitória-ES); mín., máx. e n da cozinha (João Pessoa-PB) | 13 | prim. (imagem da Tabela 2; texto) e 1 linha derivada (n) |

## 1. O "anexo 12" de Lapetina (2007) está publicado em algum lugar aberto?

### Takeaway
Não. A página do registro na Biblioteca Digital da USP lista um arquivo só, `publico/Binder1.pdf` (o PDF já lido na segunda rodada). As buscas não acharam artigo posterior de Lapetina ou de Boueri com as tabelas de área por cômodo dos 20 apartamentos. Fica registrado como lacuna; só a autora teria os arquivos, e o projeto não vai escrever para ela.

### Cited Findings
- [A] prim. · A página `pt-br.html` do registro `tde-23112010-150053` tem um único link de arquivo: `/teses/disponiveis/16/16132/tde-23112010-150053/publico/Binder1.pdf`. Não há anexo, planilha, ZIP nem segundo PDF. — [registro USP](https://teses.usp.br/teses/disponiveis/16/16132/tde-23112010-150053/pt-br.html)
- [A] · Duas buscas (autoria Lapetina e Boueri com "avaliação dimensional", "área útil", "dormitórios"; e Lapetina com SBQP, ENTAC, revistas) devolveram só a própria dissertação, a tese de 2012 (já lida, sem área por cômodo) e trabalhos de outros autores. Nenhum artigo de Lapetina com as tabelas apareceu. — [dissertação](https://teses.usp.br/teses/disponiveis/16/16132/tde-23112010-150053/publico/Binder1.pdf); [tese 2012](https://teses.usp.br/teses/disponiveis/16/16138/tde-15052013-141949/publico/tese_claudiamarialavieri_original.pdf)

### Inferences
- [X] Não verifiquei os índices completos de Pós FAU-USP, Gestão & Tecnologia de Projetos e Ambiente Construído título a título; a conclusão vem de duas buscas na web e da página do registro. A chance de as tabelas estarem num artigo não indexado existe, mas é baixa: a própria dissertação diz que as tabelas completas ficaram "nos arquivos digitais" (segunda rodada).

### Gaps
- Anexo 12 (tabelas completas de 19 apartamentos de São Paulo, 2000–2005): não publicado em lugar aberto achado.

## 2. Que fontes abertas dão área por cômodo de apartamentos reais de mercado em outras capitais?

### Takeaway
Uma fonte com tabela por planta, de boa qualidade: **Macedo (2018, UFRN)**, 15 plantas de Natal. Uma dissertação de Curitiba (**Vianna, USP**, 115 fichas de plantas de 1943–2004) traz plantas publicitárias com cotas, mas **sem área impressa por cômodo**; serviria só para áreas derivadas, e ficou fora desta rodada curta. As demais fontes abertas lidas não têm área por cômodo.

### Cited Findings
- [A] prim. · **Macedo, Priscila Ferreira de (2018).** *"Apertamento": um estudo sobre dimensionamento e funcionalidade na produção imobiliária de habitações mínimas verticais em Natal (RN)*. Dissertação, PPGAU-UFRN, abril de 2018; orientadora Ruth Maria da Costa Ataíde. O PDF (188 páginas, 9,75 MB) baixa pela API do DSpace; a página do acervo devolve HTTP 403 a clientes automáticos. — [PDF (API DSpace)](https://repositorio.ufrn.br/server/api/core/bitstreams/1555dfa9-11e8-487c-9f4d-f4b331c59df6/content); [handle](https://repositorio.ufrn.br/handle/123456789/25100)
- [A] prim. · **Amostra:** as cinco maiores construtoras de Natal; 28 empreendimentos de 2 dormitórios com 45 a 60 m², entre 2005 e 2015; 16 deles com planta de venda obtida (sites e folders), dois com a mesma planta, logo **15 plantas** (I a XV). Bairros: Candelária, Capim Macio, Neópolis, Pitimbu, Ponta Negra, Lagoa Nova e Tirol (p. 133–135). — mesmo PDF
- [A] prim. · **Medição:** "As áreas úteis desses ambientes (Gráfico 5) foram obtidas através da medição direta nas plantas, através das poligonais fechadas dos ambientes"; cozinha e área de serviço medidas separadas, mesmo conjugadas; estar e jantar como um ambiente só (p. 137). As plantas foram redesenhadas em AutoCAD (p. 136). — mesmo PDF
- [A] prim. · **Programa:** todas têm sala de estar/jantar, cozinha conjugada à área de serviço, banheiro social, quarto e suíte de casal com banheiro, "com exceção da planta IX que não possui suíte". Varanda só em I, III, IV, VI, VII, VIII, X a XV; só escritório em II; varanda e escritório em V; nenhum dos dois em IX (p. 137). — mesmo PDF
- [A] prim. · **Gráfico 5, "Área útil das unidades por ambiente" (p. 138, PDF p. 140)**: a tabela de dados embaixo do gráfico dá, para cada planta, a área de serviço, cozinha, WC suíte, WC social, suíte, quarto 01, varanda e/ou escritório e sala de estar/jantar. Faixas: sala 10,72–15,24; suíte 8,09–14,10; quarto 01 7,16–14,33; cozinha 3,26–5,74; WC 2,15–3,83; área de serviço 1,10–2,42 m². Os valores foram lidos na imagem renderizada a 200 dpi e batem com o texto extraído. — mesmo PDF
- [A] prim. · **Conferência [X]:** a soma das oito colunas de cada planta fica 0,00 a 3,81 m² abaixo da área útil do Quadro 22 (p. 140, PDF p. 142); por exemplo, I: 47,19 contra 49,55. A diferença é compatível com circulação e hall, que o Gráfico 5 não lista. Na planta XV, a soma é igual à área útil (48,38) e a área de serviço é 0,00; a fonte não explica isso. Pode ser que a área de serviço esteja dentro da cozinha [X]. — mesmo PDF
- [A] prim. · **Padrão declarado:** "Ainda que este estudo não defina a classe social dos proprietários dos empreendimentos, sabe-se, pelo padrão construtivo das construtoras responsáveis, que as unidades se destinam ao público de renda média" (p. 175, PDF p. 177). Os bairros ficam, com exceção de Tirol, na Região Administrativa Sul, a de maiores rendimentos médios da cidade (p. 134). — mesmo PDF
- [A] prim. · **Vianna, Fabiano Borba.** *Estudo e evolução do projeto de plantas de apartamentos de Curitiba: 1943-2004*, dissertação FAU-USP (410 páginas, 22 MB). Fichas "P.x-y" com nome do edifício, endereço, autor, construtora, "área informada" (área total) e ano, mais a planta publicitária com cotas em centímetros. Exemplo: P.4-17, Sun Garden Residence, 1997, 3 quartos, 119,22 a 153,83 m² (PDF p. 347). **Não há área impressa por cômodo.** — [registro](https://www.teses.usp.br/teses/disponiveis/16/16138/tde-18062012-134608/pt-br.html); [PDF](https://www.teses.usp.br/teses/disponiveis/16/16138/tde-18062012-134608/publico/dissertacao_fabiano_borba.pdf)
- [A] prim. · **Vespucci e Saboya (2020)**, *Ambiente Construído* 20(2):305–322, 55 plantas de 2 e 3 dormitórios de Florianópolis (1954–2008). Usa sintaxe espacial (HH, isovistas) e percentuais por setor; **não** tem área por cômodo. — [artigo HTML](https://seer.ufrgs.br/index.php/ambienteconstruido/article/view/91222/56957)
- [A] prim. · **Soares (2017, MDU-UFPE)**, *Habitação multifamiliar como prática crítica; São Paulo, 2005-2016*: tabelas só de contagem de edifícios publicados em revistas; nenhuma área por cômodo. — [PDF](https://repositorio.ufpe.br/bitstream/123456789/42891/1/DISSERTA%c3%87%c3%83O%20Isabella%20Fernanda%20Alves%20Soares.pdf)
- [A] prim. · **Pane et al. (2019, SBQP)**, *Microapartamentos em empreendimentos imobiliários contemporâneos*: dois studios de São Paulo (VN Nova Higienópolis, 10 m²; MOOV Estação Brás, 19 m²), só com área total na busca por "m²" no texto (sem leitura das figuras). — [PDF](https://eventos.antac.org.br/index.php/sbqp/article/download/3140/2593/9378)
- [A] prim. · **Hayashida (2022, TFG FAU-USP)**: APO com questionário sobre duas plantas de 61 e 62 m²; nenhuma tabela de área por cômodo no texto. **Ribeiro (TFG FAU-USP, "Arranjos")**: projeto de graduação com estudos de caso de edifícios de autor; não é fonte de área praticada. — repositório BDTA da USP (as URLs completas não foram registradas na leitura; nota corrigida na revisão)

### Inferences
- [X] **Mapeamento dos rótulos de Macedo:** "Suíte" é o quarto da suíte de casal sem o banheiro (o WC suíte está em outra coluna), por isso entra como `quarto`; "Quarto 01" entra como `quarto_solteiro`. Na planta IX (sem suíte), segui a regra do projeto: o maior quarto (Quarto 01, 8,12) virou `quarto` e o outro (8,09) `quarto_solteiro`, com a nota no locator. Na planta XIII, o "Quarto 01" (14,33) é maior que a "Suíte" (8,21); mantive os rótulos da fonte e registrei a anomalia no locator.
- [X] "Varanda e/ou escritório": entra como `varanda` nas 12 plantas só com varanda, como `escritorio` na II e como `outro` na V (varanda e escritório num valor só; a fonte não diz se é soma).
- [X] **Zeros fora do CSV:** IX sem WC suíte e sem varanda ou escritório; XV com área de serviço 0,00. Zero quer dizer cômodo ausente, não área, por isso não entra.
- [X] O ano ficou `2005-2015`, o recorte da fonte; ela não dá o ano de cada empreendimento.
- [X] As 15 plantas são **todas de 2 dormitórios, selecionadas entre 45 e 60 m²**; a área construída vai de 48,98 a 71,19 m² (a XIV passa de 70 m² pelo formato radial; ver abaixo). O estrato fica enviesado para o apartamento compacto de 2 quartos. Os percentis da sala, da cozinha e dos quartos vão refletir esse produto, não o apartamento de mercado em geral.
- [X] Vianna (Curitiba, 115 fichas) é a melhor candidata para uma rodada com áreas **derivadas** de cotas. A planta lida (P.4-17) tem cotas legíveis de quase todos os cômodos, mas muitos não são retangulares, e o padrão é alto (100 a 380 m²). O custo é alto e o estrato é outro.

### Gaps
- Não achei fonte aberta com tabela de área por cômodo de várias plantas para Curitiba, Porto Alegre, Florianópolis, Belo Horizonte, Rio de Janeiro, Recife, Salvador, Fortaleza (urbana), Goiânia, Brasília ou Belém. As buscas desta rodada curta foram poucas (7 buscas na web); a ausência não prova que essas fontes não existam.

## 3. Para cada planta: cidade, ano, dormitórios e padrão

### Takeaway
Todas as 15 plantas novas são de Natal-RN, lançadas entre 2005 e 2015 (sem ano por planta), com 2 dormitórios (14 com suíte e 1 sem, a IX), padrão `normal` mapeado pelo agente [X] a partir de "público de renda média" (a fonte acrescenta que o estudo "não define a classe social").

### Cited Findings
- [A] prim. · Área útil por planta (Quadro 22, p. 140, PDF p. 142), em m²: I 49,55; II 48,06; III 46,98; IV 48,29; V 47,60; VI 45,97; VII 43,33; VIII 49,45; IX 44,28; X 48,89; XI 47,82; XII 48,17; XIII 49,52; XIV 58,34; XV 48,38. A área construída varia de 48,98 a 71,19 m²; a XIV passa de 70 m² pelo formato radial (p. 140). — [Macedo 2018](https://repositorio.ufrn.br/server/api/core/bitstreams/1555dfa9-11e8-487c-9f4d-f4b331c59df6/content)
- [A] prim. · A autora diz que as áreas, fora suítes e salas, seguem "quase que rigorosamente os limites mínimos definidos na legislação municipal", e que algumas cozinhas (VI, VIII, XI, XIII) ficam abaixo dos 4 m² do Código de Obras de Natal e alguns quartos (I, IV, VI, VII, X, XI) abaixo dos 8 m² (p. 138 e 141). — mesmo PDF

### Inferences
- [X] O padrão `normal` é mapeamento do agente: a fonte diz "público de renda média" e que o estudo "não define a classe social". Ela não dá preço nem faixa de MCMV. (Corrigido na revisão independente; a versão anterior desta nota dizia que o padrão vinha declarado.)

### Gaps
- Ano de lançamento e nome de cada empreendimento: não publicados (os números I a XV não são ligados a nomes no texto).

## 4. Há estatísticas publicadas de área por cômodo sobre uma amostra?

### Takeaway
Duas, ambas pequenas em escopo: (a) médias por cômodo do apartamento de 2 quartos com suíte em Jardim Camburi, Vitória-ES (2011–2016), sobre parte de 96 apartamentos de até 70 m²; (b) mínimo (2,87 m²) e máximo (25,70 m²) da cozinha em 241 cozinhas de 240 apartamentos de João Pessoa (2006–2011). As duas foram para `apto3-summary.csv`.

### Cited Findings
- [A] prim. · **Kapitzky, Muniz e Cunha (2019)**, *Habitação mínima contemporânea: análise de parâmetros ergonômicos*, VI SBQP, Uberlândia, p. 320–332, DOI 10.14393/sbqp19031. **Tabela 2 (p. 325–326, PDF p. 6–7)**, coluna "Tipologia apartamento 2 quartos com suíte. De acordo com pesquisa de Muniz; Loureiro; Kapitzky (2017)", em m²: sala de estar 13,94; varanda 6,09; área de serviço 2,48; cozinha 6,03; quarto 7,9; quarto casal 10,62; banheiro suíte 2,88; banheiro social 2,81; área total 52,75. O texto chama esses valores de "dimensões de área média útil encontradas durante a pesquisa". **Conferência [X]:** as oito médias somam 52,75, igual ao total. — [PDF](https://eventos.antac.org.br/index.php/sbqp/article/download/3139/2592/9376)
- [A] prim. · Amostra (p. 327–328): 96 apartamentos de até 70 m² construídos nos últimos cinco anos por 17 construtoras em 29 edifícios de Jardim Camburi, com plantas publicitárias tiradas dos sites; a tipologia de 2 quartos com suíte é 67,7% do total. A planta escolhida para a análise ergonômica tem 52,84 m² úteis, diferente do total da Tabela 2 (52,75). Por isso [X] a Tabela 2 parece ser de médias, não da planta escolhida. — mesmo PDF
- [A] prim. · **Costa, Sá, Silva, Oliveira e Meira (2012)**, *Tipologia de apartamentos: uma análise dos cômodos na cidade de João Pessoa*, Revista Principia (IFPB) n. 21, p. 87–101. Amostra de 240 empreendimentos de 2006 a 2011, com plantas digitalizadas em AutoCAD. "O menor valor de área encontrada para as cozinhas foi de 2,87m², enquanto que o maior valor foi de 25,70m²" (p. 99); 241 cozinhas porque um apartamento tem cozinha auxiliar (p. 98). A Figura 18 mostra médias das áreas úteis do setor de serviço por ano, só em gráfico, e não foi transcrita. — [PDF](https://periodicos.ifpb.edu.br/index.php/principia/article/download/151/121)

### Inferences
- [X] Kapitzky: o n da média não é declarado. Registrei n = 65 como `derivado` (67,7% × 96 = 65,0). O padrão ficou `indefinido`: a fonte não declara renda nem preço.
- [X] Costa et al.: a amostra mistura flats e home services, bairros de classe baixa e média e apartamentos de "padrão médio alto a padrão elevado". Por isso o padrão ficou `indefinido`. Mínimo e máximo de uma amostra tão heterogênea servem só como limites, não como faixa típica.

### Gaps
- Nenhuma das duas fontes publica percentis nem desvio-padrão por cômodo.

## Fontes

| Fonte | URL | Rótulo | Leitura | O que deu |
|---|---|---|---|---|
| Registro USP de Lapetina (2007) | https://teses.usp.br/teses/disponiveis/16/16132/tde-23112010-150053/pt-br.html | [A] | prim. (HTML) | só `Binder1.pdf`; sem anexo 12 |
| Macedo (2018), UFRN | https://repositorio.ufrn.br/server/api/core/bitstreams/1555dfa9-11e8-487c-9f4d-f4b331c59df6/content | [A] | prim. (imagem p. 138) | 15 plantas, 117 linhas no CSV |
| Kapitzky, Muniz e Cunha (2019), SBQP | https://eventos.antac.org.br/index.php/sbqp/article/download/3139/2592/9376 | [A] | prim. (imagem da Tabela 2) | 9 médias + n derivado no summary |
| Costa et al. (2012), IFPB | https://periodicos.ifpb.edu.br/index.php/principia/article/download/151/121 | [A] | prim. (texto) | cozinha mín., máx. e n no summary |
| Vianna, USP (Curitiba 1943–2004) | https://www.teses.usp.br/teses/disponiveis/16/16138/tde-18062012-134608/publico/dissertacao_fabiano_borba.pdf | [A] | prim. (imagem de uma ficha) | plantas com cotas, sem área por cômodo; candidata a derivação |
| Vespucci e Saboya (2020) | https://seer.ufrgs.br/index.php/ambienteconstruido/article/view/91222/56957 | [A] | prim. (HTML) | sem área por cômodo |
| Soares (2017), UFPE | https://repositorio.ufpe.br/bitstream/123456789/42891/1/DISSERTA%c3%87%c3%83O%20Isabella%20Fernanda%20Alves%20Soares.pdf | [A] | prim. (texto) | sem área por cômodo |
| Pane et al. (2019), SBQP | https://eventos.antac.org.br/index.php/sbqp/article/download/3140/2593/9378 | [A] | prim. (texto) | 2 studios, só área total |
| Hayashida (2022), TFG USP | repositório BDTA/USP (URL completa não registrada) | [A] | prim. (texto) | APO de 2 plantas; sem tabela por cômodo |
| Ribeiro, TFG USP "Arranjos" | repositório BDTA/USP (URL completa não registrada) | [A] | prim. (sumário) | projeto de graduação; não é fonte de área praticada |

## Contagem por tipo

CSV por unidade desta rodada (`apto3-macedo2018-ufrn.csv`), todas as linhas com `standard = normal`, Natal-RN, 15 unidades:

| room_type | normal | baixo | alto | indefinido |
|---|---|---|---|---|
| sala | 15 | 0 | 0 | 0 |
| quarto | 15 | 0 | 0 | 0 |
| quarto_solteiro | 15 | 0 | 0 | 0 |
| cozinha | 15 | 0 | 0 | 0 |
| banheiro | 29 (15 social + 14 suíte) | 0 | 0 | 0 |
| lavanderia | 14 | 0 | 0 | 0 |
| varanda | 12 | 0 | 0 | 0 |
| escritorio | 1 | 0 | 0 | 0 |
| outro | 1 (varanda e escritório) | 0 | 0 | 0 |
| **total** | **117** | 0 | 0 | 0 |

[X] Somadas às rodadas anteriores (Mendonça 2015, 3 aptos; Lapetina 2007, 1 apto), o estrato "apartamento · mercado · urbano" passa a ter **19 plantas**: n ≥ 10 em sala, quarto, 2º quarto, cozinha, banheiro, lavanderia e varanda. A regra de ≥ 2 fontes independentes fica atendida pelas fontes (Macedo, Mendonça, Lapetina), mas Macedo pesa 15 de 19 plantas e é de uma cidade e uma tipologia só (2 dormitórios compactos). Antes de virar alvo, o peso de cada fonte tem de ser decidido.

Summary (`apto3-summary.csv`): Kapitzky 2019 (Vitória-ES, `indefinido`): sala, varanda, lavanderia, cozinha, quarto_solteiro, quarto 1 média cada; banheiro 2 médias; outro 1 média (área total) + 1 n derivado. Costa 2012 (João Pessoa-PB, `indefinido`): cozinha mín., máx., n.

## Lacunas

- **Anexo 12 de Lapetina (2007):** não está na página do registro USP (um arquivo só, `Binder1.pdf`) nem apareceu em artigo posterior nas buscas. Sem contato com a autora, fica fechado.
- **https://acervo.ufrn.br/Record/ri-123456789-25100/Description** (registro de Macedo no acervo UFRN): HTTP 403 para o WebFetch. Contornado pela API REST do DSpace (`/server/api/core/items/66f4b6f4-.../bundles`), que deu o PDF.
- **https://www.teses.usp.br/teses/disponiveis/16/16138/tde-18062012-134608/en.php** (Vianna): HTTP 400, como as outras páginas `.php` da USP; a versão `pt-br.html` abriu.
- **https://scielo.br/pdf/ac/v20n2/1678-8621-ac-20-02-0305.pdf** (Vespucci e Saboya na SciELO): o WebFetch não teve resposta em 30 s. Li a versão HTML no SEER/UFRGS, que basta para ver que não há área por cômodo.
- **Vianna (Curitiba):** abriu, mas não foi transcrita. Só teria áreas derivadas de cotas, numa rodada própria.
- **Costa et al. (2012), Figura 18:** médias por ano do setor de serviço só em gráfico; não transcrita (regra: gráfico sem valor impresso não vira dado).
- **Capitais sem fonte achada:** Curitiba (com área impressa), Porto Alegre, Florianópolis, Belo Horizonte, Rio de Janeiro, Recife, Salvador, Fortaleza urbana, Goiânia, Brasília, Belém. Rodada curta, com 7 buscas na web.
