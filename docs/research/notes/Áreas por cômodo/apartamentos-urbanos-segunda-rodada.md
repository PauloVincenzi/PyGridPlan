Criado em: 2026-12-06 · Trilha D5, segunda rodada · Status: nota de pesquisa (sem promoção para data/)

# Áreas por cômodo em apartamentos urbanos de mercado (Brasil), segunda rodada

Complementa `apartamentos-de-mercado.md` (primeira rodada), sem repetir o que ela já registrou. Rótulos: **[A]** acadêmico, **[X]** inferência ou cálculo do agente; **prim.** = tabela aberta e lida (aqui, sempre conferida na imagem da página renderizada); **sec.** = via outra obra; **trecho de busca** = não é dado e não entra em CSV. Nenhum valor desta nota foi estimado ou derivado de cotas.

Resultado em uma linha: os dois alvos principais **abriram**. A dissertação USP de 2010 (Lapetina) publica a área de cada cômodo de **um** apartamento só. A tese de Brandão (2002, UFSC) **não** publica área por cômodo por planta, mas traz a única estatística por cômodo de mercado com amostra grande achada até agora: a **área da suíte principal** (média, DP, mín., máx., n = 1.942; e P25–P75 por grupo tipológico). O banco "Habitar Vertical" (UFU) não publica área por cômodo nos textos lidos. O alvo 3 (outras capitais e compactos) não foi pesquisado: o tempo acabou.

## Arquivos de dados brutos (`raw-data/`)

| Arquivo | Fonte | Conteúdo | Linhas de dado | Leitura |
|---|---|---|---|---|
| `apto-lapetina2007-usp.csv` | Lapetina (2007, publ. 2010), FAU-USP | 1 apartamento de 2 dormitórios, São Paulo | 8 | prim. (imagem da Tabela 21) |
| `apto2-summary.csv` | Brandão (2002), UFSC | estatísticas da suíte principal e de setores | 46 | prim. (imagem das Tabelas 5.5, B.4 e B.8) |

**n por tipo de cômodo coletado nesta rodada (CSV por unidade):** sala 1; quarto 1; quarto_solteiro 1; banheiro 1; cozinha 1; lavanderia 1; circulacao 1; varanda 1. Total 8 valores, 1 unidade.

**Estatísticas (apto2-summary.csv):** todas em `room_type = outro`, porque a "suíte principal" de Brandão é a **soma das peças da suíte** (quarto + banheiro + closet + sacada exclusiva, quando houver) e não o quarto sozinho. Os setores de serviço e social também são agregados (`outro`).

## 1. Dissertação USP de 2010 (216 apartamentos de São Paulo, 2000–2005)

### Takeaway
A dissertação é de **Claudia Maria Lavieri Lapetina**, defendida em 20/04/2007 e publicada na Biblioteca Digital da USP em 01/12/2010. Os 216 apartamentos são o universo do inventário FAPESP de Boueri (2004), usado só para mobiliário e programa. A avaliação dimensional foi feita em **20 apartamentos** (10 de 4 dormitórios, 5 de 3 e 5 de 2), e só **um** tem a tabela de área por cômodo impressa: o Home Flex Itaim (2 dormitórios, 51,17 m² privativos). As tabelas completas dos outros 19 ficaram num "anexo 12" digital que não está no PDF.

