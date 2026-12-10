Criado em: 2026-12-06 · Trilha D5 · Status: nota de pesquisa (sem promoção para data/)

# Áreas praticadas por cômodo em apartamentos de mercado (Brasil)

Recorte: apartamentos de lançamentos imobiliários e de edifícios multifamiliares privados. Habitação social (MCMV, conjuntos) e casas ficam com as outras notas da trilha. Rótulos de fonte e de leitura conforme `data/README.md` e o inventário: **[A]** acadêmico, **[P]** mercado ou notícia, **[X]** inferência ou cálculo do agente; **prim.** = tabela ou texto aberto e lido; **sec.** = via outra obra; **trecho de busca** = não é dado e não entra em CSV.

Modo de leitura: todos os PDFs foram baixados e convertidos em texto local (`pdftotext`). Quando a tabela era imagem (Apêndice B da UFC; Quadro 1 da *Projetar*), a página foi renderizada e lida na imagem. A transcrição da UFC foi conferida pelas somas da própria tabela (detalhe no tema 1). Nenhum valor desta nota foi estimado.

## Arquivos de dados brutos (`raw-data/`)

| Arquivo | Fonte | Unidades | Linhas | Leitura |
|---|---|---|---|---|
| `apto-oliveira2014-ufc.csv` | Oliveira (2014), UFC, Aquiraz-CE, 1998–2012 | 86 tipos de planta | 740 | prim. (imagem da tabela) |
| `apto-mendonca2015-ufu.csv` | Mendonça (2015), UFU, Uberlândia-MG, 2010 e 2014 | 3 | 21 | prim. |
| `apto-abascal2023-projetar.csv` | Abascal, Silveira e Cymrot (2023), São Paulo-SP, 2000–2015 | 13 (só a cozinha) | 13 | prim. |
| `apto-summary.csv` | Silva (2024), UFPA, Belém; Carolino (2018), UFPB, João Pessoa | estatísticas publicadas | 51 | prim. |

**n por tipo de cômodo nos CSVs por unidade** (contagem de linhas; as estatísticas finais ficam para o passo seguinte):

| room_type | n | de onde vem |
|---|---|---|
| sala | 89 | UFC 86 + UFU 3 |
| quarto (casal ou suíte principal) | 89 | UFC 86 + UFU 3 |
| quarto_solteiro | 114 | UFC 109 + UFU 5 |
| banheiro | 197 | UFC 193 (suíte, social, 3º banheiro e banheiro de serviço) + UFU 4 |
| varanda | 86 | UFC (soma de sacadas e varandas da unidade) |
| circulacao | 78 | UFC (valores 0,00 e vazios ficaram de fora) |
| cozinha | 16 | UFU 3 + São Paulo 13 |
| lavanderia | 3 | UFU |
| despensa | 5 | UFC |
| lavabo | 4 | UFC |
| outro | 93 | UFC: 86 "cozinha/lavanderia" somadas + 7 "quarto de empregada" |

**Padrão.** Nenhuma das fontes com dado por unidade classifica o padrão por preço ou renda. Por isso quase tudo está `indefinido`. A exceção são os dois apartamentos de Mendonça (2015) que a autora seleciona como "classe média", até R$ 2 mil/m² (referência 2014), marcados `normal` [X] (o mapeamento é meu, ver tema 3).

## 1. Áreas por cômodo em apartamentos de mercado, por número de quartos e padrão

### Takeaway
A única amostra grande com área de **cada cômodo por planta** que encontrei e abri é a da UFC: 86 tipos de apartamento de segunda residência em Aquiraz-CE (1998–2012), com sala, quartos, banheiros, varanda, circulação, cozinha/lavanderia, despensa, lavabo e quarto de empregada. Ela foi transcrita inteira. Acrescentam-se três apartamentos de Uberlândia (MRV e uma construtora regional) e 13 cozinhas de São Paulo. As grandes bases de mercado (Brandão: 3.001 plantas; Embraesp/Secovi) publicam só a área total e a tipologia.

