Criado em: 2026-12-06 · Trilha D5, segunda rodada · Status: nota de pesquisa (sem promoção para data/)

# Áreas por cômodo de casas térreas MCMV/HIS urbanas: segunda rodada

Escopo: completar a lacuna da primeira rodada ([habitacao-social-e-mcmv.md](habitacao-social-e-mcmv.md)), que tinha só 6 plantas completas de casa e só 2 da era MCMV. Os alvos eram o texto LNEC de Boueri Filho, Pedro e Scoaris (2011), a especificação CAIXA "casa 38 m²", APOs e trabalhos acadêmicos com plantas de casas MCMV e as faixas 2 e 3. Rótulos de `data/README.md`: [F] programa federal, [A] acadêmico, [P] prática/notícia, [X] inferência ou cálculo do agente.

Modo de leitura: os PDFs foram baixados e convertidos em texto local (`pdftotext`). As plantas com quadro de áreas foram **renderizadas em imagem (200 a 400 dpi) e lidas na figura**. "prim." = valor lido na tabela ou no rótulo da planta; "derivado [X]" = valor calculado pelo agente, com a conta mostrada; "trecho de busca" = só o resumo do buscador, que **não é dado** e não foi para o CSV.

Dados brutos (UTF-8 sem BOM, cabeçalho padrão da trilha), em `raw-data/`. Nenhuma unidade repete as dos CSV `social-*.csv` da primeira rodada.

| Arquivo | Fonte | Linhas | Unidades |
|---|---|---|---|
| `social2-pedro-boueri-2012.csv` | Pedro e Boueri Filho, projeto-tipo CEF de 2009 (MCMV até 3 SM) | 13 | 1 casa térrea, 1 apartamento |
| `social2-barcelos-brandao-2017.csv` | Barcelos e Brandão, plantas PMCMV M1 e M2 (CAIXA GIHAB/CB, Cuiabá, 2014) | 12 | 2 casas térreas |
| `social2-gabe-unicruz-2018.csv` | Gabe et al. (Unicruz), casa financiada pelo MCMV em Ibirubá (RS) | 7 | 1 casa térrea, faixa não informada |

Não criei `social2-summary.csv`: nenhuma fonte aberta nesta rodada publica média, mediana, desvio ou outra estatística das áreas **praticadas** por cômodo. As tabelas de áreas mínimas recomendadas (ver seção 2) não são estatística da amostra.

## 1. Há mais plantas de casa térrea MCMV urbana com área por cômodo, e quais são os valores?

### Takeaway
Sim: **4 casas térreas MCMV novas** (1 projeto-tipo nacional da CEF de 2009, 2 plantas PMCMV de Cuiabá de 2014 e 1 casa financiada pelo MCMV em Ibirubá-RS), mais 1 apartamento-tipo CEF. Com as 2 da primeira rodada, a era MCMV passa a ter 6 casas. Nas casas do MCMV popular (CEF e Cuiabá), a sala vai de 9,1 a 11,29 m², o maior quarto de 7,2 a 9,80 m², o segundo quarto de 7,2 a 8,64 m², a cozinha de 4,27 a 5,4 m² e o banheiro de 2,3 a 4,16 m². A casa de Ibirubá (55,12 m² no total) é maior em quarto, 2º quarto, cozinha e lavanderia; sala, banheiro e circulação ficam dentro da faixa das outras.