### Cited Findings
- [A] prim. · Metadados OAI-PMH do registro `tde-23112010-150053`: autora Lapetina, Claudia Maria Lavieri; orientador José Jorge Boueri Filho; datas 2007-04-20 e 2010-12-01; DOI 10.11606/D.16.2007.tde-23112010-150053. Resumo: "inventariados 216 apartamentos selecionados dentre os lançamentos imobiliários realizados no município de São Paulo, entre os anos de 2000 a 2005", universo do inventário FAPESP 03/09.069-1 (Boueri, 2004). — [OAI USP](https://www.teses.usp.br/cgi-bin/oai.pl?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:teses.usp.br:tde-23112010-150053)
- **Por que a primeira rodada falhou:** a biblioteca da USP trocou as páginas `.php` por `.html`. `en.php` e `pt-br.php` devolvem HTTP 400 (Apache) para qualquer cliente; a raiz do registro redireciona para `pt-br.html`, que abre e aponta o PDF `publico/Binder1.pdf` (11,8 MB, 282 páginas). — [registro](https://teses.usp.br/teses/disponiveis/16/16132/tde-23112010-150053/pt-br.html); [PDF](https://teses.usp.br/teses/disponiveis/16/16132/tde-23112010-150053/publico/Binder1.pdf)
- [A] prim. · Amostra avaliada: 10 apartamentos de 4 dormitórios com área privativa de até 140 m², pedidos por J. B. Pedro, e depois "mais 10 empreendimentos sendo 5 de 3 dormitórios e 5 de 2 dormitórios", de construtores e incorporadores tradicionais de São Paulo (Cap. III, p. 3, PDF p. 169). As áreas úteis foram medidas em DWG, redesenhadas em escala sobre a planta publicitária digitalizada (Cap. III, p. 34). — mesmo PDF
- [A] prim. · **Tabela 21 (Cap. III, p. 35, PDF p. 201), Empreendimento 1 T2, Home Flex Itaim, área privativa 51,17 m², lotação de 4 pessoas**, área útil em m²: área de serviço 1,90; cozinha 3,67; circulação 3,39; sala de estar/jantar 12,08; sala íntima 0,00; dormitório casal 8,52; dormitório solteiro (2 camas) 7,65; banheiro social 2,53; varanda 3,64. Totais da própria tabela: serviços 5,57; salas 12,08; dormitórios 16,17; banheiros 2,53. **Conferência [X]:** 1,90 + 3,67 = 5,57 e 8,52 + 7,65 = 16,17 batem. A Fig. III 09, na mesma página, mostra também um "hall de entrada" com cerca de 2,8 m², mas o rótulo é ilegível e o hall não está na tabela; ficou fora do CSV. — mesmo PDF
- [A] prim. · As outras tabelas por empreendimento ficaram fora do PDF: "As tabelas estarão em anexo (anexo 12) simplificadas [...] mas constarão de forma completa, nos arquivos digitais" (Cap. III, p. 47). O PDF tem os Anexos 1 a 10: os Anexos 6 e 7 são as plantas publicitárias em imagem, com área privativa (por exemplo Ed. Diana T3, 108,97 m²; Spazio Norte, 56,09 m²; Nova Mooca 3D, 92,00 m²; Bosques de São Francisco, 90,00 m²; City Park, 61,20 m²; PDF p. 259). O Anexo 8 traz só notas de desempenho. As plantas são pequenas demais para tirar áreas das cotas. — mesmo PDF
- [A] prim. · Achados qualitativos usáveis como contexto: nos 3 dormitórios Spazio Norte e City Park há um "pseudo 3º dormitório" de cerca de 5,00 m², o mínimo do Código de Obras de São Paulo (Lei 11.228/92), abaixo dos 6 a 8 m² que Boueri chama de "precários" para dormitório de solteiro (Cap. III, p. 38). Nos 2 dormitórios, o desempenho cai abaixo de 50 m² privativos, cerca de 42 m² úteis (p. 52). — mesmo PDF
- [A] prim. · **Padrão declarado:** os apartamentos de 2 dormitórios foram escolhidos entre os "financiados pela CEF na tipologia de 2 dormitórios, inseridas no sistema de crédito imobiliário denominado crédito associativo, o qual requer uma renda familiar de aproximadamente R$ 4.000,00" (Cap. III, p. 50). A autora diz que esses apartamentos "não são de interesse social" (Considerações finais, p. 7). — mesmo PDF
- [A] prim. · A tese de doutorado da mesma autora (Lapetina, 2012, FAU-USP, "Formatação de um instrumento de auxílio à escolha de habitação") recorta apartamentos de 45 a 75 m² privativos e **não** tem tabela de área por cômodo nas buscas no texto. — [Lapetina 2012](https://teses.usp.br/teses/disponiveis/16/16138/tde-15052013-141949/publico/tese_claudiamarialavieri_original.pdf)

### Inferences
- [X] **Padrão `normal`** para o Home Flex Itaim: a autora o enquadra no crédito associativo da CEF com renda familiar de cerca de R$ 4.000 e o separa da habitação de interesse social. O mapeamento é meu. Por volta de 2005–2007 essa renda ficava perto de 11 salários mínimos; `baixo` não é defensável, e `alto` contraria o texto.
- [X] O **ano** foi registrado como `2000-2005`, o intervalo do universo. A dissertação não dá o ano de lançamento do Home Flex Itaim.
- [X] Uma unidade só não faz estatística. Serve como mais um ponto de cauda inferior: cozinha de 3,67 m² e banheiro de 2,53 m², compatíveis com as cozinhas de 4 a 6 m² pós-2007 de Abascal et al. (primeira rodada).

### Gaps
- As tabelas de área útil dos outros 19 apartamentos ("anexo 12", arquivos digitais) não estão no PDF público. Só a autora (o e-mail está na tese de 2012) ou o grupo de Boueri teria esses dados.
- O inventário FAPESP 03/09.069-1 (Boueri, 2004) com os 216 apartamentos não foi achado publicado. Pela dissertação, ele registra mobiliário e ambientes, não necessariamente áreas.

## 2. Tese de Brandão (2002, UFSC) e banco "Habitar Vertical" (UFU)

### Takeaway
A tese de Brandão abriu (75,8 MB, 444 páginas). Ela **não** publica área por cômodo por planta: o banco de 3.001 plantas não foi divulgado. Mas mede a **área da suíte principal** (soma das peças da suíte) e as áreas dos setores, com média, DP, mínimo e máximo na amostra do cluster (n = 1.942, até 225 m²) e numa subamostra de 103 apartamentos de cerca de 120 m², além dos percentis 25 e 75 da suíte em 17 grupos tipológicos. Os três textos do "Habitar Vertical" lidos não trazem área por cômodo.

### Cited Findings
- [A] prim. · Brandão, D. Q. (2002), *Diversidade e potencial de flexibilidade de arranjos espaciais de apartamentos: uma análise do produto imobiliário no Brasil*, tese de doutorado, **Programa de Pós-Graduação em Engenharia de Produção**, UFSC, agosto de 2002 (folha de rosto). A página do repositório (handle) está atrás de um desafio Cloudflare Turnstile, mas o link direto do arquivo baixa. — [PDF](https://repositorio.ufsc.br/bitstream/handle/123456789/106529/188333.pdf?sequence=1&isAllowed=y); [handle](https://repositorio.ufsc.br/handle/123456789/106529)
- [A] prim. · Variáveis de tamanho do banco (seção 4.3.3, p. 191): perímetro total; área total; áreas dos setores de serviço, social e íntimo; "Área total das peças que compõem a suíte principal". **Não há variável de área de sala, quarto comum, cozinha ou banheiro isolados.** As peças entram por contagem ou presença (Tabelas B.2.a–e). — mesmo PDF
- [A] prim. · **Tabela B.4 (Anexo B, p. 383, PDF p. 397)**, amostra da análise de cluster, apartamentos de até 225 m² (N = 1.942), **área da suíte principal**: mínimo 0; máximo 49,85; média 17,19; DP 10,49 m². O mínimo 0 sugere [X] que os apartamentos sem suíte entram com zero; a fonte não diz. O mínimo 0 indica que **apartamentos sem suíte entram com zero**, o que puxa a média para baixo. — mesmo PDF
- [A] prim. · **Tabela B.8 (Anexo B, p. 391, PDF p. 405)**, subamostra de apartamentos de 120 m² (116,5 a 123,6 m²; N = 103; 2 a 4 quartos, média 3,1; 1 a 3 suítes, média 1,3). Mín. / máx. / média / DP, em m²: **suíte principal 14,0 / 32,1 / 21,9 / 3,50**; setor de serviço 13,6 / 42,0 / 24,1 / 4,93; setor social 17,5 / 56,7 / 39,3 / 6,66. Na mesma tabela: suíte principal = 18,3% da área total (DP 2,91) e 39,2% do setor íntimo (DP 6,87); existência de closet na suíte 0,26; de sacada na suíte 0,25; de cozinha americana 0,07; de dependência completa de empregada 0,61. — mesmo PDF
- [A] prim. · **Tabela 5.5 (p. 252, PDF p. 266; o número impresso foi inferido pela página seguinte, 253)**, características dos 17 grupos do cluster, valores entre P25 e P75. A área da suíte principal (m²) por grupo, com quartos, área total, suítes e n (n da Figura 5.15, que soma 1.942): G4 (2 quartos, 63–75 m², n = 91) 16–20; G5 (2 q, 66–81, n = 186) 16–19; G6 (1–2 q, 63–84, n = 40) 15–19; G7 (3 q, 73–86, n = 183) 15–18; G8 (3 q, 95–110, n = 167) 18–23; G9 (3 q, 92–115, n = 114) 19–22; G10 (3 q, 99–116, n = 192) 18–21; G11 (3 q, 131–148, n = 148) 23–29; G12 (4 q, 112–143, n = 93) 19–23; G13 (3 q, 114–144, n = 83) 21–25; G14 (3–4 q, 137–150, n = 78) 22–27; G15 (4 q, 166–192, n = 79) 26–33; G16 (3 q, 168–191, n = 83) 30–36; G17 (4 q, 182–211, n = 48) 30–36. Os grupos 1 a 3 (1–2 quartos, 32–72 m², 0 suíte) aparecem com "*" (sem suíte). — mesmo PDF
- [A] prim. · No texto (p. 192): na amostra toda, o setor íntimo ocupa 48% da área total, o social 34% e o de serviço 18%. A suíte principal ocupa de 14% a 76% do setor íntimo (média 40%) e de 7% a 47% da área total (média 19%). A Figura 4.19 (PDF p. 206) mostra as médias da suíte e dos setores por faixa de área; é gráfico e **não** foi transcrita. — mesmo PDF
- [A] prim. · **Habitar Vertical (UFU), três textos lidos, nenhum com área por cômodo:** (a) Villa e Saramago, ENANPARQ 2014, APO em edifícios de classe média em cidades médias (Uberlândia e Ribeirão Preto), com recorte de área útil de 90 a 120 m², sem quadro de áreas dos ambientes. — [Villa e Saramago 2014](https://anparq.org.br/dvd-enanparq-3/htm/Artigos/ST/ST-HDC-003-2-VILLA.SARAMAGO.pdf). (b) Melo e Villa, *Horizonte Científico*: APO de três edifícios de classe média em Uberlândia (2012–2013). Cita plantas de 2 quartos de 57 m² e 44,52 m², 3 dormitórios de cerca de 75 m² úteis e "áreas úteis aproximadas de 50 m²" para o produto de classe média de 2 quartos, sem área por cômodo. — [Melo e Villa](https://seer.ufu.br/index.php/horizontecientifico/article/download/30876/21391). (c) Ardel, dissertação UFU (Engenharia Civil), atributos valorativos de empreendimentos verticais, sem área por cômodo. — [Ardel](https://repositorio.ufu.br/bitstream/123456789/14198/1/DiretrizesDefinirAtributos.pdf)

### Inferences
- [X] A suíte de Brandão **não** é o `quarto` do catálogo, porque inclui banheiro e, às vezes, closet e sacada. Por isso foi para `outro`. Só seria comparável com quarto + banheiro da suíte de outras fontes, como a soma "quarto de casal + banheiro de casal" da UFC (primeira rodada).
- [X] Para uso como referência praticada (DEC-0108), a Tabela B.8 é a mais limpa: n = 103, faixa de área estreita, sem zeros (mínimo 14,0 m²). A média da Tabela B.4 (17,19 m²) não deve ser usada como "suíte típica", porque mistura zeros.
- [X] A suíte de 15 a 20 m² (P25–P75) nos grupos de 2 e 3 quartos até cerca de 85 m², contra 26 a 36 m² nos três grupos acima de 165 m² (26–33, 30–36 e 30–36), mostra que a suíte cresce com a área total. Como o banco não tem preço, a área total é o único proxy de padrão.
- [X] **Padrão:** Brandão não classifica por preço ou renda. Ficou `indefinido`.

### Gaps
- O banco de Brandão (3.001 plantas, 1995–2000) não é público. Sem ele não há área de sala, quarto comum, cozinha ou banheiro por planta.
- A Figura 4.19 (médias por faixa de área) e os Anexos C (planta exemplo por tipologia) não foram transcritos.
- Habitar Vertical: não achei planilha, site do grupo nem anexo com área por ambiente. A primeira rodada já tinha as 3 unidades de Mendonça (2015), que vêm desse grupo.

## 3. Outras fontes abertas (capitais, padrão declarado, compactos)

### Takeaway
Não pesquisado nesta rodada: o tempo acabou depois dos alvos 1 e 2. Nenhuma fonte nova de capital, padrão alto ou compacto/studio.

### Cited Findings
- Nenhum.

### Inferences
- [X] O caminho mais promissor continua sendo dissertações de APO ou de avaliação dimensional com "quadro de áreas" por planta, como Lapetina mostrou que existe. A dificuldade é que essas tabelas costumam ficar em anexos digitais fora do PDF.

### Gaps
- Curitiba, Porto Alegre, Recife, BH, Goiânia, Salvador, Rio, Florianópolis e Fortaleza urbana: sem busca nesta rodada.
- Studios e compactos (até 35 m²) com área por ambiente: sem busca nesta rodada.

## Fontes

| Fonte | URL | Rótulo | Leitura | O que deu |
|---|---|---|---|---|
| Lapetina, C. M. L. (2007; publ. 2010), dissertação FAU-USP | https://teses.usp.br/teses/disponiveis/16/16132/tde-23112010-150053/publico/Binder1.pdf | [A] | prim. (Tabela 21 lida na imagem; somas conferidas) | 1 apartamento, 8 cômodos; critério de padrão (crédito associativo CEF, renda cerca de R$ 4.000) |
| Registro OAI-PMH USP da mesma dissertação | https://www.teses.usp.br/cgi-bin/oai.pl?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:teses.usp.br:tde-23112010-150053 | [A] | prim. | autora, datas, resumo, DOI |
| Página do registro (`pt-br.html`) | https://teses.usp.br/teses/disponiveis/16/16132/tde-23112010-150053/pt-br.html | [A] | prim. | nome do PDF (`Binder1.pdf`) |
| Lapetina (2012), tese FAU-USP | https://teses.usp.br/teses/disponiveis/16/16138/tde-15052013-141949/publico/tese_claudiamarialavieri_original.pdf | [A] | prim. (busca no texto) | sem área por cômodo |
| Brandão, D. Q. (2002), tese UFSC (Eng. de Produção) | https://repositorio.ufsc.br/bitstream/handle/123456789/106529/188333.pdf?sequence=1&isAllowed=y | [A] | prim. (Tabelas 5.5, B.4 e B.8 lidas na imagem) | suíte principal: média, DP, mín. e máx. (n = 1.942 e n = 103); P25–P75 em 14 grupos; setores (n = 103) |
| Villa e Saramago (2014), ENANPARQ | https://anparq.org.br/dvd-enanparq-3/htm/Artigos/ST/ST-HDC-003-2-VILLA.SARAMAGO.pdf | [A] | prim. (busca no texto) | sem área por cômodo |
| Melo e Villa, *Horizonte Científico* (UFU) | https://seer.ufu.br/index.php/horizontecientifico/article/download/30876/21391 | [A] | prim. (busca no texto) | só áreas totais |
| Ardel, dissertação UFU | https://repositorio.ufu.br/bitstream/123456789/14198/1/DiretrizesDefinirAtributos.pdf | [A] | prim. (busca no texto) | sem área por cômodo |

## Lacunas (tentativas e erros)

- `https://teses.usp.br/.../tde-23112010-150053/en.php` e `.../pt-br.php` (com e sem `www`, com cabeçalhos de navegador): **HTTP 400**. Resolvido pela raiz do registro → `pt-br.html`. O diretório `publico/` devolve **HTTP 403** (sem listagem).
- API do CORE (`api.core.ac.uk/v3/search/works`) pelo título da dissertação: 0 resultados.
- `https://repositorio.ufsc.br/handle/123456789/106529`: página de desafio Cloudflare Turnstile, sem conteúdo. O bitstream direto funcionou.
- As tabelas de área útil de 19 dos 20 apartamentos de Lapetina ficaram no "anexo 12" digital, fora do PDF.
- O banco de 3.001 plantas de Brandão e o inventário FAPESP de Boueri (216 apartamentos) não são públicos.
- O alvo 3 (outras capitais, padrão declarado, compactos) não foi pesquisado.
- Continua sem fonte aberta com área por cômodo **e** preço por m² por unidade, além do caso de Mendonça (primeira rodada) e do critério de renda de Lapetina.
