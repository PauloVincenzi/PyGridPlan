# Só o padrão baixo tem amostra sólida, e nele o casal (mediana de 8,27 m²) fica abaixo do conforto do catálogo

Versão 1.1 · Criado em: 2026-12-06 · Atualizado em: 2026-12-10 · Trilha D5 · Sessão S13 (três rodadas) · Status: pesquisa (sem promoção para data/)

> **Versão 1.1 (2026-12-10): terceira rodada curta.** Entraram 2 fontes com dado por planta: uma casa MCMV Faixa 1 de Limeira-SP e 15 apartamentos de mercado de Natal-RN. Barcelos (UFMT, 2011), o anexo 12 de Lapetina, o LNEC 2011, o LabCidade e Palermo não abriram ou não têm o dado. Todas as tabelas e números deste relatório foram regenerados com o script. O que mudou está na seção [Terceira rodada](#terceira-rodada-o-que-mudou).

A trilha D5 transcreveu áreas de cômodos de plantas brasileiras e calculou a distribuição por recorte com [estatistica.py](<notes/Áreas por cômodo/estatistica.py>): 1.202 registros usados. Só a habitação social da era MCMV passa num critério mínimo de amostra (≥ 10 plantas e ≥ 2 fontes por tipo): 18 plantas de 8 fontes, casa e apartamento juntos. Nesse recorte, o **casal tem mediana de 8,27 m²** (P10 7,42; P90 9,82) e o **2º quarto, 8,21 m²**: os dois quase iguais. A sala fica em 10,97 m², a cozinha em 5,07 m² e o banheiro em 2,96 m². Três casais reais (7,20, 7,32 e 7,47 m²) ficam abaixo do mínimo de 7,6 m² do catálogo. A faixa de conforto do quarto no catálogo (10,0–14,0 m²) descreve a casa de padrão normal, não o MCMV. Os padrões normal e alto vêm de um só catálogo comercial. O apartamento urbano de mercado agora tem 19 plantas, mas 15 são de uma fonte (Natal, 2 dormitórios). Esses recortes não sustentam faixa própria.

- **Sustentam-se:** as faixas do padrão baixo (era MCMV) para sala, quarto, 2º quarto, cozinha, banheiro, lavanderia e circulação; o salto de área entre os conjuntos COHAB (1980–1996) e o MCMV; casal ≈ 2º quarto no padrão baixo; a sala de 7,7 m² da calibração 2 abaixo do P10 de todos os recortes (no MCMV, só a sala de Limeira, de 7,17 m² e num vão único com a cozinha, fica abaixo dela).
- **Fracos:** casa de padrão normal e alto (uma empresa, 17 plantas à venda, padrão inferido pela área total); casa MCMV sozinha (7 plantas); apartamento urbano (19 plantas, 15 de uma só dissertação de Natal); apartamento de praia (86 tipos, mas uma fonte e um nicho); R1-N (um ponto, área real); faixas 2 e 3 do MCMV (nenhum dado). Por isso, que o conforto de quarto do catálogo (10,0–14,0 m²) descreve a casa normal é só indício, apoiado em fontes dominadas por uma só origem (catálogo comercial, praia e Natal).
- **Proposta [X]:** promover só o padrão baixo, com a mediana como alvo sugerido, o P10–P90 como faixa de preferência e o mínimo observado como informação. Nos outros recortes, manter o conforto atual do catálogo. Os mínimos normativos continuam separados, e nenhum número praticado vira piso (DEC-0108, DEC-0174).

> **Rótulos** (os de [data/README.md](../../data/README.md)): **[N]** norma ABNT · **[L-fed]** lei federal · **[L-mun]** municipal, vale só na cidade · **[F]** programa ou órgão federal · **[A]** acadêmico · **[P]** prática, mercado, catálogo · **[X]** inferência, cálculo ou proposta do agente. **Leitura**: *prim.* = tabela, rótulo ou texto aberto e lido; *sec.* = via outra obra; *derivado [X]* = área calculada pelo agente, com a conta na nota; *trecho de busca* = só o resumo do buscador, **não é dado** e não entrou em CSV. **est.** = número copiado de [estatistica.md](<notes/Áreas por cômodo/estatistica.md>), gerado pelo script; nenhum número estatístico deste relatório foi recalculado à mão. Áreas em m². As notas completas estão em [notes/Áreas por cômodo/](<notes/Áreas por cômodo/>).
>
> **Siglas:** MCMV / PMCMV Minha Casa Minha Vida · PAR Programa de Arrendamento Residencial · COHAB / DEMHAB / CDHU companhias de habitação · CEF Caixa Econômica Federal · HIS habitação de interesse social · UH unidade habitacional · SM salário mínimo · IC intervalo de confiança de 95 % · P10 / P90 percentis 10 e 90.

## Terceira rodada: o que mudou

Rodada curta, aprovada pelo responsável (pergunta 7, DEC-0191), com o mesmo método, os mesmos recortes e as mesmas exclusões (DEC-0175, DEC-0188). Notas: [habitacao-social-terceira-rodada.md](<notes/Áreas por cômodo/habitacao-social-terceira-rodada.md>), [habitacao-social-terceira-rodada-barcelos.md](<notes/Áreas por cômodo/habitacao-social-terceira-rodada-barcelos.md>) e [apartamentos-urbanos-terceira-rodada.md](<notes/Áreas por cômodo/apartamentos-urbanos-terceira-rodada.md>).

### As cinco frentes pedidas

| Frente | Resultado | Dado novo |
|---|---|---|
| Barcelos, dissertação UFMT (2011), 36 plantas PAR de Cuiabá | **não abriu**: catalogada na CAPES sem arquivo; ausente do repositório da UFMT e da BDTD | nenhum |
| Anexo 12 de Lapetina (2007) | **não publicado**: o registro da USP só tem `Binder1.pdf` | nenhum |
| LabCidade (2014), Kowaltowski, Palermo | LabCidade: PDF com HTTP 404; livro "Minha casa... e a cidade?" com certificado inválido. Kowaltowski: dois textos abertos, sem área por cômodo. Palermo: nada aberto | **1 casa** de outra equipe da Unicamp: Dezen-Kempter e Miranda (ENTAC 2018), PMCMV Faixa 1, Limeira-SP |
| Apartamentos urbanos de outras capitais | 8 fontes lidas; 1 com tabela por planta | **15 apartamentos** de Natal-RN (Macedo 2018, UFRN), "público de renda média" na fonte, mapeado para `normal` [X]; médias de Vitória-ES e extremos de cozinha de João Pessoa, só no resumo |
| LNEC 2011 | **não abriu** pela terceira vez (HTTP 500; Wayback sem captura) | nenhum |

O responsável enviou também o artigo de Garbini e Brandão (2014, *Gestão e Tecnologia de Projetos*), da mesma equipe da UFMT: trata de BIM em escritórios e não tem área de cômodo.

### Duas leituras a conferir

- **Limeira, circulação:** o primeiro algarismo do rótulo parece "5" na imagem de baixa resolução. Entre eixos, a circulação mede 1,34 × 2,56 m (3,43 m²), e o vão livre não comporta 5,14 m². Entrou **3,14**, com a razão no `locator`. Os outros rótulos batem com as cotas [X]: quartos de 2,59 × 3,42 entre eixos (≈ 8,2 m² livres), banheiro de 1,78 × 2,56 e sala + cozinha ≈ 16 m² livres contra 15,92 rotulados (contas, com a parede estimada, na nota de habitação social da terceira rodada). **A sala (7,17) e a cozinha (8,75) são um vão só**, separado por linha tracejada. Seguem os rótulos da fonte, como em Ibirubá.
- **Natal, planta XIII:** o "Quarto 01" (14,33) é maior que a "Suíte" (8,21). Seguem os rótulos da fonte. É o máximo do 2º quarto urbano.

### Números que mudaram

**baixo · desde 2009** (17 → 18 plantas, 7 → 8 fontes; entrou Limeira). Est., antes → depois:

| tipo | mín | P10 | mediana | P90 | máx |
|---|---|---|---|---|---|
| sala | 9,10 → **7,17** | 9,51 → 9,29 | 11,00 → 10,97 | 15,12 | 15,22 |
| quarto | 7,20 | 7,41 → 7,42 | 8,28 → 8,27 | 9,82 | 10,24 |
| quarto_solteiro | 6,60 | 7,39 → 7,42 | 8,23 → 8,21 | 8,97 → 8,91 | 9,60 |
| cozinha | 3,90 | 3,95 | 5,04 → 5,07 | 6,04 → **6,92** | 8,60 → 8,75 |
| banheiro | 2,04 | 2,28 → 2,29 | 2,91 → 2,96 | 3,98 → 4,09 | 4,52 |
| lavanderia | sem mudança (Limeira não tem área de serviço rotulada) | | | | |
| circulacao | 0,94 | 1,17 → 1,19 | 1,81 | 3,13 → 3,14 | 4,98 |

As medianas mudam no máximo 0,05 m². O P10 mexe pouco, salvo na sala. O que muda de verdade é o **mínimo da sala**, que passa a ser Limeira, e o **P90 da cozinha**. Com 19 cozinhas, o P90 cai entre a 17ª e a 18ª, e Limeira (8,75) empurra Ibirubá (8,60) para essa posição. A variante sem Limeira (`python -I estatistica.py dezen-kempter-miranda-2018-entac`) devolve a tabela da versão 1.0 inteira, sem nenhuma diferença. Isso confirma que a semente por recorte × tipo isola a fonte nova.

**baixo · casa · desde 2009:** 6 → 7 plantas, ainda sem percentil (tabela abaixo).

**apartamento · mercado · urbano: passou de n ≥ 10.** Com Natal, o recorte vai de 4 para 19 plantas e de 2 para 3 fontes. Ganham P10, P90 e IC a sala, o casal, o 2º quarto, o banheiro, a lavanderia e a varanda (13 plantas, 2 fontes). A cozinha vai de 17 para 32 plantas e de 3 para 4 fontes. **Mas 15 das 19 plantas são de uma dissertação, de uma cidade e de uma tipologia** (2 dormitórios, selecionados entre 45 e 60 m²; área construída de 48,98 a 60 m², com a planta XIV em 71,19 m²). O recorte passa no critério de força aprovado (≥ 10 plantas, ≥ 2 fontes, IC), mas uma fonte domina; a proposta de teto para a fonte dominante (pergunta 14) e suas consequências estão em [O que uma fase leria](#o-que-uma-fase-leria-proposta-não-promovido).

**Nenhum outro recorte mudou**: antes de 2009, apartamento do padrão baixo, casa de catálogo, praia e R1-N ficam iguais. O padrão baixo antes de 2009 continua com uma fonte só, porque Barcelos (PAR, 2000–2008) não abriu.

**Contexto para o recorte urbano, fora da estatística.** As médias de Kapitzky, Muniz e Cunha (2019) para o apartamento de 2 quartos com suíte de Vitória-ES (2011–2016) são: sala 13,94, casal 10,62, 2º quarto 7,90, cozinha 6,03, banheiros 2,88 e 2,81, área de serviço 2,48 e varanda 6,09 m². São parecidas com as medianas urbanas em sala (13,49), casal (10,15), 2º quarto (8,04), cozinha (5,22) e banheiro (2,63); divergem na área de serviço (1,83) e na varanda (3,00), maiores em Vitória. A fonte não declara o n da média ([Kapitzky et al. 2019](https://eventos.antac.org.br/index.php/sbqp/article/download/3139/2592/9376)). Em João Pessoa, 241 cozinhas de 2006 a 2011 vão de 2,87 a 25,70 m² ([Costa et al. 2012](https://periodicos.ifpb.edu.br/index.php/principia/article/download/151/121)).

## A amostra: 18 plantas MCMV sustentam o padrão baixo; o resto é nicho ou fonte dominante

### Quem deu dado por planta

| Fonte | Rótulo | Recorte | Plantas na estatística | Tipo de área |
|---|---|---|---|---|
| [Porangaba e Silva 2022](https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277) | [A] prim. | baixo · apartamento · MCMV Faixa 1, RM Aracaju, 2010–2014 | 8 (10 tipos; 2 cópias de casas sobrepostas excluídas) | útil |
| [Villa, Saramago e Garcia 2016](https://repositorio.ipea.gov.br/bitstream/11058/7196/1/td_2234.pdf) | [A] prim. | baixo · MCMV Faixa 1, Uberlândia, 2014 | 2 (1 casa, 1 apartamento) | rótulo da planta |
| [Rezende 2018](https://repositorio.ufjf.br/jspui/bitstream/ufjf/9220/1/carlabernardesderezende.pdf) | [A] prim. | baixo · apartamento · MCMV Faixa 1, Juiz de Fora | 1 (sala e cozinha "aproximadamente") | texto |
| [CAR-BA 2025](https://www.ba.gov.br/car/sites/site-car/files/2025-08/MEMORIAL%20DESCRITIVO%20CASA%202%20QUARTOS.pdf) | [F] prim. | baixo · casa · MCMV Rural | 1 | útil |
| [Pedro e Boueri 2010](https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151) / [2012](https://revistas.usp.br/posfau/article/download/52459/56451/65576) | [A] prim. | projeto-tipo CEF de 2009, MCMV até 3 SM | 2 (1 casa com casal **derivado [X]**, 1 apartamento) | útil |
| [Barcelos e Brandão 2017](https://periodicoscientificos.ufmt.br/ojs/index.php/eng/article/download/4752/3188/14859) | [A] prim. | baixo · casa · PMCMV, Cuiabá, fonte de 2014 | 2 ("casa" inferida [X] pelo beiral) | rótulo |
| [Gabe et al. 2018](<https://home.unicruz.edu.br/seminario/anais/anais-2018/XXIII%20SEMINARIO%20INTERINSTITUCIONAL/Ciencias%20Sociais%20e%20Humanidades/Mostra%20de%20Iniciacao%20Cientifica%20-%20TRABALHO%20COMPLETO/ANALISE%20DE%20RESIDENCIA%20FINANCIADA%20PELO%20PROGRAMA%20MINHA%20CASA%20MINHA%20VIDA%20(7155).pdf>) | [A] prim. | baixo · casa · MCMV, Ibirubá-RS, faixa não informada | 1 | rótulo |
| [Dezen-Kempter e Miranda 2018](https://eventos.antac.org.br/index.php/entac/article/download/1567/1355/4690) | [A] prim. | baixo · casa · PMCMV Faixa 1, Limeira-SP, ano não informado (3ª rodada) | 1 (casal = Quarto 1, quartos iguais) | rótulo (imagem de baixa resolução) |
| [Silva 2011, Unesp](https://repositorio.unesp.br/server/api/core/bitstreams/c19c3842-185d-4d4a-8f10-84b6d8cda8d8/content) | [A] prim. | apartamento CDHU de 2011, São José dos Campos | 1 (só cozinha e área de serviço) | texto |
| [Folz e Martucci](https://revista.fct.unesp.br/index.php/topos/article/download/2187/1993/6378) | [A] derivado [X] | apartamentos CDHU sem ano | 2 (recorte "baixo · sem ano") | cotas |
| [Reis e Lay 2002](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755) | [A] prim. | baixo · antes de 2009, COHAB/DEMHAB, RM Porto Alegre, 1980–1996 | 9 (5 apartamentos, 3 sobrados, 1 casa geminada) | projeto original |
| [Construindo Casas (imagens do Projeto Pronto)](https://construindocasas.com.br/blog/dicas/plantas-casas-terreas-3-quartos/) | [P] prim. | casa · catálogo, térreas de 3 quartos | 17 (13 normal, 4 alto) | útil provável |
| [Lopes 2025, IF Sertão-PE](https://releia.ifsertaope.edu.br/jspui/bitstream/123456789/1684/1/TCC%20-%20C%c3%81LCULO%20DOS%20COEFICIENTES%20DE%20%c3%81REA%20EQUIVALENTE%20DA%20NBR%2012721%20COM%20USO%20DA%20METODOLOGIA%20BIM.pdf) | [N] via [A] prim. | projeto-padrão R1-N da NBR 12721 | 1 | **real** (com paredes) |
| [Maia, IBAPE](<https://biblioteca.ibape-nacional.com.br/wp-content/uploads/2020/02/Workshop-Formação-de-custo-com-base-na-Norma-ABNT-NBR-12.721-Avaliação-de-custos-unitários-de-construção-para-incorporação-Tacito-Maia.pdf>) | [P] prim. | casa-exemplo de exercício, padrão indefinido | 1 (ponto isolado) | útil provável |
| [Oliveira 2014, UFC](https://repositorio.ufc.br/ri/bitstream/riufc/25103/1/2014_dis_bboliveira.pdf) | [A] prim. | apartamento · mercado · praia, Aquiraz-CE, 1998–2012 | 86 tipos de planta | útil |
| [Mendonça 2015, UFU](https://repositorio.ufu.br/bitstream/123456789/12268/1/ApartamentosMinimosContemporaneos.pdf) | [A] prim. | apartamento · mercado · urbano, Uberlândia | 3 | útil (redesenho) |
| [Lapetina 2007, USP](https://teses.usp.br/teses/disponiveis/16/16132/tde-23112010-150053/publico/Binder1.pdf) | [A] prim. | apartamento · mercado · urbano, São Paulo | 1 | útil |
| [Abascal, Silveira e Cymrot 2023](https://periodicos.ufrn.br/revprojetar/article/download/30618/16683/106326) | [A] prim. | apartamento · mercado · urbano, São Paulo, 2000–2015 | 13 (só a cozinha) | útil |
| [Macedo 2018, UFRN](https://repositorio.ufrn.br/server/api/core/bitstreams/1555dfa9-11e8-487c-9f4d-f4b331c59df6/content) | [A] prim. | apartamento · mercado · urbano, Natal-RN, 2005–2015, 2 dormitórios, "renda média" (3ª rodada) | 15 | útil (tabela do Gráfico 5) |

O script excluiu 150 registros, est.: 15 valores "de conjunto" de Reis e Lay (mais de um tipo misturado), 14 cópias do pavimento superior das casas sobrepostas de Aracaju (planta igual à do térreo), 7 extremos citados só no texto de Reis e Lay (escolhidos pelos autores, enviesam as caudas) e 114 linhas `outro` (rótulos mistos, como cozinha/lavanderia da UFC, cozinha/jantar e "varanda e/ou escritório" de Natal). O padrão baixo foi dividido em **era MCMV** (ano ≥ 2009 ou faixa declarada) e **antes de 2009**. A unidade de análise é o cômodo; dois banheiros da mesma planta contam os dois. O bootstrap reamostra **plantas**, não cômodos (2.000 réplicas, semente 20261206).

### Quantas plantas cada recorte tem

| Recorte | Plantas | Fontes | Força [X] |
|---|---|---|---|
| baixo · desde 2009 (casa + apartamento) | 18 (19 na cozinha; 14 na lavanderia) | 8 (9 na cozinha; 7 na lavanderia) | **suficiente** |
| baixo · apartamento · desde 2009 | 11 (12 na cozinha e na lavanderia) | 4 (5) | no limite |
| baixo · casa · desde 2009 | 7 | 6 | fraca |
| baixo · antes de 2009 | 9 | 1 | contexto da cauda inferior |
| casa · catálogo · normal | 13 | 1 | fonte única [P] |
| casa · catálogo · alto | 4 | 1 | insuficiente |
| R1-N (NBR 12721) | 1 | 1 | ponto de referência |
| apartamento · mercado · praia | 86 | 1 | grande, mas nicho |
| apartamento · mercado · urbano | 19 (32 na cozinha; 18 na lavanderia; 13 na varanda) | 3 (4 na cozinha; 2 na varanda) | passa no n, mas 15 plantas são de uma fonte |

### Vieses que pesam no uso

**O recorte "desde 2009" é a era do MCMV, com uma exceção.** A regra do script (ano ≥ 2009 ou faixa declarada) põe nele também o apartamento CDHU de 2011 de São José dos Campos, que só tem cozinha e área de serviço. Por isso a cozinha tem 19 plantas e 9 fontes. O nome do recorte diz a regra, e não o programa. **Não há dado das faixas 2 e 3**: todas as plantas MCMV com área por cômodo são da Faixa 1, do MCMV-Entidades ou do Rural. A exceção possível é Ibirubá, de faixa não informada. Essa casa de 55,12 m² dá o máximo do recorte em quarto (10,24), 2º quarto (9,60) e lavanderia (3,78), e a segunda maior cozinha (8,60, depois da de Limeira, 8,75); sala (10,85), banheiro (3,43) e circulação (1,09, o mínimo da casa) ficam dentro da faixa ([Gabe et al. 2018](<https://home.unicruz.edu.br/seminario/anais/anais-2018/XXIII%20SEMINARIO%20INTERINSTITUCIONAL/Ciencias%20Sociais%20e%20Humanidades/Mostra%20de%20Iniciacao%20Cientifica%20-%20TRABALHO%20COMPLETO/ANALISE%20DE%20RESIDENCIA%20FINANCIADA%20PELO%20PROGRAMA%20MINHA%20CASA%20MINHA%20VIDA%20(7155).pdf>)). **A casa MCMV tem só 7 plantas completas.** A sétima, de Limeira (Faixa 1, 395 casas, ano do contrato não informado), tem a menor sala do recorte (7,17) num vão único com a cozinha (8,75), separado só por uma linha tracejada ([Dezen-Kempter e Miranda 2018](https://eventos.antac.org.br/index.php/entac/article/download/1567/1355/4690)). Uma delas, o projeto-tipo CEF de 2009, tem o casal com glifo ambíguo nas duas publicações ("7,8" ou "7,2"). O valor de 7,2 m² é **derivado [X]**: é o único que fecha a área útil de 33,6 m² ([Pedro e Boueri 2010](https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151)).

**Três convenções do agente [X] pesam no recorte desde 2009.** (1) Quando a fonte não diz qual é o quarto de casal, o maior virou `quarto`: vale em 6 das 18 plantas (CAR-BA, Rezende, Barcelos M1 e M2, Ibirubá e Limeira, cujos quartos são iguais), e o `locator` dessas linhas diz isso. A regra puxa o casal para cima do 2º quarto, então "casal ≈ 2º quarto" é, se tanto, subestimado; trocando os seis, as medianas continuam 8,27 e 8,21 (conta do agente, refeita na versão 1.1). (2) O hall do apartamento CEF ficou como `hall`, e os halls do Baltimore como `circulacao`: o hall da CEF (1,20 m²) fica fora da estatística de circulação. (3) Plantas idênticas: as cópias "superior" das casas sobrepostas de Aracaju saíram, porque a fonte repete a mesma planta empilhada; os tipos 54 e 55 da UFC, idênticos, ficaram, porque são tipos distintos no mercado de Oliveira (2014).

**A casa de padrão normal e alto vem de uma só empresa.** São 17 casas térreas de 3 quartos do Projeto Pronto, reunidas por um blog: plantas à venda, não casas construídas, sem cidade e sem ano ([Construindo Casas](https://construindocasas.com.br/blog/dicas/plantas-casas-terreas-3-quartos/)). O padrão é inferência [X] pela área total, com cortes no ponto médio entre os projetos-padrão R1: menos de 82,5 m² é baixo, até 165,6 m² é normal e acima é alto. As plantas de 83 e 165 m² estão no limite. Rótulos, módulos e circulações se repetem, então o n efetivo é menor que 17. Nenhuma amostra acadêmica de casas de padrão normal ou alto com área por cômodo foi encontrada: as dissertações sobre condomínios publicam só totais ([Santos 2002](https://teses.usp.br/teses/disponiveis/18/18131/tde-16042026-092334/publico/Santos_Denise_ME.pdf); [Rios 2019](https://ppgau.propesp.ufpa.br/ARQUIVOS/dissertacoes/2019/Disserta%C3%A7%C3%A3o%20-%20Marylu%20Guedes%20Rios.pdf)).

**O apartamento de mercado é quase todo segunda residência de praia.** Os 86 tipos de Oliveira (2014) são de Porto das Dunas, em Aquiraz-CE. O autor diz que a cozinha ali é menor que a do apartamento urbano de primeira moradia. A cozinha e a lavanderia vêm somadas e ficaram fora como `outro`. A varanda é a soma das varandas da unidade. A unidade de análise é o tipo de planta, sem peso pelo número de apartamentos ([Oliveira 2014](https://repositorio.ufc.br/ri/bitstream/riufc/25103/1/2014_dis_bboliveira.pdf)). **O apartamento urbano tem 19 plantas, 15 delas de Natal** (mais 3 de Uberlândia e 1 de São Paulo). As 15 de Macedo são todas de 2 dormitórios (14 com suíte), selecionadas entre 45 e 60 m² (área construída de 48,98 a 71,19 m²), lançadas de 2005 a 2015 para o "público de renda média"; a autora diz que o estudo "não define a classe social", e o padrão `normal` é mapeamento do agente [X]. A unidade é a planta (I a XV; 16 empreendimentos, dois com a mesma planta), sem ano por planta. A soma dos cômodos fica de 0 a 3,81 m² abaixo da área útil do Quadro 22 da fonte, coerente com circulação e hall que a tabela não lista ([Macedo 2018](https://repositorio.ufrn.br/server/api/core/bitstreams/1555dfa9-11e8-487c-9f4d-f4b331c59df6/content)). Por isso, o recorte urbano é, hoje, quase só o apartamento compacto de 2 dormitórios de Natal. Dois apartamentos de Mendonça foram escolhidos de propósito entre os de menor área útil da tipologia. A cozinha urbana soma 32 plantas: 15 de Natal e 13 de uma só construtora paulistana ([Abascal et al. 2023](https://periodicos.ufrn.br/revprojetar/article/download/30618/16683/106326)).

**Área real e área útil não se comparam direto.** O R1-N, redesenhado por Lopes (2025), mede cada cômodo com a parede externa inteira e metade da parede interna (área real). A soma dá 107,56 m², contra 106,44 m² no quadro oficial. A varanda de 28,48 m² inclui o abrigo do automóvel ([Lopes 2025](https://releia.ifsertaope.edu.br/jspui/bitstream/123456789/1684/1/TCC%20-%20C%c3%81LCULO%20DOS%20COEFICIENTES%20DE%20%c3%81REA%20EQUIVALENTE%20DA%20NBR%2012721%20COM%20USO%20DA%20METODOLOGIA%20BIM.pdf)). O catálogo e quase todas as fontes acadêmicas usam área útil. Nas casas do catálogo comercial (Construindo Casas), a soma dos cômodos rotulados dividida pela área total vai de 0,70 a 0,91, o que é coerente com área útil [X]; a soma inclui alguns espaços externos marcados `outro` (hall externo, circulação junto à piscina), o que infla um pouco a razão. O desconto de parede de um quarto (cerca de 1 m², estimativa da nota) é [X] e não virou dado.

**Leituras frágeis registradas nas notas.** Elvan Silva (1982) só foi lido via duas fontes secundárias, que divergem (seção seguinte). Reis e Lay dão 5,8 m² no texto para o dorm. 3 de Guajuviras; o 5,08 m² da tabela é o valor do conjunto, com tipos misturados, e ficou fora da estatística. Carolino atribui a Belo Horizonte o apartamento que a fonte primária situa em Uberlândia; vale a primária. O texto LNEC de 2011 (Boueri Filho, Pedro e Scoaris) não abriu: o repositório devolveu HTTP 500 nas três rodadas. Dois trechos de busca dão áreas para essa planta; eles divergem entre si na sala e divergem da planta CEF de 2009 que foi aberta. **Esses valores não foram verificados e não entram em nenhuma tabela** ([LNEC](https://repositorio.lnec.pt/bitstream/123456789/1003015/1/Cn04%20-%20An%c3%a1lise%20das%20exig%c3%aancias%20de%20%c3%a1rea%20aplic%c3%a1veis%20%c3%a0s%20habita%c3%a7%c3%b5es%20do%20programa%20MCMV.pdf)).

## As distribuições por recorte

Todas as tabelas são cópia de [estatistica.md](<notes/Áreas por cômodo/estatistica.md>) (est.), sem a média e o desvio padrão, que estão lá. **"—"** em P10, P90 e no IC tem duas causas. Os percentis só são calculados com n ≥ 10. O IC só é calculado com ≥ 10 plantas: com 10 cômodos em 9 plantas, sai o percentil e não sai o intervalo. O mínimo, a mediana e o máximo aparecem sempre.

**Como ler o P10 com amostra pequena.** Pelo método linear (tipo 7 de Hyndman e Fan), com n = 10 o P10 cai entre o 1º e o 2º menor valor; com n = 11, é o próprio 2º menor; com n de 12 a 20, cai entre o 2º e o 3º. No casal MCMV (n = 18), o P10 de 7,42 fica entre 7,32 (Baltimore) e 7,47 (Jardim Sucupira). O limite inferior do IC do P10 coincide com o mínimo observado em quase todas as linhas, porque, em mais de 2,5 % das réplicas, a menor planta é sorteada repetida e o P10 da réplica vira o próprio mínimo. Com essa amostra, **o P10 é "o segundo menor caso", não um mínimo estável**.

### baixo · desde 2009 (casa + apartamento): a referência principal do padrão baixo

| tipo | n | plantas | fontes | mín | P10 | IC P10 | mediana | IC mediana | P90 | máx |
|---|---|---|---|---|---|---|---|---|---|---|
| sala | 18 | 18 | 8 | 7,17 | 9,29 | 7,17–10,52 | 10,97 | 10,26–12,32 | 15,12 | 15,22 |
| quarto | 18 | 18 | 8 | 7,20 | 7,42 | 7,20–8,00 | 8,27 | 7,97–9,22 | 9,82 | 10,24 |
| quarto_solteiro | 19 | 18 | 8 | 6,60 | 7,42 | 6,60–8,00 | 8,21 | 7,87–8,40 | 8,91 | 9,60 |
| cozinha | 19 | 19 | 9 | 3,90 | 3,95 | 3,90–4,50 | 5,07 | 4,50–5,61 | 6,92 | 8,75 |
| banheiro | 18 | 18 | 8 | 2,04 | 2,29 | 2,04–2,74 | 2,96 | 2,50–3,71 | 4,09 | 4,52 |
| lavanderia | 14 | 14 | 7 | 1,38 | 1,51 | 1,38–1,88 | 2,02 | 1,69–2,33 | 3,06 | 3,78 |
| circulacao | 15 | 14 | 6 | 0,94 | 1,19 | 0,94–1,77 | 1,81 | 1,46–2,76 | 3,14 | 4,98 |
| varanda | 1 | 1 | 1 | 4,90 | — | — | 4,90 | — | — | 4,90 |

**Sensibilidade a Ibirubá** (variante `python -I estatistica.py gabe-unicruz-2018`, que tira só essa casa e não grava arquivos; refeita na versão 1.1). As medianas quase não mudam: sala 10,97 → 11,00, casal 8,27 → 8,26, 2º quarto 8,21 → 8,20, cozinha 5,07 → 5,04, banheiro 2,96 → 2,91, lavanderia 2,02 → 2,00. O P10 mexe no máximo 0,03 (sala 9,29 → 9,26); a circulação sobe de 1,19 para 1,38, porque Ibirubá tem a menor circulação de casa. Quem muda é o P90: casal 9,82 → 9,68, 2º quarto 8,91 → 8,69, cozinha 6,92 → 6,04, lavanderia 3,06 → 2,95; o do banheiro sobe de 4,09 para 4,10. Ibirubá pesa no topo da faixa, não no alvo nem no piso.

**Sensibilidade a Limeira** (`python -I estatistica.py dezen-kempter-miranda-2018-entac`): devolve exatamente a tabela da versão 1.0 (17 plantas; sala 9,10 / 9,51 / 11,00; cozinha P90 6,04).

### baixo · apartamento · desde 2009

| tipo | n | plantas | fontes | mín | P10 | IC P10 | mediana | IC mediana | P90 | máx |
|---|---|---|---|---|---|---|---|---|---|---|
| sala | 11 | 11 | 4 | 10,00 | 10,52 | 10,00–11,00 | 11,00 | 10,89–15,12 | 15,12 | 15,22 |
| quarto | 11 | 11 | 4 | 7,32 | 7,80 | 7,32–8,04 | 8,26 | 7,95–9,17 | 9,60 | 9,86 |
| quarto_solteiro | 12 | 11 | 4 | 6,60 | 7,60 | 6,60–8,00 | 8,12 | 7,70–8,32 | 8,76 | 9,35 |
| cozinha | 12 | 12 | 5 | 3,90 | 3,95 | 3,90–4,54 | 4,94 | 4,16–5,66 | 5,85 | 6,50 |
| banheiro | 11 | 11 | 4 | 2,04 | 2,26 | 2,04–2,89 | 2,89 | 2,40–3,66 | 3,77 | 3,86 |
| lavanderia | 12 | 12 | 5 | 1,38 | 1,50 | 1,38–1,85 | 1,98 | 1,57–2,28 | 3,01 | 3,06 |
| circulacao | 10 | 9 | 2 | 0,94 | 1,41 | — | 1,85 | — | 3,31 | 4,98 |

Oito das 11 plantas são de Aracaju, de uma só fonte. A mediana da sala tem IC de 10,89 a 15,12: 6 das 11 salas ficam entre 10,00 e 11,00 m², e três tipos de Aracaju têm 15,12 e 15,22 m² ([Porangaba e Silva 2022](https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277)).

### baixo · casa · desde 2009

| tipo | n | plantas | fontes | mín | P10 | IC P10 | mediana | IC mediana | P90 | máx |
|---|---|---|---|---|---|---|---|---|---|---|
| sala | 7 | 7 | 6 | 7,17 | — | — | 9,61 | — | — | 13,34 |
| quarto | 7 | 7 | 6 | 7,20 | — | — | 8,76 | — | — | 10,24 |
| quarto_solteiro | 7 | 7 | 6 | 7,20 | — | — | 8,32 | — | — | 9,60 |
| cozinha | 7 | 7 | 6 | 4,27 | — | — | 5,40 | — | — | 8,75 |
| banheiro | 7 | 7 | 6 | 2,30 | — | — | 3,43 | — | — | 4,52 |
| lavanderia | 2 | 2 | 2 | 2,13 | — | — | 2,96 | — | — | 3,78 |
| circulacao | 5 | 5 | 4 | 1,09 | — | — | 1,64 | — | — | 3,14 |
| varanda | 1 | 1 | 1 | 4,90 | — | — | 4,90 | — | — | 4,90 |

Com n = 7 não há percentil. O mínimo da sala (7,17) e o máximo da cozinha (8,75) e da circulação (3,14) são de Limeira. O mínimo do casal (7,20, derivado) é do projeto-tipo CEF de 2009. O máximo do quarto e do 2º quarto é de Ibirubá. A lavanderia tem 2 casos, porque a área de serviço do Jardim Sucupira é externa e não tem rótulo ([Villa et al. 2016](https://repositorio.ipea.gov.br/bitstream/11058/7196/1/td_2234.pdf)).

### baixo · antes de 2009 (COHAB/DEMHAB, 1980–1996): contexto da cauda inferior

| tipo | n | plantas | fontes | mín | P10 | IC P10 | mediana | IC mediana | P90 | máx |
|---|---|---|---|---|---|---|---|---|---|---|
| sala | 9 | 9 | 1 | 7,87 | — | — | 9,24 | — | — | 9,90 |
| quarto | 9 | 9 | 1 | 5,60 | — | — | 7,67 | — | — | 9,12 |
| quarto_solteiro | 10 | 9 | 1 | 5,60 | 5,60 | — | 7,35 | — | 7,93 | 8,43 |
| cozinha | 9 | 9 | 1 | 2,22 | — | — | 3,96 | — | — | 5,06 |
| banheiro | 9 | 9 | 1 | 1,80 | — | — | 2,39 | — | — | 2,52 |
| lavanderia | 5 | 5 | 1 | 1,20 | — | — | 1,80 | — | — | 2,17 |
| circulacao | 8 | 8 | 1 | 0,90 | — | — | 1,44 | — | — | 2,26 |

Todas as plantas são de Reis e Lay. Os mínimos de quarto, cozinha e banheiro são das casas geminadas da Restinga (1980), onde, segundo os autores, o dormitório não comporta um armário de 60 cm e a cozinha não acomoda uma geladeira ([Reis e Lay](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755)). Em todos os tipos, a mediana fica abaixo da do MCMV. Esse salto justifica não misturar os períodos: o recorte "baixo · todos" existe em estatistica.md, mas não é recomendado.

### casa · catálogo · normal (13 casas, uma empresa, [P])

| tipo | n | plantas | fontes | mín | P10 | IC P10 | mediana | IC mediana | P90 | máx |
|---|---|---|---|---|---|---|---|---|---|---|
| sala | 13 | 13 | 1 | 7,91 | 12,04 | 7,91–15,67 | 17,80 | 13,60–22,00 | 25,11 | 29,60 |
| quarto | 13 | 13 | 1 | 8,05 | 10,12 | 8,05–10,98 | 11,48 | 10,38–13,36 | 14,79 | 18,03 |
| quarto_solteiro | 26 | 13 | 1 | 8,04 | 8,16 | 8,08–8,54 | 9,35 | 8,54–9,97 | 11,40 | 12,73 |
| cozinha | 9 | 9 | 1 | 5,15 | — | — | 11,31 | — | — | 21,84 |
| banheiro | 25 | 13 | 1 | 2,40 | 3,27 | 2,40–3,40 | 3,88 | 3,66–4,27 | 4,79 | 5,85 |
| lavanderia | 3 | 3 | 1 | 4,20 | — | — | 4,32 | — | — | 4,98 |
| circulacao | 14 | 13 | 1 | 2,90 | 3,02 | 2,90–3,55 | 4,06 | 3,35–5,85 | 8,68 | 11,64 |
| garagem | 13 | 13 | 1 | 13,44 | 14,42 | 13,44–20,21 | 23,75 | 17,13–31,29 | 33,38 | 36,35 |
| varanda | 2 | 2 | 1 | 7,71 | — | — | 8,56 | — | — | 9,42 |
| lavabo | 2 | 2 | 1 | 1,80 | — | — | 1,85 | — | — | 1,91 |
| closet | 1 | 1 | 1 | 3,87 | — | — | 3,87 | — | — | 3,87 |

A cozinha tem n = 9 porque as "cozinhas/jantar" foram para `outro`, para não inflar o tipo. A sala de jantar separada (`sala_jantar`, 4 casos, mediana 15,10) não está na tabela.

### casa · catálogo · alto (4 casas, uma empresa, [P])

| tipo | n | plantas | fontes | mín | P10 | IC P10 | mediana | IC mediana | P90 | máx |
|---|---|---|---|---|---|---|---|---|---|---|
| sala | 4 | 4 | 1 | 16,45 | — | — | 16,93 | — | — | 21,40 |
| quarto | 4 | 4 | 1 | 12,63 | — | — | 16,55 | — | — | 23,20 |
| quarto_solteiro | 8 | 4 | 1 | 9,56 | — | — | 12,73 | — | — | 15,09 |
| cozinha | 4 | 4 | 1 | 8,02 | — | — | 13,13 | — | — | 19,35 |
| banheiro | 11 | 4 | 1 | 2,45 | 3,75 | — | 4,12 | — | 5,17 | 5,19 |
| lavanderia | 4 | 4 | 1 | 3,81 | — | — | 7,04 | — | — | 8,36 |
| circulacao | 7 | 4 | 1 | 1,77 | — | — | 4,64 | — | — | 12,27 |
| garagem | 4 | 4 | 1 | 20,20 | — | — | 33,75 | — | — | 45,28 |
| varanda | 1 | 1 | 1 | 17,29 | — | — | 17,29 | — | — | 17,29 |
| lavabo | 4 | 3 | 1 | 1,69 | — | — | 2,51 | — | — | 2,76 |
| closet | 1 | 1 | 1 | 5,19 | — | — | 5,19 | — | — | 5,19 |

O banheiro tem P10 e P90 (11 cômodos), mas não tem IC (4 plantas). Com 4 casas, nada aqui é distribuição: são exemplos.

### R1-N (NBR 12721): um ponto, em área real

| tipo | valores | est. (mín · mediana · máx) |
|---|---|---|
| sala | 17,43 | 17,43 |
| quarto (suíte) | 11,91 | 11,91 |
| quarto_solteiro | 10,18 e 10,44 | 10,18 · 10,31 · 10,44 |
| cozinha | 8,97 | 8,97 |
| banheiro (suíte, social, empregada) | 3,61, 3,61 e 3,21 | 3,21 · 3,61 · 3,61 |
| lavanderia (área de serviço) | 5,55 | 5,55 |
| circulacao | 4,17 | 4,17 |
| varanda (com abrigo de automóvel) | 28,48 | 28,48 |

É o único dado que liga área por cômodo a um padrão de forma normativa. Mas é um ponto só, mede com parede e foi redesenhado a partir da cartilha do Sinduscon-MG (2007), que traz "só uma planta baixa" ([Lopes 2025](https://releia.ifsertaope.edu.br/jspui/bitstream/123456789/1684/1/TCC%20-%20C%c3%81LCULO%20DOS%20COEFICIENTES%20DE%20%c3%81REA%20EQUIVALENTE%20DA%20NBR%2012721%20COM%20USO%20DA%20METODOLOGIA%20BIM.pdf)). R1-B e R1-A não têm área por cômodo em fonte aberta. A casa-exemplo do IBAPE (sala 9,88; quartos 7,40 e 6,93; cozinha 5,31; banheiro 2,09) é exercício de curso, de padrão não declarado, e fica como ponto isolado.

### apartamento · mercado · praia (Aquiraz-CE, 86 tipos, uma fonte)

| tipo | n | plantas | fontes | mín | P10 | IC P10 | mediana | IC mediana | P90 | máx |
|---|---|---|---|---|---|---|---|---|---|---|
| sala | 86 | 86 | 1 | 7,78 | 13,61 | 12,50–14,74 | 19,84 | 18,02–21,18 | 28,26 | 36,37 |
| quarto | 86 | 86 | 1 | 7,83 | 9,83 | 9,40–10,20 | 11,58 | 11,09–12,04 | 14,68 | 19,17 |
| quarto_solteiro | 109 | 81 | 1 | 6,05 | 7,71 | 7,14–8,12 | 9,57 | 9,14–9,98 | 11,72 | 18,68 |
| banheiro | 193 | 86 | 1 | 1,50 | 2,15 | 1,98–2,36 | 3,09 | 3,00–3,33 | 4,42 | 7,32 |
| circulacao | 78 | 78 | 1 | 0,83 | 1,10 | 1,04–1,26 | 3,52 | 2,85–3,73 | 6,06 | 13,98 |
| varanda | 86 | 86 | 1 | 2,56 | 5,67 | 3,60–7,67 | 11,87 | 10,26–14,51 | 21,46 | 25,87 |
| lavabo | 4 | 4 | 1 | 1,44 | — | — | 1,62 | — | — | 1,82 |

Sem linha de cozinha e de lavanderia: na fonte, as duas vêm somadas. A varanda é a soma das sacadas da unidade.

### apartamento · mercado · urbano (19 plantas, 15 de Natal; cozinha com 32)

| tipo | n | plantas | fontes | mín | P10 | IC P10 | mediana | IC mediana | P90 | máx |
|---|---|---|---|---|---|---|---|---|---|---|
| sala | 19 | 19 | 3 | 10,72 | 10,85 | 10,72–11,84 | 13,49 | 11,60–14,17 | 15,03 | 21,48 |
| quarto | 19 | 19 | 3 | 7,20 | 8,19 | 7,20–9,05 | 10,15 | 9,05–10,81 | 11,31 | 14,10 |
| quarto_solteiro | 21 | 19 | 3 | 7,16 | 7,58 | 7,16–7,85 | 8,04 | 7,87–8,18 | 9,93 | 14,33 |
| cozinha | 32 | 32 | 4 | 3,26 | 3,77 | 3,64–4,27 | 5,22 | 4,45–5,69 | 7,56 | 14,32 |
| banheiro | 34 | 19 | 3 | 2,15 | 2,41 | 2,34–2,54 | 2,63 | 2,53–2,79 | 2,98 | 3,83 |
| lavanderia | 18 | 18 | 3 | 1,10 | 1,30 | 1,10–1,67 | 1,83 | 1,63–2,09 | 2,29 | 2,42 |
| circulacao | 1 | 1 | 1 | 3,39 | — | — | 3,39 | — | — | 3,39 |
| varanda | 13 | 13 | 2 | 2,61 | 2,76 | 2,61–2,91 | 3,00 | 2,82–3,11 | 3,50 | 3,64 |
| escritorio | 1 | 1 | 1 | 3,09 | — | — | 3,09 | — | — | 3,09 |

Natal pesa 15 das 19 plantas: os percentis descrevem, sobretudo, o apartamento de 2 dormitórios de renda média de uma cidade. Macedo não lista a circulação, por isso ela tem um caso só. A varanda de Natal é a única sacada da unidade (12 plantas; a planta V soma varanda e escritório num valor só e foi para `outro`). O 2º quarto máximo (14,33) é o "Quarto 01" da planta XIII, maior que a suíte (8,21) da mesma planta, como a fonte rotula. O casal mínimo (7,20) é de um apartamento MRV de 2 dormitórios em Uberlândia, com área útil constatada de 36,05 m², contra 43 a 44 m² divulgados ([Mendonça 2015](https://repositorio.ufu.br/bitstream/123456789/12268/1/ApartamentosMinimosContemporaneos.pdf)).

## Contra o catálogo: o MCMV pratica menos que o conforto, e a casa normal cabe nele

### Lado a lado

Catálogo: `data/room_types.yaml`, versão 0.3. Os valores praticados são P10 / mediana / P90 (est.); com n < 10, só a mediana.

| tipo | catálogo: mín.; conforto | baixo · desde 2009 | casa · catálogo · normal | outros recortes | leitura [X] |
|---|---|---|---|---|---|
| quarto | 7,6 (`giro-2021`); 10,0–14,0 (`logsdon-2019`) | 7,42 / 8,27 / 9,82 | 10,12 / 11,48 / 14,79 | praia 9,83 / 11,58 / 14,68; urbano 8,19 / 10,15 / 11,31 | o MCMV inteiro fica abaixo do conforto; a casa normal cabe nele; o urbano (Natal) fica na borda de baixo |
| quarto_solteiro | 6,0; 6,0–8,0 (`logsdon-2019`) | 7,42 / 8,21 / 8,91 | 8,16 / 9,35 / 11,40 | praia 7,71 / 9,57 / 11,72; urbano 7,58 / 8,04 / 9,93 | a mediana passa do teto do conforto no MCMV, na casa e na praia, e encosta nele no urbano (8,04); só antes de 2009 (7,35) fica abaixo |
| sala | largura mín. 2,40 m; 10,5–15,0 | 9,29 / 10,97 / 15,12 | 12,04 / 17,80 / 25,11 | praia 13,61 / 19,84 / 28,26; urbano 10,85 / 13,49 / 15,03 | MCMV na borda de baixo; urbano dentro; normal e praia acima do teto |
| cozinha | 3,6–10,0 | 3,95 / 5,07 / 6,92 | n = 9: mediana 11,31 | urbano 3,77 / 5,22 / 7,56 | MCMV e urbano dentro; antes de 2009 o mínimo é 2,22 |
| banheiro | 2,4–4,2 | 2,29 / 2,96 / 4,09 | 3,27 / 3,88 / 4,79 | praia 2,15 / 3,09 / 4,42; urbano 2,41 / 2,63 / 2,98 | o P10 do MCMV fica abaixo do piso do conforto; o banheiro urbano é pequeno e homogêneo |
| lavanderia | 2,1–5,4 | 1,51 / 2,02 / 3,06 | n = 3: mediana 4,32 | urbano 1,30 / 1,83 / 2,29 | as medianas do MCMV e do urbano ficam abaixo do piso do conforto |
| lavabo | 1,2–1,7 | — | n = 2: mediana 1,85 | praia n = 4: 1,62; alto n = 4: 2,51 | sem amostra |
| closet | 2,5; 3,0–4,0 | — | n = 1: 3,87 | alto n = 1: 5,19 | sem amostra |
| garagem | 12,5 (2,50 × 5,00 [X]) | — | 14,42 / 23,75 / 33,38 | alto n = 4: 33,75 | todas acima do mínimo; a mediana reflete garagens de 2 vagas [X] |
| varanda | 1,5 (MCMV, "em apartamentos") | n = 1: 4,90 (casa rural) | n = 2: 8,56 | praia 5,67 / 11,87 / 21,46; urbano 2,76 / 3,00 / 3,50 | sem amostra de padrão baixo urbano; a sacada urbana de Natal fica em 3 m² |

### Fatos

**Três casais MCMV reais ficam abaixo do mínimo de 7,6 m² do catálogo**: 7,20 (casa do projeto-tipo CEF, derivado [X]), 7,32 (apartamento Baltimore, Uberlândia) e 7,47 (casa Jardim Sucupira, Uberlândia). São 3 das 18 plantas [X, contagem]. O P10 do recorte (7,42) também fica abaixo ([Villa et al. 2016](https://repositorio.ipea.gov.br/bitstream/11058/7196/1/td_2234.pdf); [Pedro e Boueri 2010](https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151)). Fora do MCMV, o mesmo ocorre no apartamento MRV de mercado (7,20), no Guajuviras-blocos de 1987 (7,2), no sobrado Santo Alfredo/São Jorge (7,05) e na Restinga (5,60). A nota da própria fonte `giro-2021` no catálogo menciona um "dormitório de casal de 7,62 m² resultante num MCMV real", segundo a nota de pesquisa. As notas também registram, em fonte secundária, que as especificações do MCMV não fixam área por cômodo, só área total e mobiliário ([dissertação FAUP 2019](https://repositorio-aberto.up.pt/bitstream/10216/124257/2/367444.pdf); [Pedro e Boueri 2010](https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151)).

**No MCMV, casal e 2º quarto quase não diferem.** As medianas são 8,27 e 8,21 m² (est.). Os autores de Aracaju observam que o casal tem "área útil igual ou maior" que a do 2º quarto ([Porangaba e Silva 2022](https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277)). Em Uberlândia, os dois quartos da casa têm 7,47 m²; em Limeira, 8,18 m². Nos outros recortes, a diferença cresce: 11,48 contra 9,35 na casa normal, 11,58 contra 9,57 no apartamento de praia, 10,15 contra 8,04 no apartamento urbano (Natal), 11,91 contra 10,18 e 10,44 no R1-N, e 16,55 contra 12,73 no alto (n = 4).

**Elvan Silva (1982) depende de qual fonte secundária se lê.** Pela versão de Porangaba e Silva, o casal com "funcionalidade completa" pede 9,92 m², o solteiro duplo 9,00, a sala 10,50, o banheiro 2,52 (ou 2,40), a cozinha 3,60 e a área de serviço 3,36. Os autores dizem que nenhum quarto dos 10 tipos de Aracaju "se aproxima" desses parâmetros ([Porangaba e Silva 2022](https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277)). No recorte desde 2009 inteiro, só Ibirubá (10,24) passa de 9,92 no casal. Pela área, porém, dois 2º quartos passam de 9,00 (9,35 em Aracaju e 9,60 em Ibirubá). A frase dos autores deve se referir às dimensões, e não só à área [X]. Pela versão de Folz e Martucci, Silva dá o dorm. 1 com 7,75, o dorm. 2 com 5,00 e a área de serviço com 2,10. Nessa versão, a maioria dos casais MCMV passa do mínimo ([Folz e Martucci](https://revista.fct.unesp.br/index.php/topos/article/download/2187/1993/6378)). Folz e Martucci explicam a divergência: Silva apresentou várias hipóteses, com áreas crescentes. O livro não foi aberto.

### Inferências [X]

**A faixa de conforto do quarto (10,0–14,0) descreve a casa de padrão normal, não o MCMV.** O P10–P90 da casa normal (10,12–14,79) e o do apartamento de praia (9,83–14,68) quase coincidem com ela. O P90 do MCMV (9,82) fica abaixo do piso dessa faixa. O apartamento urbano, quase todo Natal (8,19–11,31, mediana 10,15), fica no meio do caminho: a mediana entra na faixa, o P10 não. Como alvo único, ela empurraria o padrão baixo para cima do que se pratica.

**A faixa de conforto do 2º quarto (6,0–8,0) fica abaixo da prática do MCMV e da casa de catálogo.** As medianas são 8,21 (MCMV), 9,35 (normal) e 12,73 (alto, n = 4); o apartamento urbano encosta no teto (8,04), e só o período antes de 2009 (7,35) fica dentro dela. No MCMV, o 2º quarto costuma ser "duplo" (duas camas), e a fonte do catálogo pode tratar de quarto de uma cama. A hipótese não foi conferida em Logsdon.

**A sala de 7,7 m² que motivou a DEC-0174 fica abaixo do P10 de todos os recortes, mas não abaixo de todas as salas.** Na versão 1.0, ela ficava abaixo do mínimo de cada recorte. A sala MCMV de Limeira (7,17), lida na terceira rodada, fica abaixo dela; essa sala divide o vão com uma cozinha de 8,75 m². Os mínimos agora são 7,17 no MCMV, 7,87 antes de 2009, 7,91 na casa normal, 7,78 na praia e 10,72 no urbano; os P10 são 9,29 no MCMV, 8,83 no baixo de todos os períodos (antes de 2009 sozinho não tem P10), 12,04 na casa normal, 13,61 na praia e 10,85 no urbano. A DEC-0174 a trata como preferência. Com estes dados, o programa pode dizer ao usuário "abaixo de quase todas as salas observadas" sem bloquear; a frase "abaixo de todas" já não vale para o padrão baixo.

**Banheiro e lavanderia do MCMV ficam na borda de baixo do conforto.** O P10 do banheiro (2,29) e a mediana da lavanderia (2,02) ficam abaixo dos pisos de 2,4 e 2,1 m². No apartamento urbano, a lavanderia também fica abaixo (mediana 1,83).

**As referências de programa não são prática e não entram na série.** Duas aparecem nas notas: as exigências do MCMV por conjunto de compartimentos (quartos 16,0; sala, cozinha e roupa 14,4; total 35,6 m², com coluna atribuída [X] num texto desalinhado) e os valores mínimo / regular / recomendável do PAR (Buzzar e Fabrício, sec.). São exigências ou recomendações. Pela DEC-0108, ficam fora da série do praticado ([Pedro e Boueri 2010](https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151); [Barcelos e Brandão 2017](https://periodicoscientificos.ufmt.br/ojs/index.php/eng/article/download/4752/3188/14859)).

## Agregados publicados: só contexto, fora da estatística

Os números de Belém, de Brandão e de Reis e Lay estão nos `*-summary.csv` de [raw-data/](<notes/Áreas por cômodo/raw-data/>); os de São Paulo e João Pessoa, nas notas. Foram publicados pelos autores e não entram no script, porque medem outra coisa (setor, suíte com banheiro, moradia reformada) ou não trazem a planta.

**Belém, setores de 137 apartamentos (2005–2017).** É a única fonte com média, desvio, mínimo e máximo, mas por **setor**, não por cômodo. Médias (DP; mín.–máx.): área total 111,05 (51,74; 42,88–302,85); social 45,01 (24,99; 13,85–135,17); íntimo 48,54 (20,23; 15,69–123,83); serviço 17,50 (8,39; 5,59–43,85). O setor social inclui sacada e lavabo; o íntimo inclui banheiros e circulação. De 2005 a 2017, a área total média subiu 40,08 %; a autora atribui parte ao mix de tipologias. A renda per capita da UDH não foi significativa para nenhuma área ([Silva 2024](https://www.ppgec.propesp.ufpa.br/ARQUIVOS/dissertacoes/2024/LUANNE%20TORRES%20SILVA.pdf)).

**Suíte principal de Brandão (2002).** Na amostra do cluster (n = 1.942, apartamentos de até 225 m², 1995–2000), a área da suíte principal tem média 17,19, DP 10,49, mínimo 0 e máximo 49,85 m². **O mínimo 0 sugere [X] que os apartamentos sem suíte entram com zero** (a fonte não diz), o que puxaria a média para baixo. A Tabela B.8, com 103 apartamentos de 116,5 a 123,6 m², não tem zeros: média 21,9, DP 3,50, 14,0–32,1 m². A "suíte" soma quarto, banheiro e, às vezes, closet e sacada. Não é o `quarto` do catálogo. Pelos P25–P75 dos grupos, a suíte vai de 15–20 m² nos grupos de 2 e 3 quartos até cerca de 85 m², e de 26–33 a 30–36 m² nos três grupos acima de 165 m² ([Brandão 2002](https://repositorio.ufsc.br/bitstream/handle/123456789/106529/188333.pdf?sequence=1&isAllowed=y)).

**Reis e Lay: moradias ocupadas, depois das reformas.** As médias medem a área **depois** das mudanças feitas pelos moradores, e só entre as moradias que têm a peça. O dorm. 1 subiu de 7,62 para 13,1 m² (João Vedana) e de 5,60 para 10 m² (Restinga). A cozinha das casas do Costa e Silva subiu de 3,66 para 8,4 m². A área útil das casas cresceu de 162,74 % a 230,19 %, contra 3,3 % a 15,1 % nos apartamentos. Na Restinga, foi de 26,27 para 86,74 m² ([Reis e Lay](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755)). É preferência revelada no padrão baixo [X]: a casa social é entregue como embrião, e a família a amplia.

**São Paulo: cozinhas encolhendo e totais estáveis.** Numa construtora paulistana, as cozinhas tinham de 7 a 14 m² até 2005 e ficaram entre 4 e 6 m² a partir de 2007, lineares e muitas vezes abertas ([Abascal et al. 2023](https://periodicos.ufrn.br/revprojetar/article/download/30618/16683/106326)). Nos dados da Embraesp, os apartamentos de 2 e 3 dormitórios mantiveram, de 2000 a 2007, cerca de 60 e 90 m² de área total ([Queiroz e Tramontano 2009](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/7413/5486/30455)). Em João Pessoa, Carolino dá médias aproximadas por década, como a cozinha de "cerca de 14 m²" nos anos 1980 e de 8 a 11 m² num grupo dos anos 1990 ([Carolino 2018](https://repositorio.ufpb.br/jspui/bitstream/123456789/19919/1/AlineDaSilvaCarolino_Dissert.pdf)).

## O que uma fase leria (proposta, não promovido)

Tudo nesta seção é proposta [X]. Nada foi promovido para `data/`.

**Critério de força [X].** Um recorte × tipo só vira alvo se tiver ≥ 10 plantas, ≥ 2 fontes independentes e IC calculado. Só a era MCMV passa em todos os tipos centrais. A casa normal passa em n, mas tem uma fonte só. O apartamento urbano passa nos três critérios desde a terceira rodada (sala, quarto, 2º quarto, cozinha, banheiro, lavanderia e varanda), mas Natal (Macedo 2018) tem 15 das 19 plantas (79 %), 14 das 18 lavanderias e 12 das 13 varandas; na cozinha, 15 de 32 são de Natal (47 %) e 13 de uma construtora paulistana.

**Proposta [X]: teto para a fonte dominante.** Acrescentar ao critério que **nenhuma fonte tenha mais de 60 % das plantas do recorte × tipo**. O limiar foi escolhido pelo agente depois de ver os dados, e por isso é arbitrário: 50 % tiraria a lavanderia e a circulação do MCMV, onde Aracaju tem 8 de 14 plantas (57 %). Consequências, conferidas por contagem no script: (1) a era MCMV passa em todos os tipos (máximo 57 %; 44 % em sala, quartos e banheiro, 42 % na cozinha); (2) no urbano, só a cozinha passa (47 %), embora 28 das 32 plantas venham de duas fontes; (3) o apartamento do padrão baixo, sozinho, não passa (Aracaju com 67 % a 73 %); (4) casa de catálogo e praia, de fonte única, não passam. A cozinha urbana, mesmo passando, fica fora da promoção, porque a DEC-0191 promove só o padrão baixo.

**Como os números seriam usados [X].** A mediana do padrão é o **alvo sugerido** da área. A DEC-0174 fala em média; a proposta usa a mediana porque, com 10 a 20 plantas e distribuições assimétricas (a sala vai de 7,17 a 15,22 com mediana 10,97), uma planta grande desloca a média e não a mediana. A média e o desvio padrão continuam em [estatistica.md](<notes/Áreas por cômodo/estatistica.md>). O P10–P90 é a **faixa de preferência** mostrada ao usuário. O mínimo observado é **só informação** ("abaixo de todas as plantas lidas"). Os ICs ficam no arquivo para transparência, sem efeito no motor. O usuário pode pedir qualquer valor (DEC-0174). Os mínimos normativos de `room_types.yaml` continuam com sua própria regra e fonte. Um número praticado **nunca** os substitui nem vira piso (DEC-0108). O consumidor proposto, só como proposta, é o pedido (formulário ou texto livre), que preencheria alvos de área conforme o padrão escolhido. A fase que o lê fica para o responsável definir.

### Valores propostos para o padrão baixo (era MCMV, casa + apartamento)

| tipo | alvo sugerido (mediana) | faixa de preferência (P10–P90) | mín. observado (informação) | IC da mediana / do P10 | plantas · fontes |
|---|---|---|---|---|---|
| sala | 10,97 | 9,29–15,12 | 7,17 | 10,26–12,32 / 7,17–10,52 | 18 · 8 |
| quarto | 8,27 | 7,42–9,82 | 7,20 | 7,97–9,22 / 7,20–8,00 | 18 · 8 |
| quarto_solteiro | 8,21 | 7,42–8,91 | 6,60 | 7,87–8,40 / 6,60–8,00 | 18 · 8 |
| cozinha | 5,07 | 3,95–6,92 | 3,90 | 4,50–5,61 / 3,90–4,50 | 19 · 9 |
| banheiro | 2,96 | 2,29–4,09 | 2,04 | 2,50–3,71 / 2,04–2,74 | 18 · 8 |
| lavanderia | 2,02 | 1,51–3,06 | 1,38 | 1,69–2,33 / 1,38–1,88 | 14 · 7 |
| circulacao | só informação: 1,81 | 1,19–3,14 | 0,94 | 1,46–2,76 / 0,94–1,77 | 14 · 6 |

A circulação fica como informação [X], porque o motor a deriva da planta e o usuário não a escolhe.

### O que fazer nos demais recortes

| Recorte | Situação | Proposta [X] |
|---|---|---|
| baixo · apartamento · desde 2009 | 11 plantas, 4 fontes, 8 delas de Aracaju | não promover separado; o recorte junto (casa + apartamento) cobre |
| baixo · casa · desde 2009 | 7 plantas | não promover; mostrar como informação até ter n ≥ 10 (aprovado na DEC-0191) |
| baixo · antes de 2009 | 1 fonte, período anterior | não promover; citar como cauda histórica na descrição |
| casa · catálogo · normal | 13 plantas, **fonte única [P]** | manter o conforto do catálogo como padrão; guardar sala, quarto, 2º quarto, banheiro e garagem rotulados "[P] fonte única", só para exibir; cozinha (n = 9) fora |
| casa · catálogo · alto | 4 plantas | não promover; manter o conforto do catálogo |
| R1-N | 1 ponto, área real | não promover como faixa; citar na descrição do padrão normal |
| apartamento · mercado · praia | 86 tipos, 1 fonte, segunda residência | não promover agora; candidato a perfil "segunda residência" se o produto o quiser |
| apartamento · mercado · urbano | 19 plantas, 15 de Natal; cozinha com 32 | não promover como alvo; se o responsável quiser, guardar sala, quarto, 2º quarto, banheiro e cozinha rotulados "[A] fonte dominante (Natal, 2 dormitórios)", só para exibir, como a casa normal |

### Campos do arquivo proposto

Nome sugerido [X]: `data/room_areas.yaml`. Cada entrada teria: `room_type`, `recorte` (padrão, casa ou apartamento, período), `n`, `plantas`, `fontes`, `min`, `p10`, `p10_ic`, `mediana`, `mediana_ic`, `p90`, `max`, `source_ids` (os `source_id` dos CSVs, a registrar em `data/sources.yaml`), `area_tipo` (útil ou real) e `metodo` (versão do script, semente, réplicas). Os valores seriam copiados de estatistica.csv pelo processo de `data/README.md`, com teste de registro.

## Perguntas para o responsável

### Terceira rodada (versão 1.1)

| # | Pergunta | Opções | Recomendação do agente [X] |
|---|---|---|---|
| 12 | Sala (7,17) e cozinha (8,75) de Limeira dividem um vão, separadas por linha tracejada | manter os rótulos da fonte · mandar as duas para `outro` · somar como sala | **manter os rótulos**, como em Ibirubá. Sem Limeira, a tabela volta à da versão 1.0; com ela, só o mínimo e o P10 da sala e o P90 da cozinha mudam |
| 13 | Circulação de Limeira lida como 3,14 (a imagem sugere 5,14, que as cotas não comportam) | manter 3,14 · excluir a linha | **manter**: a leitura está explicada no `locator` e conferida pelas cotas (o revisor chega a 2,98–3,12 m² livres). Com 5,14, o máximo da circulação MCMV passaria de 4,98 para 5,14 e o P90 de 3,14 para cerca de 4,24 (conta do revisor); a circulação é só informação na proposta |
| 14 | Acrescentar ao critério de força um teto para a fonte dominante (proposta: nenhuma fonte com mais de 60 % das plantas do recorte × tipo; limiar escolhido depois de ver os dados) | não acrescentar (julgar caso a caso, como na versão 1.0) · teto de 60 % · outro limiar | **teto de 60 %**: o MCMV passa inteiro, o urbano passa só na cozinha (que fica fora por ser padrão normal, DEC-0191) e os recortes de fonte única não passam. Com 50 %, a lavanderia e a circulação do MCMV sairiam |
| 15 | Apartamento urbano (19 plantas, 15 de Natal) | não promover · exibir rotulado "fonte dominante", como a casa normal · promover como alvo | **não promover; exibir rotulado** só se uma fase pedir o padrão normal |
| 16 | Pedir a dissertação de Barcelos (2011) à Biblioteca da UFMT ou ao orientador, Douglas Q. Brandão | pedir · não pedir | **pedir, se for barato**: são cerca de 36 plantas PAR (2000–2008), a única chance vista de dar uma segunda fonte ao padrão baixo antes de 2009. Sem ela, a trilha segue |
| 17 | Sala/copa de 9,45 m² da planta PAR P1 (Barcelos e Brandão 2017, Tabela 7), sem cidade, ano e tipo de moradia | não incluir · incluir com `housing` vazio | **não incluir**: sem tipo e sem ano, ela cairia num recorte "sem ano" à parte; fica registrada na nota |

### Versão 1.0 (respondidas na DEC-0191)

O responsável seguiu as recomendações abaixo, salvo a pergunta 5 (o mínimo de 7,6 m² vira aviso; o M1.2 já tira o piso dos cômodos com móveis) e a 8 (sem acesso à NBR 12721:2006 nem à cartilha do Sinduscon-MG). Os números da tabela são os da versão 1.0.

| # | Pergunta | Opções | Recomendação do agente [X] |
|---|---|---|---|
| 1 | Aprovar os recortes e as exclusões do script | aprovar como está (era MCMV × antes de 2009; fora `-conjunto`, extremos do texto, cópias das sobrepostas e `outro`) · reincluir as cópias das sobrepostas (a fonte as conta como tipos) · reincluir os extremos do texto | **aprovar como está**; as cópias repetem planta e os extremos foram escolhidos pelos autores |
| 2 | Casa e apartamento juntos no padrão baixo? | juntos (17 plantas) · separados (11 e 6) · juntos, com a casa mostrada à parte como informação | **juntos, com a casa à parte como informação**; separados, a casa não tem percentil |
| 3 | Ibirubá (MCMV, faixa não informada; maior em quarto, 2º quarto, cozinha e lavanderia) | manter · excluir | **manter**: a variante sem ela (seção do recorte desde 2009) muda as medianas em até 0,04 m², baixa sobretudo o P90 (o do banheiro sobe de 3,98 para 4,01) e mexe pouco no P10; não há base para tirar uma casa real do programa |
| 4 | Casal derivado da casa CEF (7,20) | manter como derivado · excluir · usar 7,8 | **manter como derivado**; só 7,2 fecha a área útil de 33,6 m² |
| 5 | Mínimo de 7,6 m² do quarto no catálogo, com 3 casais MCMV reais abaixo. **Fato conferido no código:** o gerador o aplica como restrição dura (`generators/cpsat.py`, linhas 240–241, `a >= min_area_m2`); o validador (`validation/checks.py`, linha 118) só avisa. E o próprio `data/sources.yaml` descreve a fonte `giro-2021` como "dormitório de casal de 7,62 m² resultante num MCMV real": o piso duro é um valor **praticado** de uma planta | manter como restrição dura · virar aviso (o validador já avisa) e sair do gerador · rever a fonte `giro-2021` | **virar aviso e sair do gerador**, numa tarefa de `src/`: é um valor praticado, e a DEC-0108 diz que o praticado não vira piso e que nenhuma regra do gerador é mais rígida que a lei por padrão (as notas indicam, sec., que o MCMV não fixa área por cômodo). A tarefa precisa cobrir os outros usos de `min_area_m2`: `cpsat.py` linha 221 (menor área da trava), linha 768 (área necessária) e `scoring/score.py` linha 43 (alvo de reserva). Vale conferir os outros `min_area_m2` (`quarto_solteiro`, `closet`, `varanda`, `garagem`) pelo mesmo critério |
| 6 | O que promover e quando | só o padrão baixo agora · baixo agora e normal rotulado [P] fonte única · esperar a terceira rodada | **baixo agora**, depois desta aprovação; normal só como exibição rotulada, sem virar alvo |
| 7 | Fazer uma terceira rodada? | não · sim, curta · sim, ampla | **sim, curta**. Alvos: Barcelos (dissertação UFMT, 2011), com cerca de 36 plantas PAR de Cuiabá; o anexo 12 de Lapetina, pedido à autora; LabCidade, Kowaltowski e Palermo; apartamentos urbanos de outras capitais; o texto LNEC de 2011, quando o repositório voltar |
| 8 | O responsável tem acesso à NBR 12721:2006 ou à cartilha do Sinduscon-MG (2007)? | sim · não | se sim, registrar as áreas por cômodo de R1-B e R1-A com citação, sem copiar texto, marcadas como área real |
| 9 | Usar a estatística da suíte de Brandão? | não usar · usar a Tabela B.8 e os P25–P75 como contexto · usar a média da B.4 | **B.8 e P25–P75 só como contexto**; nunca a média da B.4, que mistura zeros |
| 10 | Apartamento de praia (Aquiraz) | não promover · perfil "segunda residência" · tratar como apartamento de mercado em geral | **não promover agora** |
| 11 | Apartamento 01 de Mendonça (MRV, R$ 140 mil em 2014), marcado `normal` | manter `normal` · trocar para `baixo` | **manter**, como a autora declara ("classe média"); hoje ele entra no recorte urbano, e com `baixo` passaria para o padrão baixo |

## Lacunas

| Prioridade | Lacuna | Por que importa | Próxima coleta |
|---|---|---|---|
| Alta | Casa de padrão normal e alto com uma só fonte [P] | sem segunda fonte, o normal não vira alvo | outros catálogos com área rotulada na imagem; plantas cotadas de condomínios (Santos 2002, Rios 2019), derivadas [X] |
| Alta | Apartamento urbano com 19 plantas, 15 de Natal | sem segunda fonte forte, o urbano não vira alvo | dissertações de APO com quadro de áreas em outras capitais; plantas cotadas de Curitiba (Vianna, USP), derivadas [X]; o anexo 12 de Lapetina não está publicado (só pedindo à autora) |
| Alta | Faixas 2 e 3 do MCMV e Casa Verde e Amarela | o padrão "baixo" é só Faixa 1; o médio-baixo não tem dado | memoriais de loteamentos econômicos; anúncios |
| Média | Casa MCMV com 7 plantas | o recorte casa não tem percentil | especificação CAIXA "casa 38 m²" (servidor fora do ar); LNEC 2011 (fechado nas três rodadas); dissertações da UFMT sobre o PMCMV em Cuiabá (Costa 2015, não verificada) |
| Média | Padrão baixo antes de 2009 com uma fonte | a cauda histórica é só Porto Alegre | Barcelos 2011 (PAR, Cuiabá; não está online, pergunta 16) |
| Média | R1-B e R1-A sem área por cômodo | o padrão normativo fica só com o R1-N | sem caminho aberto: o responsável não tem a NBR 12721:2006 nem a cartilha (DEC-0191) |
| Média | Peso da UFC por unidades (Apêndice A não transcrito) | o tipo de planta pesa igual, com 1 ou 100 unidades | transcrever o Apêndice A de Oliveira (2014) |
| Média | Sobrados e casas de 2 e de 4+ quartos de mercado | o catálogo só tem térreas de 3 quartos | catálogos e projetos de sobrado com quadro de áreas |
| Baixa | Norte sem dado por cômodo; Nordeste e Sul pesam mais no padrão baixo | viés regional | APOs de HIS no Norte |
| Baixa | Elvan Silva (1982) em primeira mão | as fontes secundárias divergem | o livro |
| Baixa | Studios e compactos (até 35 m²) | tipologia ausente | dissertações sobre compactos |

## Fontes

| Fonte | URL | Rótulo | Leitura | O que deu |
|---|---|---|---|---|
| Porangaba e Silva, *Projetar* (2022) | https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277 | [A] | prim. (tabela em imagem) | 10 tipos MCMV Faixa 1 com área por cômodo; Silva (1982), sec. |
| Villa, Saramago e Garcia, IPEA TD 2234 (2016) | https://repositorio.ipea.gov.br/bitstream/11058/7196/1/td_2234.pdf | [A] | prim. (rótulos das plantas) | 1 casa e 1 apartamento MCMV Faixa 1 |
| Rezende, dissertação UFJF (2018) | https://repositorio.ufjf.br/jspui/bitstream/ufjf/9220/1/carlabernardesderezende.pdf | [A] | prim. (texto) | 1 UH MCMV Faixa 1 |
| CAR-BA, memorial casa 2 quartos (2025) | https://www.ba.gov.br/car/sites/site-car/files/2025-08/MEMORIAL%20DESCRITIVO%20CASA%202%20QUARTOS.pdf | [F] | prim. | 1 casa MCMV Rural |
| Pedro e Boueri, 1.º CIHEL (2010), cópia TU Delft | https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151 | [A] | prim. (figuras renderizadas) | casa e apartamento do projeto-tipo CEF 2009; exigências MCMV por conjunto |
| Pedro e Boueri Filho, *Pós* FAU-USP (2012) | https://revistas.usp.br/posfau/article/download/52459/56451/65576 | [A] | prim. | confirma a casa CEF 2009 e o glifo ambíguo |
| Barcelos e Brandão, *E&S* (2017) | https://periodicoscientificos.ufmt.br/ojs/index.php/eng/article/download/4752/3188/14859 | [A] | prim. (figuras renderizadas) | 2 casas PMCMV; referências PAR, sec. |
| Gabe et al., Unicruz (2018) | <https://home.unicruz.edu.br/seminario/anais/anais-2018/XXIII%20SEMINARIO%20INTERINSTITUCIONAL/Ciencias%20Sociais%20e%20Humanidades/Mostra%20de%20Iniciacao%20Cientifica%20-%20TRABALHO%20COMPLETO/ANALISE%20DE%20RESIDENCIA%20FINANCIADA%20PELO%20PROGRAMA%20MINHA%20CASA%20MINHA%20VIDA%20(7155).pdf> | [A] | prim. | 1 casa MCMV, Ibirubá |
| Silva, TCC Unesp (2011) | https://repositorio.unesp.br/server/api/core/bitstreams/c19c3842-185d-4d4a-8f10-84b6d8cda8d8/content | [A] | prim. | cozinha e área de serviço de 1 apartamento CDHU |
| Folz e Martucci, *Topos* | https://revista.fct.unesp.br/index.php/topos/article/download/2187/1993/6378 | [A] | prim.; derivado [X] | 2 apartamentos CDHU; Silva (1982) e outros mínimos, sec. |
| Reis e Lay, *Ambiente Construído* (2002) | https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755 | [A] | prim. (tabelas em imagem) | 9 plantas COHAB/DEMHAB; médias das moradias ocupadas |
| Dissertação FAUP (2019) | https://repositorio-aberto.up.pt/bitstream/10216/124257/2/367444.pdf | [A] | prim. (texto) | o MCMV não fixa área por cômodo; áreas totais |
| Logsdon et al., *Arquitetura Revista* (2019) | https://www.redalyc.org/journal/1936/193660602001/193660602001.pdf | [A] | prim. (busca no texto) | só mínimos e mobiliário; nenhuma planta real |
| Construindo Casas (imagens do Projeto Pronto) | https://construindocasas.com.br/blog/dicas/plantas-casas-terreas-3-quartos/ | [P] | prim. (17 imagens) | 210 cômodos de 17 casas térreas |
| Lopes, TCC IF Sertão-PE (2025) | https://releia.ifsertaope.edu.br/jspui/bitstream/123456789/1684/1/TCC%20-%20C%c3%81LCULO%20DOS%20COEFICIENTES%20DE%20%c3%81REA%20EQUIVALENTE%20DA%20NBR%2012721%20COM%20USO%20DA%20METODOLOGIA%20BIM.pdf | [N] via [A] | prim. | 11 espaços do R1-N (área real); totais de R1-B, R1-N e R1-A |
| Maia, Workshop NBR 12.721, IBAPE | <https://biblioteca.ibape-nacional.com.br/wp-content/uploads/2020/02/Workshop-Formação-de-custo-com-base-na-Norma-ABNT-NBR-12.721-Avaliação-de-custos-unitários-de-construção-para-incorporação-Tacito-Maia.pdf> | [N] via [P] | prim. (slides) | totais dos projetos-padrão; casa-exemplo |
| Santos, dissertação USP São Carlos (2002) | https://teses.usp.br/teses/disponiveis/18/18131/tde-16042026-092334/publico/Santos_Denise_ME.pdf | [A] | prim. | 113 plantas de condomínios; só tipologia e totais |
| Rios, dissertação UFPA (2019) | https://ppgau.propesp.ufpa.br/ARQUIVOS/dissertacoes/2019/Disserta%C3%A7%C3%A3o%20-%20Marylu%20Guedes%20Rios.pdf | [A] | prim. | totais de casas em Belém; sem área por cômodo |
| Oliveira, dissertação UFC (2014) | https://repositorio.ufc.br/ri/bitstream/riufc/25103/1/2014_dis_bboliveira.pdf | [A] | prim. (Apêndice B em imagem, conferido por somas) | 86 tipos, 740 valores |
| Mendonça, dissertação UFU (2015) | https://repositorio.ufu.br/bitstream/123456789/12268/1/ApartamentosMinimosContemporaneos.pdf | [A] | prim. | 3 apartamentos |
| Lapetina, dissertação FAU-USP (2007; publ. 2010) | https://teses.usp.br/teses/disponiveis/16/16132/tde-23112010-150053/publico/Binder1.pdf | [A] | prim. (Tabela 21 em imagem) | 1 apartamento; as outras 19 tabelas ficaram no anexo digital |
| Abascal, Silveira e Cymrot, *Projetar* (2023) | https://periodicos.ufrn.br/revprojetar/article/download/30618/16683/106326 | [A] | prim. | 13 cozinhas, São Paulo |
| Silva, dissertação UFPA (2024) | https://www.ppgec.propesp.ufpa.br/ARQUIVOS/dissertacoes/2024/LUANNE%20TORRES%20SILVA.pdf | [A] | prim. | setores de 137 apartamentos: média, DP, mín., máx. |
| Brandão, tese UFSC (2002) | https://repositorio.ufsc.br/bitstream/handle/123456789/106529/188333.pdf?sequence=1&isAllowed=y | [A] | prim. (tabelas em imagem) | suíte principal (n = 1.942 e n = 103); P25–P75 por grupo |
| Brandão, *Ambiente Construído* (2003) | https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3441/1855/11807 | [A] | prim. | tipologias e área total; sem cômodo |
| Queiroz e Tramontano, *Ambiente Construído* (2009) | https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/7413/5486/30455 | [A] | prim. | área total em São Paulo |
| Carolino, dissertação UFPB (2018) | https://repositorio.ufpb.br/jspui/bitstream/123456789/19919/1/AlineDaSilvaCarolino_Dissert.pdf | [A] | prim. | médias aproximadas por década, João Pessoa |
| Giusti, TCC UFPA (2024) | https://www.bdm.ufpa.br/bitstreams/ab96df7b-9789-4022-a8af-b50fbb7ed7d6/download | [A] | prim. | só setores; fora do CSV |
| Kalervo et al., CubiCasa5K (2019) | https://arxiv.org/abs/1904.01920 | [A] estrangeiro | prim. | contagens; sem área por tipo |
| Dezen-Kempter e Miranda, ENTAC 2018 (Unicamp FT) | https://eventos.antac.org.br/index.php/entac/article/download/1567/1355/4690 | [A] | prim. (Fig. 1 renderizada a 600 dpi) | 1 casa PMCMV Faixa 1, Limeira (3ª rodada) |
| Macedo, dissertação UFRN (2018) | https://repositorio.ufrn.br/server/api/core/bitstreams/1555dfa9-11e8-487c-9f4d-f4b331c59df6/content | [A] | prim. (tabela do Gráfico 5, imagem) | 15 apartamentos de 2 dormitórios, Natal (3ª rodada) |
| Kapitzky, Muniz e Cunha, VI SBQP (2019) | https://eventos.antac.org.br/index.php/sbqp/article/download/3139/2592/9376 | [A] | prim. (Tabela 2, imagem) | médias por cômodo, Vitória-ES; só no resumo |
| Costa et al., *Principia* (IFPB) n. 21 (2012) | https://periodicos.ifpb.edu.br/index.php/principia/article/download/151/121 | [A] | prim. | mín. e máx. de 241 cozinhas, João Pessoa; só no resumo |
| Barcelos, dissertação UFMT (2011) | catálogo CAPES, id 2011950001019022P5 (sem arquivo) | [A] | **não abriu** (sem texto online) | nada usado |
| LabCidade, Pesquisa MCMV 2014, relatório final | https://labcidade.fau.usp.br/download/PDF/2014_Pesquisa_MCMV_Relatorio_Final.pdf | [A] | **não abriu** (HTTP 404) | nada usado |
| Garbini e Brandão, *Gestão e Tecnologia de Projetos* 9(1) (2014) | http://dx.doi.org/10.11606/gtp.v9i1.89990 | [A] | prim. (enviado pelo responsável) | BIM em escritórios; sem área de cômodo |
| Boueri Filho, Pedro e Scoaris, ENTECA 2011 (LNEC) | https://repositorio.lnec.pt/bitstream/123456789/1003015/1/Cn04%20-%20An%c3%a1lise%20das%20exig%c3%aancias%20de%20%c3%a1rea%20aplic%c3%a1veis%20%c3%a0s%20habita%c3%a7%c3%b5es%20do%20programa%20MCMV.pdf | [A] | **não abriu** nas três rodadas (HTTP 500) | só trechos de busca, divergentes; nada usado |
| CAIXA/MDR, "casa 38 m²" (2012) | https://antigo.mdr.gov.br/images/stories/ArquivosSNH/ArquivosPDF/Publicacoes/Especificacoes_CASA_Tabela_I-38m2-19122012.pdf | [F] | **não abriu** | nada usado |
| JC Concursos, MCMV em SP | https://jcconcursos.com.br/noticia/brasil/minha-casa-minha-vida-em-sp-imoveis-estao-cada-vez-menores-indica-estudo-107697 | [P] | **não abriu** (HTTP 403) | nada usado |

Notas e dados da trilha:

- [inventario-de-fontes.md](<notes/Áreas por cômodo/inventario-de-fontes.md>): passo 1 e método aprovado.
- [habitacao-social-e-mcmv.md](<notes/Áreas por cômodo/habitacao-social-e-mcmv.md>) e [habitacao-social-segunda-rodada.md](<notes/Áreas por cômodo/habitacao-social-segunda-rodada.md>): padrão baixo.
- [apartamentos-de-mercado.md](<notes/Áreas por cômodo/apartamentos-de-mercado.md>) e [apartamentos-urbanos-segunda-rodada.md](<notes/Áreas por cômodo/apartamentos-urbanos-segunda-rodada.md>): apartamentos.
- [casas-e-projetos-padrao.md](<notes/Áreas por cômodo/casas-e-projetos-padrao.md>): catálogo, R1-N e IBAPE.
- Terceira rodada: [habitacao-social-terceira-rodada.md](<notes/Áreas por cômodo/habitacao-social-terceira-rodada.md>) (LNEC, LabCidade, Kowaltowski, Palermo, Limeira), [habitacao-social-terceira-rodada-barcelos.md](<notes/Áreas por cômodo/habitacao-social-terceira-rodada-barcelos.md>) (Barcelos 2011) e [apartamentos-urbanos-terceira-rodada.md](<notes/Áreas por cômodo/apartamentos-urbanos-terceira-rodada.md>) (Lapetina, Natal, outras capitais).
- [estatistica.py](<notes/Áreas por cômodo/estatistica.py>), [estatistica.md](<notes/Áreas por cômodo/estatistica.md>) e [estatistica.csv](<notes/Áreas por cômodo/estatistica.csv>): método e resultado.
- [raw-data/](<notes/Áreas por cômodo/raw-data/>): CSVs por planta e agregados publicados (`*-summary.csv`).

## Conclusão

A DEC-0174 pediu mínimo, média e faixa por renda, com atenção ao mínimo. A trilha mostra que **só o padrão baixo tem dado para isso**. Mesmo nele, o "mínimo praticado" com 18 plantas é o segundo menor caso, e seu intervalo encosta no mínimo observado. A terceira rodada confirmou isso: uma casa a mais mudou as medianas em centésimos e mudou o mínimo da sala em quase 2 m². O número útil é a faixa central, não a cauda. O achado de maior consequência é de escala: o catálogo usa uma única faixa de conforto por tipo, e ela fica na altura da casa de padrão normal. No quarto, essa faixa fica acima do que o MCMV constrói. No 2º quarto, fica abaixo do que o MCMV e a casa de catálogo constroem. Inferência [X]: o padrão pesa mais que a função. No padrão baixo, casal e 2º quarto quase se igualam; do baixo para o normal, o casal sai da faixa de 8 m² e vai para a de 11 m². Um alvo de área sem padrão vai errar um dos lados.

O caminho proposto é estreito: promover o padrão baixo como preferência, não como regra, e manter o conforto atual onde a amostra tem uma fonte só. O mínimo do casal (7,6 m²) é, diante dos dados, uma escolha mais exigente que a prática do MCMV. Ele cabe como aviso, não como bloqueio. O gerador o usava como restrição dura, e a fonte é um valor praticado de uma planta MCMV (pergunta 5); a DEC-0191 aprovou que ele vire aviso.