### Cited Findings
- [A] prim. · **Oliveira (2014), UFC**: 37 projetos aprovados na Prefeitura de Aquiraz (SEMAD), 46 tipos de bloco, **86 tipos de planta**, 237 blocos e 2.735 unidades (p. 40 impressa). O Apêndice B (Tabela B.1, PDF p. 79–93, impressas 89–103) traz, por tipo de apartamento: área privativa total, área útil da sala, de cada quarto (casal, 02, 03), de cada banheiro (casal, 02, 03, serviço), lavabo, quarto de empregada, cozinha/lavanderia (somadas), despensa, circulação interna e sacadas/varandas (somadas), mais perímetros. Ano por coluna, de 1998 a 2012. Composição dos 86 tipos: 5 de 1 quarto, 53 de 2 e 28 de 3 (sem contar o quarto de empregada, presente em 7). Área privativa total de 38,73 a 155,24 m². — [Oliveira 2014](https://repositorio.ufc.br/ri/bitstream/riufc/25103/1/2014_dis_bboliveira.pdf)
  - **Conferência da transcrição [X]**: nos 86 tipos, a soma transcrita dos banheiros (+ lavabo) bate com a linha "Somatório da Área Útil dos Banheiros"; a dos quartos (+ quarto de empregada) bate com "Somatório da Área Útil de Todos Quartos"; e sala + cozinha/lavanderia + banheiros + quartos + varanda + circulação + despensa bate com "Somatório da Área Útil dos Compartimentos", com diferença de ±0,01 m² ou menos. Sem divergência.
  - **Cuidados de uso**: (a) a unidade é o **tipo de planta**, não o apartamento. A quantidade de unidades por tipo está no Apêndice A, que **não** foi transcrito. (b) Três colunas repetem o número do tipo com valores idênticos (46 em 18B/18C, 63 em 25A/25B, 73 em 29A/29B) e foram registradas uma vez só. Os tipos 54 e 55 têm números distintos e valores idênticos e foram mantidos os dois. (c) "Cozinha/Lavanderia" é **uma** área (vai como `outro`). "Sacadas e Varandas" é a **soma** das varandas da unidade. (d) O tipo 1 (1998) tem quarto de casal e quarto 02 iguais, com 18,68 m² cada; transcrito como impresso. (e) O tipo 74 não tem "banheiro de casal": o único banheiro está na linha "Banheiro 02". (f) É **segunda residência de praia** (Porto das Dunas). O autor diz que a cozinha é menor que a dos apartamentos urbanos de primeira moradia (p. 63–64 impressas). Viés provável para cozinha menor e varanda maior.
  - Indicadores do próprio autor (razões, não áreas): varandas 0,144 m²/m² da área privativa (mín. 0,042, máx. 0,314); cozinha/lavanderia 0,09 m²/m² (0,03–0,18); banheiros 0,09 m²/m² (0,04–0,15); circulação interna 0,039 m²/m² (0,000–0,186); setor social 0,408; serviço 0,132 (Gráficos 9, 10 e 12; Apêndice D, Tabelas D.13–D.17). O setor íntimo é 46% da área privativa, contra 47% em Brandão (2002), segundo o próprio autor (p. 58).
- [A] prim. · **Mendonça (2015), UFU**, banco de dados "Habitar Vertical": **Ed. Universitá (MRV, Uberlândia, lançado em 2010)**, "área ofertada": dormitório casal 8,80; dorm. solteiro duplo 8,16; dorm. solteiro simples 7,87; salas (jantar e estar) 13,95; banho 2,88; cozinha 5,35; serviço 2,39 m² (Quadro 1, p. 62). A autora o chama de "apartamento habitual, frequentemente ofertado no mercado imobiliário, não só regional, mas nacional". — [Mendonça 2015](https://repositorio.ufu.br/bitstream/123456789/12268/1/ApartamentosMinimosContemporaneos.pdf)
  - O texto extraído desalinha a coluna "área ofertada" em uma linha. A ordem foi conferida com a reprodução da mesma tabela em Carolino (2018, Tabela 01, p. 36), que tem a ordem correta. **Contradição**: Carolino atribui o exemplo a "Belo Horizonte"; a fonte primária diz Uberlândia (Ed. Universitá, MRV). Vale a primária.
- [A] prim. · Mendonça (2015), **Apartamento 01** (Parque Uruguaiana, MRV, 2 dormitórios, área útil divulgada de 43 a 44 m², constatada 36,05 m²): dormitório casal 7,20; dormitório solteiro 7,20; salas 10,86; banho 2,40; cozinha 5,34; serviço 1,85 (Quadro 4, p. 146). **Apartamento 02** (Residencial Bosque do Praia, Britamix, construtora regional, 3 dormitórios com 1 suíte, divulgada 73 m², constatada 64,57 m²): suíte 9,11; solteiro 02 (duplo) 8,24; solteiro 01 (simples) 7,67; salas 21,48; banho 01 (suíte) 2,60; banho 02 3,07; cozinha 5,71; serviço 2,24 (Quadro 5, p. 147). As áreas vêm do **redesenho das plantas a partir das cotas do material publicitário**, feito pela autora (p. 147). Foram escolhidos de propósito os de **menor área útil** da tipologia (critério vii, p. 143–144), o que puxa a amostra para a cauda inferior. — mesmo link
- [A] prim. · **Abascal, Silveira e Cymrot (2023)**, *Projetar* v. 8, n. 1, Quadro 1 (p. 125), a partir de Silveira (2017, p. 152): 13 plantas de 2 ou 3 dormitórios de uma "Construtora A" em São Paulo, com ano, área total e **área da cozinha**: 2000 Perdizes Project (2 d, 87 m²) 8,20; 2002 Reserva Villa Lobos (2 d, 92) 7,73; 2004 Ventana Morumbi (3 d, 113) 10,00; 2005 Vert Higienópolis (3 d, 198) 14,32; 2007 Varanda Pompéia (2 d, 67) 4,27 e (3 d, 81) 5,95; 2007 Varanda Expressions (2 d, 67) 4,24; 2008 Domna Pompéia (2 d, 88) 5,69; 2009 Menara (2 d, 58) 6,00; 2010 Liber Park (3 d, 57) 6,00; 2011 Thera Faria Lima (2 d, 66) 4,69; 2013 Varanda Ipiranga (2 d, 68) 4,40; 2015 Gran Cypriani (2 d, 115) 5,00. O texto diz que até 2005 as cozinhas tinham de 7 a 14 m² e que, a partir de 2007, ficaram entre 4 e 6 m², lineares e muitas vezes abertas. — [Abascal et al. 2023](https://periodicos.ufrn.br/revprojetar/article/download/30618/16683/106326)
- [A] prim. · **Brandão (2003)**, *Ambiente Construído* v. 3, n. 1: banco de 3.001 plantas de lançamentos de 1995 a 2000, em mais de 50 cidades. 2.037 plantas foram digitalizadas "para obtenção de dados geométricos como área e perímetro" (nota 3, p. 39), mas o artigo **só publica** a frequência das tipologias e a distribuição da área total privativa. A faixa de 70 a 100 m² é a mais frequente, e a tipologia "31" (3 quartos, 1 suíte) responde por 1.172 casos, quase 40% (p. 39). **Sem área por cômodo.** — [Brandão 2003](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3441/1855/11807)
- [A] prim. · Brandão (2006), *Ambiente Construído* v. 6, n. 3: 83 plantas em torno de 90 m² (87,50 a 92,50 m²) de 27 cidades. Mede densidade de paredes e junções, **sem área por cômodo** no texto lido. — [Brandão 2006](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3712/2059/12516)
- [A] prim. · Giusti (2024), TCC UFPA: 38 apartamentos de 2 e 3 quartos em Belém, 2000–2020, até 120 m² (Tabela 1, p. 52–54). Só dá a área total média por intervalo (Tabelas 3–5) e percentuais de setor e cômodo **em gráfico** por unidade (Figuras 33 e 36, sem rótulo numérico legível no texto). No texto aparecem valores por unidade: Ed. Felicità (2017, 86,21 m²), setor misto (escritório com banheiro) de 9,24 m²; Ed. Life Spa & Gym (2016, 53,52 m²), setor íntimo de 37,61 m² e setor social de 11,33 m² (p. 59–60). São setores e não cômodos, por isso ficaram fora do CSV. — [Giusti 2024](https://www.bdm.ufpa.br/bitstreams/ab96df7b-9789-4022-a8af-b50fbb7ed7d6/download)
- [A] prim. · Silveira (2007), UnB, Goiânia: Tabela 5.1 (p. 85), áreas dos setores de 4 apartamentos-tipo (Res. Solar dos Nobres, Âmbar, Riviera di Capri, L'Essence Suíça). Setor social / serviços / íntimo, em m²: 29,62 / 15,53 / 44,46; 21,13 / 8,96 / 27,63; 28,61 / 12,67 / 44,50; 29,60 / 14,99 / 44,09. **A associação linha–edifício está embaralhada no texto extraído** (os nomes vêm antes dos números); a ordem dos nomes acima é a da tabela, sem garantia. São setores, não cômodos; fora do CSV. — [Silveira 2007](https://repositorio.unb.br/bitstream/10482/3270/1/2007_SheiladaSilveira.pdf)

### Inferences
- [X] Com só uma amostra grande (UFC, segunda residência de praia no Ceará), qualquer P10 por cômodo vai refletir esse nicho. Os quartos da UFC (casal de 7,83 a 19,17 m²; demais de 6,05 a 18,68 m²) e as cozinhas pequenas de São Paulo e Uberlândia (4,24–6,00 m² depois de 2007) são **referência praticada**, não piso (DEC-0108).
- [X] As unidades MRV (Universitá 2010 e Parque Uruguaiana) e as cozinhas paulistanas pós-2007 desenham a cauda inferior do mercado formal. São compatíveis com os mínimos de código citados por Carolino para João Pessoa (quarto 8 m², terceiro quarto 6 m², cozinha 4 m², dependência 5 m², p. 36), sem confirmar que valham para outras cidades.
- [X] Para o passo estatístico: a UFC deveria entrar **ponderada ou não** de forma declarada (tipo × unidades), e o recorte por número de quartos é possível (5 / 53 / 28 tipos).

### Gaps
- Não achei, nas fontes abertas, área por cômodo por planta de **padrão alto** declarado nem de capitais do Sul e Sudeste fora de São Paulo (Rio, Curitiba, Porto Alegre, Florianópolis, BH, Recife, Goiânia, Fortaleza urbana).
- A dissertação USP de 2010 com **216 apartamentos lançados em São Paulo (2000–2005)** e "qualidade dimensional dos cômodos" (teses.usp.br, tde-23112010-150053) é a candidata mais forte, mas a página devolveu HTTP 400 e não consegui o PDF. Só trecho de busca; nada usado.
- O banco de Brandão (2.037 plantas digitalizadas) provavelmente tem área por cômodo, mas o artigo não publica. A tese de Brandão (2002, UFSC), citada pela UFC, não foi procurada.
- O Apêndice A da UFC (unidades por tipo), que permitiria ponderar, não foi transcrito (PDF p. 68–78, impressas 78–88).

## 2. Estatísticas publicadas (média, DP, mín., máx.) e o "encolhimento"

### Takeaway
A única fonte com **média, desvio padrão, mínimo e máximo** de área encontrada é Silva (2024): **setores** social, íntimo e de serviço de 137 apartamentos de Belém (2005–2017). Não há DP por cômodo em nenhuma fonte aberta. O "encolhimento" aparece nas áreas totais de São Paulo (Embraesp) e nas cozinhas paulistanas. Em Belém, as médias dos setores **cresceram** até 2017, efeito do mix de tipologias segundo a autora.

### Cited Findings
- [A] prim. · **Silva (2024), UFPA**: 137 empreendimentos, um apartamento por edifício, lançados e construídos de 2005 a 2017 em Belém, a partir de alvarás, habite-se e plantas da SEURB (p. 50–51). Tabela 1 (p. 67), média / DP / mín. / máx. em m²: área total 111,05 / 51,74 / 42,88 / 302,85; **setor social** 45,01 / 24,99 / 13,85 / 135,17; **setor íntimo** 48,54 / 20,23 / 15,69 / 123,83; **setor de serviço** 17,50 / 8,39 / 5,59 / 43,85. Índices (% da área total): social 39,50 (DP 6,03), íntimo 44,78 (5,49), serviço 15,71 (2,99). — [Silva 2024](https://www.ppgec.propesp.ufpa.br/ARQUIVOS/dissertacoes/2024/LUANNE%20TORRES%20SILVA.pdf)
  - Definição dos setores (Quadro 1, p. 53–54): **social** = sala de estar/jantar + sacada + lavabo; **íntimo** = dormitório, suíte, suíte master, banheiro social, banheiro da suíte, circulação e gabinete/escritório; **serviço** = cozinha, área de serviço, quarto e banheiro de serviço e laje técnica. Atenção: a varanda entra no social e a circulação no íntimo.
  - Médias anuais citadas no texto (p. 62–64; o n de cada ano não é informado): área total 161,59 em 2017, a maior média (Gráfico 7; não atribuí os demais rótulos do gráfico a anos, porque a posição no texto extraído é ambígua); social 77,67 (2017), 60,99 (2012), 58,43 (2015), 49,31 (2008), 47,41 (2006); íntimo 61,53 (2017), 55,97 (2006), 53,91 (2008), 53,48 (2012), 52,85 (2005); serviço 22,39 (2017), 20,62 (2006), 20,02 (2008), 19,56 (2015), 18,86 (2012). Aumentos de 2005 a 2017: total +40,08%, social +77,90%, íntimo +16,42%, serviço +18,90%. A autora atribui parte ao "efeito tipologia" (p. 64–65).
  - Regressão (Tabela 7, p. 79): a renda per capita da UDH **não** foi significativa para nenhuma área (p = 0,362 na total; 0,141 no social). Foram significativos trabalhadores formais (+), envelhecimento (−), fecundidade (−), ocupados com ensino superior (−) e crimes violentos (−). R² ajustado de 23,8% a 32%. Só valores de rótulo de gráfico lidos no texto; os gráficos anuais não foram transcritos além do texto.
- [A] prim. · **Carolino (2018), UFPB**, João Pessoa, 1980–2016 (plantas da PMJP e de Diniz 2012), em grupos por década, com médias e faixas no texto: anos 1980 (8 plantas, 130–237 m²): setor de serviço médio 33,75 m²; cozinha "cerca de 14 m²"; setor social médio 52 m²; estar 17 e jantar 20 m² (p. 86–87). Anos 1990, grupo 1 (4 plantas, 51–84 m²): serviço entre 8 e 14 m²; suíte de "aproximadamente 13 m²" (p. 90–91). Grupo 2 (6 plantas, 89–116 m², com DCE): serviço médio 22 m²; cozinha de 8 a 11 m²; social médio 28 m²; salas de estar e jantar entre 6 e 14 m²; íntimo de 44 a 65 m² (p. 93–94). Anos 2000, grupo 3 (11 plantas, 60–82 m²): setor social de 19 a 30 m²; uma dependência de empregada de 3,70 m², contra 5 m² exigidos pelo código local (p. 102–103). O resto é dado em % da área total. — [Carolino 2018](https://repositorio.ufpb.br/jspui/bitstream/123456789/19919/1/AlineDaSilvaCarolino_Dissert.pdf)
- [A] prim. · **Queiroz e Tramontano (2009)**, São Paulo 2000–2007 (relatórios anuais da Embraesp): 2 e 3 dormitórios "mantiveram seus tamanhos, em torno dos 60 m² e 90 m²", mas são "os que mais haviam perdido área em décadas anteriores". 4 dormitórios perderam "cerca de 30 m² dos 220 m² observados no início da década". 1 dormitório (inclui studios): a média "saltou dos pouco mais que 40 m² para perto dos 70 m²" (p. 141). Só área **total**. — [Queiroz e Tramontano 2009](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/7413/5486/30455)
- [A] prim. · Abascal et al. (2023): cozinhas paulistanas de 7 a 14 m² até 2005 e de 4 a 6 m² a partir de 2007 (p. 125). É o único dado de encolhimento **por cômodo** de mercado encontrado.
- [A] prim. · Vespucci e Saboya (2020), Florianópolis 1954–2008, 55 plantas de 2 e 3 dormitórios: análise sintática (visibilidade, profundidade). No texto, só médias de área total de subgrupos (68 m² e 94,5 m², p. 315); **sem área por cômodo**. — [Vespucci e Saboya 2020](https://scielo.br/pdf/ac/v20n2/1678-8621-ac-20-02-0305.pdf)

### Inferences
- [X] "Encolhimento" no Brasil está documentado sobretudo em **área total** (SP) e em **cozinha** (SP). Para sala e quartos não há série publicada; a UFC (1998–2012) permitiria testar tendência por ano, mas é uma cidade de praia e um nicho.
- [X] As estatísticas de Silva (2024) são por **setor** com definição própria. Não convertem em cômodo sem os microdados, e a varanda dentro do setor social infla esse setor em relação a outras fontes.

### Gaps
- Nenhuma fonte aberta publica DP ou percentis **por cômodo** em apartamentos de mercado.
- Não abri Carolino, Cunha e Griz (2020), artigo citado por Giusti (Figura 22: média da área dos setores em João Pessoa), porque a dissertação de Carolino (2018) cobre o mesmo material.

## 3. Como cada fonte define "padrão" e o mapeamento para baixo / normal / alto

### Takeaway
As fontes com dado por unidade **não** definem padrão por preço por m² nem por renda, com uma exceção parcial (Mendonça 2015). O padrão fica `indefinido` nos CSVs, salvo dois apartamentos marcados `normal` [X].

### Cited Findings
- [A] prim. · Oliveira (2014): segunda residência de praia em Aquiraz; **sem** critério de padrão, preço ou renda nos trechos lidos. → `indefinido`.
- [A] prim. · Mendonça (2015), critérios da seleção (p. 143): "padrão do empreendimento (classe social a que se destina): classe média"; área útil média de 66,95 m² (2 dorm.) e 108,87 m² (3 dorm.) no banco; "valor médio do metro quadrado: até R$ 2 mil/m² (referência 2014)". O Apartamento 01 era vendido a R$ 140.000 (nota 27). → Apartamentos 01 e 02 = `normal` [X], seguindo o "classe média" declarado. **Cautela [X]**: um 2 dormitórios MRV de R$ 140 mil em 2014 está na faixa do segmento econômico; o mapeamento para `baixo` também é defensável. O Universitá (2010) não tem padrão declarado → `indefinido`.
- [A] prim. · Abascal et al. (2023): plantas que expressam "padrões dos empreendimentos produzidos no período" de uma única construtora, sem classe de preço. → `indefinido`.
- [A] prim. · Silva (2024): sem padrão por unidade. A autora cita tipos "compacto simples, compacto luxo até super luxo, com áreas totais superiores a 150 m²" (p. 64) e usa renda per capita da UDH como variável explicativa (média de R$ 2.092,30 por habitante, DP 1.038,64; Tabela 2, p. 69). → `indefinido`.
- [A] prim. · Carolino (2018): o programa dos anos 1980 é "o programa mínimo geral da classe média" (p. 87); sem preço. → `indefinido`.
- [A] prim. · Queiroz e Tramontano (2009): o padrão aparece pelo número de dormitórios e de suítes ("agora é o número de suítes que parece determinar o alto padrão do imóvel", p. 141).

### Inferences
- [X] Para ligar estes dados aos padrões baixo / normal / alto da NBR 12721 ou às faixas do MCMV, falta uma variável de preço. As opções honestas são: (a) usar a área privativa total como proxy, declarada como [X]; ou (b) deixar o mercado como um bloco `indefinido` e usar as outras notas (MCMV, NBR 12721) para os extremos.

### Gaps
- Nenhuma fonte de mercado aberta traz área por cômodo junto com preço por m² ou renda por unidade.

## Fontes

| Fonte | URL | Rótulo | Leitura | O que deu |
|---|---|---|---|---|
| Oliveira, B. B. (2014), dissertação UFC | https://repositorio.ufc.br/ri/bitstream/riufc/25103/1/2014_dis_bboliveira.pdf | [A] | prim. (Apêndice B lido em imagem, conferido por somas) | **86 tipos × até 14 cômodos**, 740 valores; razões m²/m² |
| Mendonça, R. N. (2015), dissertação UFU | https://repositorio.ufu.br/bitstream/123456789/12268/1/ApartamentosMinimosContemporaneos.pdf | [A] | prim. | 3 apartamentos, 21 valores |
| Abascal, Silveira e Cymrot (2023), *Projetar* | https://periodicos.ufrn.br/revprojetar/article/download/30618/16683/106326 | [A] | prim. (tabela lida em imagem) | 13 cozinhas, São Paulo 2000–2015 |
| Silva, L. T. (2024), dissertação UFPA | https://www.ppgec.propesp.ufpa.br/ARQUIVOS/dissertacoes/2024/LUANNE%20TORRES%20SILVA.pdf | [A] | prim. | média, DP, mín. e máx. dos setores (n = 137); médias anuais; regressão |
| Carolino, A. S. (2018), dissertação UFPB | https://repositorio.ufpb.br/jspui/bitstream/123456789/19919/1/AlineDaSilvaCarolino_Dissert.pdf | [A] | prim. | médias e faixas de setor e cômodo por grupo e década; conferência da tabela de Mendonça |
| Brandão, D. Q. (2003), *Ambiente Construído* 3(1) | https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3441/1855/11807 | [A] | prim. | só tipologia e área total; sem cômodo |
| Brandão, D. Q. (2006), *Ambiente Construído* 6(3) | https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3712/2059/12516 | [A] | prim. | 83 plantas de ~90 m²; sem cômodo |
| Queiroz e Tramontano (2009), *Ambiente Construído* 9(2) | https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/7413/5486/30455 | [A] | prim. | tendência de área total em SP (Embraesp); sem cômodo |
| Giusti, G. A. R. (2024), TCC UFPA | https://www.bdm.ufpa.br/bitstreams/ab96df7b-9789-4022-a8af-b50fbb7ed7d6/download | [A] | prim. | área total por intervalo; 2 valores de setor por unidade; gráficos sem número |
| Silveira, S. (2007), dissertação UnB | https://repositorio.unb.br/bitstream/10482/3270/1/2007_SheiladaSilveira.pdf | [A] | prim. | setores de 4 apartamentos de Goiânia (associação aos nomes incerta) |
| Vespucci e Saboya (2020), *Ambiente Construído* 20(2) | https://scielo.br/pdf/ac/v20n2/1678-8621-ac-20-02-0305.pdf | [A] | prim. | sintaxe espacial; sem cômodo |
| Azevedo, G. N. (2014), dissertação UFMG | https://repositorio.ufmg.br/bitstream/1843/BUBD-9P3HLA/1/disserta__o_de_mestrado_2014___npgau___grazielle_nunes_de_azevedo.pdf | [A] | prim. (busca no texto) | sem área por cômodo |
| Soares, I. F. A. (2017), dissertação UFPE | https://repositorio.ufpe.br/bitstream/123456789/42891/1/DISSERTA%c3%87%c3%83O%20Isabella%20Fernanda%20Alves%20Soares.pdf | [A] | prim. (busca no texto) | sem área por cômodo |
| Fernandes, M. P. P. (2018), dissertação UEL | https://repositorio.uel.br/bitstreams/14d036af-8df4-49ec-a0ed-0a33a35b66c3/download | [A] | prim. (busca no texto) | sem área por cômodo |
| Dissertação USP 2010 (216 aptos SP 2000–2005) | https://teses.usp.br/teses/disponiveis/16/16132/tde-23112010-150053/en.php | [A] | trecho de busca (HTTP 400) | nada usado |

## Lacunas

- Padrão **alto** e **econômico** declarados, com área por cômodo por unidade: não encontrados em fonte aberta.
- Capitais sem dado por cômodo nesta rodada: Rio, Curitiba, Porto Alegre, Florianópolis (só sintaxe), Recife, Goiânia (só setores de 4 unidades), BH, Fortaleza urbana, Salvador.
- **Studios e compactos** (até 35 m²) com área por ambiente: nenhum lido. A UFC tem 3 tipos de 1 quarto com menos de 45 m² (tipos 36, 58 e 61).
- Fontes a tentar: a dissertação USP de 2010 (216 aptos de SP), a tese de Brandão (2002, UFSC) e o banco "Habitar Vertical" (UFU, Simone Villa), que Mendonça usa e que parece ter área por cômodo de vários edifícios de Uberlândia.
- O Apêndice A da UFC (unidades por tipo, para ponderar) não foi transcrito.
- Carolino (2018) dá quase tudo em %; seus quadros por planta (se houver nos apêndices) não foram procurados.
- O "ano" da UFC é o do cabeçalho da Tabela B.1; o trecho lido não diz se é aprovação, lançamento ou habite-se.