### Cited Findings
**Projeto-tipo CEF de 2009, MCMV para renda até 3 SM: casa e apartamento** [A] prim.
- A Figura 5 (p. 19) da comunicação ao 1.º CIHEL (2010), de João Branco Pedro (LNEC) e José Jorge Boueri (FAU-USP), traz a planta "São Paulo – MCMV". O quadro diz: "Local: Projecto Tipo · Ano de projecto: 2009 · Projectista: CEF" — [Pedro e Boueri, CIHEL 2010, cópia TU Delft](https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151)
- **Casa** de dois quartos, área útil: quarto casal "7,8" ou "7,2" (ver abaixo); quarto duplo 7,2; sala 9,1; cozinha 5,4; I.S. 2,3; circulação 2,4. Fogo (área útil total) 33,6; área bruta da habitação 35,9 m² — [Pedro e Boueri, CIHEL 2010, Fig. 5](https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151)
- A mesma planta e o mesmo quadro saem na versão publicada, a Figura 1 (p. 126) de *Pós* v.19 n.32 (dez. 2012) — [Pedro e Boueri Filho, *Pós* FAU-USP 2012](https://revistas.usp.br/posfau/article/download/52459/56451/65576)
- **Glifo ambíguo no quarto casal da casa.** Nas duas versões, o algarismo decimal do quarto casal aparece com dois glifos sobrepostos ("8" e "2"). Com 7,8 m², a soma das peças é 34,2 m², o que não fecha com o fogo de 33,6 m². Com 7,2 m², fecha exatamente: 7,2 + 7,2 + 9,1 + 5,4 + 2,3 + 2,4 = 33,6. No CSV entrou **7,2 como "derivado" [X]**: 33,6 − (7,2 + 9,1 + 5,4 + 2,3 + 2,4) = 33,6 − 26,4 = 7,2. Hipótese [X]: a planta da casa foi feita a partir do quadro do apartamento, onde o casal tem 7,8, e o valor ficou sobreposto.
- **Apartamento** de dois quartos, Figura 4 (p. 18), mesmo projeto-tipo CEF de 2009: quarto casal 7,8; quarto duplo 6,6; sala 12,2; cozinha 3,9; marquise 2,0; I.S. 2,5; hall 1,2. Fogo 36,2; área bruta do fogo 42,0; espaços comuns 4,2; habitação 46,2 m². A soma das peças dá 36,2, igual ao fogo, o que confere a leitura — [Pedro e Boueri, CIHEL 2010, Fig. 4](https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151)
- "Marquise" é termo de Portugal. No leiaute, o espaço tem tanque e máquina, por isso foi mapeado para `lavanderia` [X] (rótulo original mantido no CSV).

**PMCMV, Cuiabá e Várzea Grande (MT): plantas M1 e M2 (fonte GIHAB/CB da CAIXA, 2014)** [A] prim.
- O artigo coletou na CAIXA (GIHAB/CB) e nas prefeituras as plantas do PAR (2000–2008), 36 plantas distintas, e duas do PMCMV, "que propunham atender as especificações mínimas do Programa" (p. 54) — [Barcelos e Brandão 2017, *E&S – Engineering and Science* 6:1](https://periodicoscientificos.ufmt.br/ojs/index.php/eng/article/download/4752/3188/14859)
- **M1** (Figura 2, p. 54): quarto 9,28; quarto 8,40; sala 9,37; cozinha 4,63; WC 3,23; circulação 1,64. "Área Total (M1)" 41,35 m². — [Barcelos e Brandão 2017](https://periodicoscientificos.ufmt.br/ojs/index.php/eng/article/download/4752/3188/14859)
- **M2** (Figura 3, p. 54): quarto 9,80; quarto 8,64; sala 11,29; cozinha 4,27; WC 4,16; circulação 1,35. "Área Total (M2)" 44,48 m² — [Barcelos e Brandão 2017](https://periodicoscientificos.ufmt.br/ojs/index.php/eng/article/download/4752/3188/14859)
- Conferência [X]: a soma dos rótulos é 36,55 m² (M1) e 39,51 m² (M2). As "áreas totais" de 41,35 e 44,48 m² devem incluir paredes (área construída). A fonte não diz qual quarto é o de casal; o maior foi para `quarto`.
- `housing = casa` é inferência [X]: as duas plantas têm a projeção do beiral (linha tracejada) em volta de todo o perímetro e janelas em todas as fachadas, o que indica casa isolada térrea. O texto só fala em "plantas baixas das unidades habitacionais". `year = 2014` é a data da fonte das figuras ("GIHABCB/2014"), não necessariamente a do projeto.

**Casa financiada pelo MCMV, Ibirubá (RS)** [A] prim.
- Casa de 55,12 m² em lote de 357,87 m², no loteamento "COHAB" do bairro Hermany, "construída através do programa Minha Casa Minha Vida, da Caixa Federal". Rótulos da Figura 01 (p. 5): dormitório 10,24; dormitório 9,60; sala de estar 10,85; cozinha 8,60; banheiro 3,43; área de serviço 3,78; circulação 1,09 m² — [Gabe, Garmatz, Schwanz e Silva, Unicruz 2018](https://home.unicruz.edu.br/seminario/anais/anais-2018/XXIII%20SEMINARIO%20INTERINSTITUCIONAL/Ciencias%20Sociais%20e%20Humanidades/Mostra%20de%20Iniciacao%20Cientifica%20-%20TRABALHO%20COMPLETO/ANALISE%20DE%20RESIDENCIA%20FINANCIADA%20PELO%20PROGRAMA%20MINHA%20CASA%20MINHA%20VIDA%20(7155).pdf)
- Os autores registram que os ambientes estão "dentro das metragens mínimas" do plano diretor municipal e que os dois dormitórios comportam "um roupeiro e uma cama de casal". A cozinha e a área de serviço são separadas só por uma bancada de 1,20 m — [Gabe et al. 2018](https://home.unicruz.edu.br/seminario/anais/anais-2018/XXIII%20SEMINARIO%20INTERINSTITUCIONAL/Ciencias%20Sociais%20e%20Humanidades/Mostra%20de%20Iniciacao%20Cientifica%20-%20TRABALHO%20COMPLETO/ANALISE%20DE%20RESIDENCIA%20FINANCIADA%20PELO%20PROGRAMA%20MINHA%20CASA%20MINHA%20VIDA%20(7155).pdf)
- Ficou fora do CSV o "Anexo frontal" de 24,33 m², uma cobertura acrescentada depois pela moradora (garagem e varal). Não faz parte do projeto. A soma dos 7 cômodos é 47,59 m² [X], contra 55,12 m² totais (com paredes, presume-se).
- A sala e a cozinha ficam no mesmo vão, mas a planta dá rótulos separados. A cozinha tem a mesa de jantar no leiaute. Mantive `cozinha` (rótulo da fonte), com ressalva no `locator`: este valor de cozinha mede, de fato, uma cozinha com copa.

### Inferences
- [X] O projeto-tipo CEF de 2009 é a "planta de referência" do MCMV de primeira fase. É uma planta-modelo, não um empreendimento, mas foi repetida em escala, o que a torna útil como âncora da cauda inferior das casas: sala 9,1, casal 7,2 (derivado), cozinha 5,4 e banheiro 2,3 m².
- [X] As casas de Cuiabá (2014) têm quartos maiores (8,40 a 9,80 m²) e cozinhas menores (4,27 a 4,63 m²) que o projeto-tipo CEF. Isso é coerente com o MCMV não fixar área por cômodo, só área total e mobiliário (primeira rodada e Quadro 10 abaixo).
- [X] A casa de Ibirubá (quarto de 10,24 m², cozinha de 8,60 m²) foi projetada sob medida para a família, em lote de 357,87 m². Provavelmente é financiamento individual (talvez Faixa 2), não um conjunto Faixa 1, mas é **hipótese**: a fonte não diz a faixa. Na estatística do "padrão baixo", ela deve ser marcada como possível outlier ou separada.

### Gaps
- O texto LNEC de 2011 (Boueri Filho, Pedro e Scoaris) continuou fechado (ver Fontes). Os trechos de busca da primeira rodada (sala 9,9 / casal 7,7 / 2º quarto 7,2 / cozinha 5,7; 37,7 m² construídos e 33,7 m² úteis) **não foram verificados** e não entraram no CSV. Nesta rodada, outro trecho do buscador deu "sala 9,2 · casal 7,68 · duplo 7,20 · cozinha 5,7; área útil 33,69 m²", que diverge do anterior na sala. Os dois trechos também divergem da planta CEF de 2009 que foi aberta (sala 9,1, cozinha 5,4, útil 33,6). Hipótese [X]: o texto de 2011 remede a mesma planta CEF com o mobiliário revisto ("33,69 → 38,91 m²" na primeira rodada). Sem o texto aberto, fica de fora.

## 2. A especificação CAIXA/MCMV fixa área por cômodo da casa?

### Takeaway
Não por cômodo isolado. Pedro e Boueri resumem as exigências do MCMV de 2009–2010 para 0–3 SM em **conjuntos de compartimentos**: quartos 16,0; sala, cozinha e tratamento de roupa 14,4; instalação sanitária 2,2; arrumos e circulação 3,0; total 35,6 m². A área útil mínima é de 32 m² para a casa e 37 m² para o apartamento. A especificação "casa 38 m²" da CAIXA (MDR, 2012) não abriu.

### Cited Findings
- Quadro 7 (p. 16), dois quartos, MCMV: área útil de 32 m² (casa) e 37 m² (apartamento); área bruta de 35 m² (casa) e 42 m² (apartamento) — [Pedro e Boueri, CIHEL 2010](https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151)
- Quadro 10 (p. 20), áreas mínimas por conjunto de compartimentos. HCC: quartos 19,5; sala, cozinha e tratamento de roupa 24,0; I.S. 5,0; arrumos e circulação 7,5; total 56,0 m². A coluna MCMV saiu desalinhada no texto extraído (valores 16,0, 14,4, 2,2, 3,0, 35,6). Foi atribuída [X] pelas razões do próprio texto ("82 %" dos quartos, "aproximadamente 60 %" de sala, cozinha e roupa, "44 %" da I.S., "40 %" de arrumos e circulação): quartos 16,0; sala, cozinha e roupa 14,4; I.S. 2,2; arrumos e circulação 3,0; total 35,6 m² — [Pedro e Boueri, CIHEL 2010](https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151)
- "No programa MCMV não são definidas especificações sobre a relação entre espaços", e só se prevê a construção de unidades de 2 quartos (p. 15 e 17) — [Pedro e Boueri, CIHEL 2010](https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151)
- Área útil por morador no MCMV casa: 8,0 m² na lotação máxima e 10,7 m² na lotação provável (Quadro 8) — [Pedro e Boueri, CIHEL 2010](https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151)
- Referências de área para o PAR (Buzzar e Fabrício, 2006, relatório FINEP), sec. via Barcelos e Brandão, Tabela 2 (p. 53). Unidade de 2 quartos, valores mínimo / regular / recomendável:
  - dormitórios (soma): 15,00 / 16,00 / 17,50;
  - sala e copa conjugada: 10,00 / 11,50 / 12,50;
  - cozinha: 5,50 / 6,00 / 6,50;
  - banheiro: 2,50 / 3,00 / 3,50;
  - área de serviço: 2,00 / 2,90 / 3,50;
  - total: 35,00 / 39,40 / 43,50 m².

  — [Barcelos e Brandão 2017](https://periodicoscientificos.ufmt.br/ojs/index.php/eng/article/download/4752/3188/14859)
- Logsdon, Fabricio, Sousa e Padilha (2019) compilam áreas mínimas por autor (Tabela 5) e dimensões de mobiliário (Tabelas 8 a 19), mas **não** trazem áreas de plantas MCMV reais — [Logsdon et al. 2019, *Arquitetura Revista* 15(2)](https://www.redalyc.org/journal/1936/193660602001/193660602001.pdf)

### Inferences
- [X] As exigências por conjunto dão uma checagem de consistência para a etapa de estatística: no projeto-tipo CEF, quartos 7,2 + 7,2 = 14,4 m² (abaixo dos 16,0 do Quadro 10, se a atribuição [X] estiver certa). Isso sugere que os 16,0 m² incluem algo além da área útil do quarto, ou que a planta-modelo não cumpre o próprio mínimo. Sem a especificação original aberta, fica como hipótese.
- [X] Mínimos e práticas não se misturam: a Tabela 2 (Buzzar e Fabrício) e o Quadro 10 são exigências ou recomendações, não plantas. Pela DEC-0108, não entram na série do praticado.

### Gaps
- Especificação CAIXA "casa 38 m²" (MDR, 2012) e "Especificações mínimas PMCMV – Oferta Pública": não abertas (ver Fontes). O mínimo de "Dormitório casal 7.84 m²" atribuído à Portaria MCID 1416 (licitação de Itatinga) é trecho de busca, não aberto.

## 3. Há dado de casas MCMV Faixa 2/3 ou Casa Verde e Amarela com área por cômodo?

### Takeaway
Não encontrei nenhuma fonte aberta com área por cômodo de casa Faixa 2/3 ou do Casa Verde e Amarela identificada como tal. A única candidata é a casa de Ibirubá (financiada pelo MCMV, 55,12 m², projeto individual), mas a faixa não é informada.

### Cited Findings
- Ibirubá: "residência que foi construída através do programa Minha Casa Minha Vida, da Caixa Federal", projetada para a proprietária (52 anos), que mora com a filha e a neta — [Gabe et al. 2018](https://home.unicruz.edu.br/seminario/anais/anais-2018/XXIII%20SEMINARIO%20INTERINSTITUCIONAL/Ciencias%20Sociais%20e%20Humanidades/Mostra%20de%20Iniciacao%20Cientifica%20-%20TRABALHO%20COMPLETO/ANALISE%20DE%20RESIDENCIA%20FINANCIADA%20PELO%20PROGRAMA%20MINHA%20CASA%20MINHA%20VIDA%20(7155).pdf)

### Inferences
- [X] Casas de Faixa 2/3 são em geral financiamento individual de imóvel de mercado. O dado de cômodo delas está em anúncios e memoriais de loteadores, não na literatura de HIS. Para o padrão "baixo/médio-baixo", talvez seja mais produtivo buscar memoriais de loteamentos econômicos municipais ou anúncios do que artigos.

### Gaps
- Faixa 2/3 e Casa Verde e Amarela seguem sem dado de cômodo. O memorial de Sapucaia do Sul (RS), com mínimos de 9,00 m² para o casal, 7,50 m² para o 2º quarto e 14,00 m² para o conjunto sala, cozinha e serviço, apareceu só como trecho de busca e é de mínimos, não de planta.

## Contagem por tipo coletada nesta rodada (para a etapa de estatística)

| housing | room_type | n (social2) | origem |
|---|---|---|---|
| casa | sala | 4 | CEF 2009, Cuiabá M1, M2, Ibirubá |
| casa | quarto | 4 | idem (CEF = derivado; Cuiabá e Ibirubá = maior quarto) |
| casa | quarto_solteiro | 4 | idem |
| casa | cozinha | 4 | idem (Ibirubá com mesa de jantar) |
| casa | banheiro | 4 | idem |
| casa | circulacao | 4 | idem |
| casa | lavanderia | 1 | Ibirubá |
| apartamento | sala, quarto, quarto_solteiro, cozinha, banheiro, lavanderia, hall | 1 cada | CEF 2009 |

Somadas à base da primeira rodada (casa: sala 8, quarto 6, quarto_solteiro 10, cozinha 7, banheiro 6) [X], a casa passa a n = 12 (sala), 10 (quarto), 14 (quarto_solteiro), 11 (cozinha) e 10 (banheiro). Na era MCMV, a casa vai de 2 para 6 plantas completas (5 só no MCMV popular, sem Ibirubá).

## Fontes

| Fonte | URL | Rótulo | Leitura | O que deu |
|---|---|---|---|---|
| Pedro e Boueri, "Exigências de espaço aplicáveis à construção de HIS: comparação entre Portugal e o Município de São Paulo", 1.º CIHEL (2010), cópia TU Delft | https://repository.tudelft.nl/file/File_34f5733c-5dd5-4ac4-adc8-d5dc26d27151 | [A] | prim. (Fig. 4 e 5 renderizadas a 300 dpi; Quadros 7, 8, 10 no texto) | casa e apto do projeto-tipo CEF de 2009 com área por cômodo; exigências MCMV por conjunto |
| Pedro e Boueri Filho, mesmo título, *Pós* FAU-USP v.19 n.32 (dez. 2012) | https://revistas.usp.br/posfau/article/download/52459/56451/65576 | [A] | prim. (Fig. 1 renderizada) | confirma a planta e o quadro da casa CEF 2009, com o mesmo glifo sobreposto |
| Barcelos e Brandão, "Avaliação da qualidade da habitação social...", *E&S* 6:1 (2017) | https://periodicoscientificos.ufmt.br/ojs/index.php/eng/article/download/4752/3188/14859 | [A] | prim. (Fig. 2 e 3 renderizadas a 400 dpi) | 2 casas PMCMV (Cuiabá, 2014); referências PAR de Buzzar e Fabrício (sec.) |
| Gabe, Garmatz, Schwanz e Silva, "Análise de residência financiada pelo MCMV", XXIII Seminário Unicruz (2018) | https://home.unicruz.edu.br/seminario/anais/anais-2018/XXIII%20SEMINARIO%20INTERINSTITUCIONAL/Ciencias%20Sociais%20e%20Humanidades/Mostra%20de%20Iniciacao%20Cientifica%20-%20TRABALHO%20COMPLETO/ANALISE%20DE%20RESIDENCIA%20FINANCIADA%20PELO%20PROGRAMA%20MINHA%20CASA%20MINHA%20VIDA%20(7155).pdf | [A] | prim. (Fig. 01 renderizada) | 1 casa MCMV, Ibirubá-RS, faixa não informada |
| Logsdon, Fabricio, Sousa e Padilha, "Funcionalidade e mobiliário da habitação", *Arquitetura Revista* 15(2) (2019) | https://www.redalyc.org/journal/1936/193660602001/193660602001.pdf | [A] | prim. (busca no texto e lista de tabelas) | só mínimos e mobiliário; nenhuma planta real |
| Logsdon, Pereira e Franco, "Flexibilidade na habitação social", SBQP | https://eventos.antac.org.br/index.php/sbqp/article/download/3250/2704/9641 | [A] | prim. (busca no texto) | nada por cômodo |
| Boueri Filho, Pedro e Scoaris, "Análise das exigências de área aplicáveis às habitações do programa MCMV", ENTECA 2011 (LNEC Cn04) | https://repositorio.lnec.pt/bitstream/123456789/1003015/1/Cn04%20-%20An%c3%a1lise%20das%20exig%c3%aancias%20de%20%c3%a1rea%20aplic%c3%a1veis%20%c3%a0s%20habita%c3%a7%c3%b5es%20do%20programa%20MCMV.pdf | [A] | **não abriu**: HTTP 500 (text/html, 6838 bytes); o caminho `/jspui/bitstream/...` também deu HTTP 500 | só trechos de busca, divergentes entre si |
| Mesmo trabalho, versão cLi03 | https://repositorio.lnec.pt/bitstream/123456789/1004757/1/cLi03%20-%20An%C3%A1lise%20das%20exig%C3%AAncias%20de%20%C3%A1rea%20aplic%C3%A1veis%20%C3%A0s%20habita%C3%A7%C3%B5es%20do%20programa%20%C2%ABMinha%20Casa%20Minha%C2%BB.pdf | [A] | **não abriu**: HTTP 500 (`/jspui/` também) | — |
| LNEC Rel. 438/10 e Cn05 (versões LNEC do texto CIHEL) | https://repositorio.lnec.pt/jspui/bitstream/123456789/1001492/3/Rel%20438_10.pdf | [A] | **não abriu**: HTTP 500 (Cn05 também) | coberto pela cópia TU Delft e pela *Pós* |
| CAIXA/MDR, "Especificações CASA Tabela I 38 m²" (19/12/2012) | https://antigo.mdr.gov.br/images/stories/ArquivosSNH/ArquivosPDF/Publicacoes/Especificacoes_CASA_Tabela_I-38m2-19122012.pdf | [F] | **não abriu**: sem resposta do servidor (curl código 000, 0 bytes) | trecho de busca: largura mínima da sala de 2,40 m, mesa para 4; nada por cômodo verificado |
| Rafael Menezes, "Programa MCMV" (eDisciplinas USP, 2014) | https://edisciplinas.usp.br/pluginfile.php/4182405/mod_resource/content/1/Programa%20Minha%20Casa%20Minha%20Vida_Rafael%20Menezes_2014-2.pdf | [A] | **não abriu**: devolveu HTML (página de login), não o PDF | — |
| UTFPR, "Adequações de habitações de interesse social" | https://riut.utfpr.edu.br/jspui/bitstream/1/25030/1/adequacoeshabitacoesinteressesocial.pdf | [A] | **não abriu**: sem resposta (código 000) | — |
| CPS, "Monografia TCC HIS" | https://ric.cps.sp.gov.br/bitstream/123456789/44421/1/MONOGRAFIA%20TCC%20HIS.pdf | [A] | **não abriu**: sem resposta (código 000) | — |
| UFRPE, TCC Silvana Alves | https://www.repository.ufrpe.br/bitstream/123456789/2295/1/tcc_silvanavieirademeloalves.pdf | [A] | **não abriu**: tempo esgotado (curl saída 28) | — |
| UFPE, TCC Wedila Andrade (2025), Feira Nova-PE | https://repositorio.ufpe.br/bitstream/123456789/66411/1/TCC%20WEDILA%20BARBOSA%20DE%20ANDRADE.pdf | [A] | aberto, descartado | anteprojeto acadêmico, não construído |
| Prefeitura de Fortaleza, memorial "Melhorias habitacionais Moura Brasil" | https://compras-arquivos.sepog.fortaleza.ce.gov.br/documentos/editais/5331/anexos/01.10.19%20MEMORIAL%20DESCRITIVO_MH.pdf | [L-mun] | aberto, descartado | requalificação, sem planta-tipo por cômodo |
| Licitação de Itatinga (tabela de exigências da Portaria MCID 1416) | https://www.itatinga.sp.gov.br/public/admin/globalarq/licitacao/arquivo/3e170444ba0c2cadeb617e71370743ec.pdf | [L-mun] | trecho de busca, não aberto | "Dormitório casal 7.84 m²" (mínimo, não dado de planta) |
| Memorial de Sapucaia do Sul (Colina) | https://www.sapucaiadosul.rs.gov.br/wp-content/uploads/2025/05/Memorial-descritivo-Colina-REVISADO-v24-04.pdf | [L-mun] | trecho de busca, não aberto | mínimos de 9,00, 7,50 e 14,00 m² (não dado de planta) |

## Lacunas

- **LNEC 2011 (Boueri Filho, Pedro e Scoaris)**: o repositório do LNEC devolve HTTP 500 para todo bitstream tentado em 2026-12-06 (Cn04, cLi03, Cn05, Rel. 438/10, nos caminhos `/bitstream/` e `/jspui/bitstream/`). Não achei espelho do texto de 2011. O texto CIHEL 2010 / *Pós* 2012, dos mesmos autores, trouxe a planta CEF de 2009, que provavelmente é a base do texto de 2011. Os valores dos trechos de busca (9,9 / 7,7 / 7,2 / 5,7, ou 9,2 / 7,68 / 7,20 / 5,7) seguem **não verificados** e fora dos CSV. Vale tentar mais tarde o mirror do Semantic Scholar (`pdfs.semanticscholar.org/1329/0a0d995d3fbc896883a300110eeeda429396.pdf`, que parece ser o texto CIHEL, já coberto) ou pedir o PDF aos autores.
- **CAIXA "casa 38 m²"** (antigo.mdr.gov.br): o servidor não respondeu; o domínio "antigo" do MDR parece fora do ar. Procurar cópia no gov.br/cidades ou em editais municipais que anexam a especificação.
- **LabCidade/FAU-USP 2014, Kowaltowski, Palermo**: não tentados nesta rodada, por limite de tempo (o coordenador pediu para encerrar).
- **Barcelos (2011), dissertação UFMT**: deve ter as 36 plantas PAR de Cuiabá com dimensões dos cômodos (o artigo de 2017 só publica custo e área total por planta). É o melhor alvo para uma terceira rodada de casas e apartamentos PAR.
- **Casa CEF 2009**: o quarto casal tem glifo ambíguo nas duas versões publicadas. Entrou como derivado por fechamento (7,2 m²); se a etapa de estatística preferir, pode excluir essa linha.
- **Cuiabá M1/M2**: "casa" é inferência pela projeção do beiral, e o ano 2014 é o da fonte das figuras.
- **Faixas 2/3 e Casa Verde e Amarela**: nenhum dado. A casa de Ibirubá tem faixa não informada e é maior que as Faixa 1.
- Viés regional: a rodada acrescenta o Centro-Oeste (Cuiabá) e mais um ponto no Sul (Ibirubá). O Norte segue sem dado.
