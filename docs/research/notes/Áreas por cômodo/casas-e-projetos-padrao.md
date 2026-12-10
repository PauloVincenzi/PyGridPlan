Criado em: 2026-12-06 · Trilha D5 · Status: nota de pesquisa (sem promoção para data/)

# Áreas por cômodo em casas brasileiras e nos projetos-padrão da NBR 12721

Escopo: área de cada cômodo (m²) em casas térreas e sobrados de padrão normal e alto, e nos projetos-padrão residenciais da NBR 12721. Rótulos de fonte conforme `data/README.md`. Estado da leitura: **prim.** (abri e li), **sec.** (via compilação), **trecho de busca** (só o resumo do buscador; não é dado e não entra em CSV), **derivado [X]** (conta minha, com a conta à vista).

Modo de leitura: os PDFs foram baixados e convertidos em texto local; as figuras foram renderizadas em imagem e lidas visualmente. As imagens de catálogo foram baixadas e lidas na resolução original e, quando o texto era pequeno, ampliadas 2×. Nenhum texto de norma foi copiado: registro só valores e citações. Não abri cópias da NBR 12721 hospedadas fora da ABNT.

Dados brutos (UTF-8 sem BOM, cabeçalho padrão da trilha) em `raw-data/`:
- `nbr12721-ifsertao-r1n.csv`: 11 cômodos do R1-N (área real).
- `casa-construindocasas.csv`: 17 casas térreas de catálogo, 210 cômodos (área útil provável).
- `casa-ibape-exemplo.csv`: 1 casa-exemplo de 2 quartos, 6 cômodos.
- Sem arquivo de resumo: nenhuma fonte lida publica estatística resumida (n, média, percentis) por cômodo de casa.

## 1. Qual é a área de cada cômodo nos projetos-padrão R1-B, R1-N, R1-A, RP1Q e PIS?

### Takeaway
Só o **R1-N** tem área por cômodo publicada numa fonte aberta: um TCC do IF Sertão-PE (Lopes, 2025) redesenhou a planta da cartilha do Sinduscon-MG e dá os 11 espaços, que somam 107,56 m² de **área real**, ou seja, com paredes, contra 106,44 m² no quadro oficial. Para R1-B, R1-A, RP1Q, PIS, R8 e R16 achei só as áreas totais e a lista de cômodos. A descrição completa do R1-N, cortada na D1, foi recuperada.

### Achados
- [N via A] prim. · Descrição completa do R1-N (lacuna da D1): 1 pavimento, 3 dormitórios (um suíte com banheiro), banheiro social, sala, circulação, cozinha, **área de serviço com banheiro** e **varanda (abrigo para automóvel)**. Área real 106,44 m², área equivalente 99,47 m². O quadro é "adaptado de SINDUSCON-MG (2007)". — [Lopes, TCC IF Sertão-PE, 2025, Quadro 1, p. 22](https://releia.ifsertaope.edu.br/jspui/bitstream/123456789/1684/1/TCC%20-%20C%c3%81LCULO%20DOS%20COEFICIENTES%20DE%20%c3%81REA%20EQUIVALENTE%20DA%20NBR%2012721%20COM%20USO%20DA%20METODOLOGIA%20BIM.pdf)
- [N via A] prim. · Mesmo Quadro 1: R1-B 58,64 m² real / 51,94 m² equivalente; R1-A **224,82** m² / 210,44 m². A apresentação do IBAPE arredonda para 106,4 e 224,8; a diferença é só de arredondamento. — mesmo link
- [N via A] prim. · **Área de cada espaço do R1-N** (Tabela 18, p. 52; Figura 3, p. 36, "adaptado de SINDUSCON-MG (2007)"): sala 17,43; área de serviço 5,55; BWC empregada 3,21; BWC social 3,61; BWC suíte 3,61; circulação 4,17; cozinha 8,97; dormitório 02 10,44; dormitório 03 10,18; dormitório suíte 11,91; varanda 28,48 m². Total da figura: 107,56 m². — mesmo link
- [N via A] prim. · **Critério de medição** (p. 36): o perímetro de cada dependência segue a NBR 12721, com a parede externa inteira e metade da parede entre cômodos; todas as paredes têm 15 cm. São áreas **reais** (com parede), não úteis. — mesmo link
- [N via A] prim. · O autor diz que a cartilha do Sinduscon "se limita a uma planta baixa arquitetônica" e que precisou adaptar cobertura e fachada (p. 35). A planta original não traz o desenho completo. — mesmo link
- [X] derivado · Soma da Tabela 18: 17,43 + 5,55 + 3,21 + 3,61 + 3,61 + 4,17 + 8,97 + 10,44 + 10,18 + 11,91 + 28,48 = **107,56 m²**, igual ao total da figura. A diferença de +1,12 m² (+1,05%) para os 106,44 m² oficiais vem do redesenho e não está explicada no TCC.
- [X] derivado · Sem a varanda: 107,56 − 28,48 = 79,08 m² de área real coberta e fechada. A varanda de 28,48 m² **inclui o abrigo para automóvel** (descrição oficial). Por isso não deve entrar na estatística de "varanda" sem marcação: é varanda e garagem juntas.
- [N via P] prim. · A apresentação do IBAPE dá RP1Q 39,56 m² (real = equivalente), PIS 991,5 / 978,09 m² e PP-B 1.415 / 927,08 m², **por edifício**. O PIS tem térreo e 4 pavimentos com 4 apartamentos de 2 dormitórios, sala, banheiro, cozinha e área de serviço por andar. O R1-N aparece cortado ("…sala, circulação,"). — [Maia, Workshop NBR 12.721, IBAPE, slide 9](https://biblioteca.ibape-nacional.com.br/wp-content/uploads/2020/02/Workshop-Formação-de-custo-com-base-na-Norma-ABNT-NBR-12.721-Avaliação-de-custos-unitários-de-construção-para-incorporação-Tacito-Maia.pdf)
- [N via A] prim. · Outro TCC (UFPE) transcreve os totais da seção 8.2 da NBR 12721:2006: PIS 991,45 / 978,09 m², PP-B 1.415,07 / 927,08 m², além dos totais de R8, R16 e PP-4 por edifício. **Não traz área por cômodo nem por unidade.** — [Alencar, TCC UFPE, Quadros 1–2](https://repositorio.ufpe.br/jspui/bitstream/123456789/46661/1/GUSTAVO%20HENRIQUE%20PEREIRA%20DE%20S%c3%81%20ALENCAR-UM%20ESTUDO%20DO%20CUSTO%20UNIT%c3%81RIO%20B%c3%81SICO_%20SINAPI%20X%20SINDUSCON.pdf)
- [P] prim. · O slide 30 do IBAPE, "PLANTA BAIXA", depois do slide 29 "CONDOMÍNIO RESIDENCIAL", é uma **casa-exemplo do exercício**, não um projeto-padrão: quarto 6,93; quarto 7,40; banheiro 2,09; circulação 0,99; sala 9,88; cozinha 5,31 m². Os rótulos ficam no interior dos cômodos (provável área útil). Padrão não declarado. Entrou em `casa-ibape-exemplo.csv` como `indefinido`. — [IBAPE, slide 30](https://biblioteca.ibape-nacional.com.br/wp-content/uploads/2020/02/Workshop-Formação-de-custo-com-base-na-Norma-ABNT-NBR-12.721-Avaliação-de-custos-unitários-de-construção-para-incorporação-Tacito-Maia.pdf)

### Inferências
- O R1-N é **um** ponto de referência do padrão normal, não uma amostra. O valor está em ser o único dado que liga área por cômodo a padrão de forma explícita e normativa.
- A suíte do R1-N (11,91 m²) é só 1,5 m² maior que os outros dormitórios (10,44 e 10,18 m²). O banheiro da suíte e o social têm o mesmo tamanho (3,61 m²). Pela norma, o padrão normal não pede suíte grande.
- Para comparar com área útil de mercado, é preciso descontar parede. Com paredes de 15 cm, um dormitório de cerca de 3 × 3,5 m perde aproximadamente 1 m² entre área real e útil. É estimativa [X] e não deve virar dado.

### Lacunas
- **R1-B, R1-A, RP1Q, PIS (por unidade), R8 e R16 (por unidade): área por cômodo não encontrada.** As plantas estão na NBR 12721:2006 (paga) e, segundo o TCC, na cartilha "Custo Unitário Básico (CUB/m²): principais aspectos" do Sinduscon-MG (2007). Duas buscas não acharam essa cartilha em PDF aberto.
- Não achei outro TCC que tenha redesenhado R1-B ou R1-A. As buscas por "R1-B planta área dos cômodos" e "R1-A quadro de áreas closet sala íntima" só trouxeram material genérico.

## 2. Há amostras publicadas de plantas de casas brasileiras com área por cômodo?

### Takeaway
**Nenhuma amostra acadêmica com área por cômodo de casas de padrão normal ou alto foi encontrada.** As duas dissertações sobre condomínios horizontais abertas (USP 2002, UFPA 2019) analisam plantas reais, mas publicam só área total, área por pavimento e observações qualitativas. As plantas aparecem como imagem sem rótulo de área. A literatura com tabelas por cômodo é de apartamentos ou de habitação social.

### Achados
- [A] prim. · Santos (2002), USP São Carlos, "Atrás dos Muros": **113 plantas** de unidades em condomínios horizontais fechados da RMSP, lançados de 1992 a 2000 e catalogados a partir de peças publicitárias. Classificação: isoladas, geminadas ou em bloco × 2, 3 ou 4+ dormitórios. 55,75% têm 3 dormitórios, 35,40% têm 4 ou mais e 8,85% têm 2. Dormitório de empregada não entra na contagem. — [Santos, D. M., 2002](https://teses.usp.br/teses/disponiveis/18/18131/tde-16042026-092334/publico/Santos_Denise_ME.pdf)
- [A] prim. · Santos (2002), observações sem tabela: há casas de 3 dormitórios "por volta de 80m²" e outras com mais de 300 m². Num tipo em bloco de 3 dormitórios, "todos os quartos possuem menos de 9m²". Nas casas isoladas de 4+ dormitórios (150 a 600 m²), as menores têm salas de jantar e estar integradas que "somam por volta de 22m²", e nas maiores as salas de estar "chegam a ter 60m²". Só 42,30% das isoladas de 4+ dormitórios têm sala íntima. São aproximações do texto e **não entraram em CSV**. — mesmo link
- [A] prim. · Rios (2019), UFPA, condomínios horizontais em Belém (Greenville I, Cidade Jardim I, Greenville Exclusive). As plantas têm só totais. Exemplos: sobrado de 162,58 m² (térreo 96,32 m² e superior 66,26 m², lote de 9–10 × 20 m, Greenville Exclusive, 2008); sobrado de 432,21 m² (térreo 193,71 m², superior 230,17 m², 4 suítes, Greenville I); casas de 195,69 m² e 167,66 m². As casas do Greenville Exclusive variam entre 170 e 190 m². **Sem área por cômodo legível**: as plantas são renders sem rótulo (Figura 29, p. 53). — [Rios, M. G., 2019](https://ppgau.propesp.ufpa.br/ARQUIVOS/dissertacoes/2019/Disserta%C3%A7%C3%A3o%20-%20Marylu%20Guedes%20Rios.pdf)
- trecho de busca · UTFPR Campo Mourão (2015): 9 plantas de conjuntos habitacionais (40–50 m²) com tabela de áreas internas por cômodo. É padrão **baixo** e fica fora deste recorte. Não abri. — [UTFPR](https://repositorio.utfpr.edu.br/jspui/bitstream/1/6333/3/CM_COECI_2015_2_27.pdf)
- trecho de busca · Bahia (CAR) publica plantas de casas de 2 e 3 quartos de interesse social com área por cômodo (ex.: sala de estar e jantar 13,34 m², cozinha 5,07 m²). Padrão baixo, não aberto, **não é dado**. — [CAR-BA, memorial](https://www.ba.gov.br/car/sites/site-car/files/2025-08/MEMORIAL%20DESCRITIVO%20CASA%202%20QUARTOS.pdf)

### Inferências
- Os acadêmicos tratam a casa de condomínio pela **tipologia** (agrupamento, número de dormitórios, presença de sala íntima ou suíte), não pela área de cada cômodo. Uma amostra acadêmica com área por cômodo de casas de padrão normal e alto teria de ser **construída** pela trilha a partir das plantas publicadas (Santos 2002, Rios 2019), medindo cotas. Isso seria derivado [X], e as imagens escaneadas de 2002 têm resolução baixa.

### Lacunas
- Não abri Becker (UFRGS, 2005) nem a dissertação da UFBA sobre condomínios (ela trata de apartamentos, segundo o trecho de busca).
- Não achei estudo de "sobrados geminados" de mercado com quadro de áreas.

## 3. Os catálogos de "projetos prontos" servem como amostra [P]? Com que viés?

### Takeaway
Servem, com cautela. Os textos dos catálogos (Projeto Pronto, Planta Pronta, Aquiprojetos, Plantas de Casas) **não trazem área por cômodo**, só total, lote e contagem de cômodos. Mas as **imagens das plantas do Projeto Pronto trazem "A = x,xx m²" em cada cômodo**. Transcrevi 17 casas térreas de 3 quartos (83 a 232 m²), 210 cômodos, a partir das imagens reunidas num artigo do blog Construindo Casas. O viés é forte: uma só empresa, só térreas de 3 quartos, plantas à venda e não casas construídas, cidade desconhecida.

### Achados
- [P] prim. · Projeto Pronto, página da casa T56: área construída 173,7 m², programa com 3 quartos (1 suíte com closet), garagem para 2, salas de estar e jantar, área gourmet, lavabo e depósito. **Sem área por cômodo no texto**, sem padrão declarado, lote "A CONSULTAR". — [Projeto Pronto T56](https://projetopronto.com/projeto_casa_3quartos_1suite_t56.html)
- [P] prim. · Planta Pronta: o catálogo dá só o tamanho do lote e os dormitórios. A página da casa 1003A ("alto padrão", 280 m², lote 15 × 35 m) lista hall, estar, jantar, TV, cozinha, área gourmet, lavabo, 3 suítes com closet, lavanderia e garagem para 2, **sem áreas**. O site tem um seletor de padrão de acabamento ("Econômico, Simples, Médio, Alto padrão, Luxo") que não é atributo do projeto. — [Planta Pronta, térreas](https://www.plantapronta.com.br/plantas-de-casas/-terreas); [1003A](https://www.plantapronta.com.br/projeto/1003A/projeto-de-casa-terrea-de-alto-padrao)
- [P] prim. · Aquiprojetos G47A: 73,52 m², lote 8 × 22 m, 3 quartos, 1 suíte, 2 banheiros, 1 vaga. **Sem área por cômodo.** — [Aquiprojetos G47A](https://aquiprojetos.com/planta-pronta-de-casa-terrea-com-garagem-g47a-0822.html)
- [P] prim. · Plantas de Casas, "10 plantas térreas com 3 quartos": só totais (94,77 a 148 m²), e várias contagens de quarto se contradizem entre título e ficha. **Sem área por cômodo.** — [plantasdecasas.com](https://plantasdecasas.com/10-plantas-de-casas-terreas-com-3-quartos/)
- [P] prim. · **Amostra transcrita**: Construindo Casas, "19 plantas de casas térreas com 3 quartos". O texto dá área total e dimensões externas de cada planta. As imagens 2 a 19 têm marca d'água "Projeto Pronto" e rótulo de área por cômodo; as plantas 1 e 11 não têm rótulos e ficaram de fora. Total: **17 casas**. — [Construindo Casas](https://construindocasas.com.br/blog/dicas/plantas-casas-terreas-3-quartos/)
- [X] derivado · Tipo de área: a soma dos cômodos rotulados dividida pela área total do artigo vai de 0,70 (planta 4) a 0,91 (planta 19), com mediana de 0,865 (soma por casa feita sobre o CSV; ex.: planta 2, 74,38/83 = 0,896). Isso é coerente com **área útil** (sem parede) contra **área construída**. As áreas do catálogo **não são comparáveis diretamente** com as do R1-N, que são áreas reais.

Casas transcritas (padrão pela regra [X] abaixo):

| Planta no artigo | Área total (m²) | Padrão [X] | Destaques do programa |
|---|---|---|---|
| 2 | 83 | normal (no limite) | 3 quartos sem suíte, 1 banheiro |
| 3 | 107 | normal | suíte, cozinha/jantar, área de serviço, varanda |
| 4 | 119 | normal | suíte, salas de estar e jantar separadas |
| 5 | 121 | normal | suíte com closet |
| 6 | 123 | normal | suíte de 18,03 m² |
| 7 | 130 | normal | varanda |
| 8 | 133 | normal | lavabo (lavatório e WC separados) |
| 9 | 135 | normal | garagem para 2 |
| 10 | 139 | normal | 2 vagas, cozinha/jantar |
| 12 | 146 | normal | — |
| 13 | 157 | normal | 2 vagas |
| 14 | 159 | normal | 2 vagas, sala de jantar e cozinha juntas |
| 15 | 165 | normal (no limite) | lavabo, 2 vagas |
| 16 | 196 | alto | área de lazer, lavabo |
| 17 | 220 | alto | edícula, home office, piscina |
| 18 | 221 | alto | 3 suítes, closet, edícula, home office, piscina |
| 19 | 232 | alto | edícula, piscina |

- **Regra de padrão [X]** (minha, para a etapa seguinte rever): ponto médio entre os totais dos projetos-padrão R1. Menos de 82,5 m² é baixo, (58,64 + 106,44)/2; de 82,5 a 165,6 m² é normal, (106,44 + 224,82)/2; acima de 165,6 m² é alto. A fonte não declara padrão; a área total é só um proxy de renda.
- **Mapeamento de tipos [X]**: "Suíte", ou "Suíte Master" se houver várias, → `quarto`; demais quartos e suítes secundárias → `quarto_solteiro`. Exceção: na planta 2, sem suíte, o "Quarto 3" com cama de casal → `quarto`. Nas plantas 3 e 19 um "Quarto 1" é maior que a suíte e continua `quarto_solteiro`. "Sala Estar/Jantar" e "Sala Estar" → `sala`; "Sala Jantar" sozinha → `sala_jantar`. "Cozinha/Jantar" e "Sala Jantar/Cozinha" → `outro`, para não inflar a cozinha. "Hall Ext." (entrada coberta) → `outro`; "Hall Int."/"Hall" → `hall`. "Edícula" (bancada, mesa ou sofá) → `area_gourmet`. "A. Lazer" e circulações externas → `outro`. O WC separado do lavabo da planta 8 e o "Lav." de 1,03 m² da edícula da planta 19 → `outro`. "Área Serv."/"Lavanderia" → `lavanderia`; "Home Office" → `escritorio`.
- **Omitidos por ilegibilidade**: "Hall" da planta 3 e "Hall Ext." da planta 15, cortados na borda da imagem; "Sala Jantar" da planta 16 (11,3x m², dígito encoberto pela mesa). O "Bwc" de 3,37 m² da planta 14 está parcialmente encoberto, mas legível com ampliação; ficou com a nota no rótulo.

**n por tipo de cômodo coletado** (todas as fontes, linhas de CSV; "casas" = unidades):

| room_type | normal: catálogo (13 casas) | normal: R1-N | alto: catálogo (4 casas) | indefinido: IBAPE-ex |
|---|---|---|---|---|
| quarto | 13 | 1 | 4 | 1 |
| quarto_solteiro | 26 | 2 | 8 | 1 |
| banheiro | 25 | 3 | 11 | 1 |
| sala | 13 | 1 | 4 | 1 |
| sala_jantar | 4 | 0 | 3 | 0 |
| cozinha | 9 | 1 | 4 | 1 |
| circulacao | 14 | 1 | 7 | 1 |
| garagem | 13 | 0 | 4 | 0 |
| lavanderia | 3 | 1 | 4 | 0 |
| hall | 5 | 0 | 2 | 0 |
| lavabo | 2 | 0 | 4 | 0 |
| varanda | 2 | 1 (com abrigo de auto) | 1 | 0 |
| closet | 1 | 0 | 1 | 0 |
| escritorio | 0 | 0 | 2 | 0 |
| area_gourmet | 0 | 0 | 3 | 0 |
| outro | 11 | 0 | 7 | 0 |

### Inferências
- **Viés de seleção** do catálogo: (1) uma só empresa e um só estilo de desenho, então as casas não são independentes (rótulos, módulos e circulação se repetem); (2) só térreas de 3 quartos, sem sobrado, sem 2 ou 4+ quartos; (3) plantas vendidas, não casas construídas, com renders mobiliados; (4) o blog escolheu as plantas para "inspirar", o que pode puxar para programas generosos; (5) sem cidade nem data de projeto (o ano é o do upload da imagem, 2021); (6) a área rotulada é provável área útil, sem definição publicada.
- Com n = 4 no alto padrão e 13 no normal, o P10 por bootstrap dará intervalos largos. É melhor juntar os padrões por quarto e apresentar o recorte por padrão só como indicação.
- O catálogo tem quartos secundários menores que o R1-N: 8,0 a 9,6 m² aparecem com frequência, contra 10,2 e 10,4 m² no R1-N, que é área real. Parte da diferença é parede; o resto, hipótese a testar na etapa estatística.

### Lacunas
- Não procurei outros catálogos com área rotulada na imagem: as imagens das páginas de produto do Projeto Pronto, de sobrados e de outros números de quartos. Seria a forma mais barata de ampliar o n, mas aumenta a dependência de uma só empresa.
- Não há catálogo com padrão de acabamento declarado por projeto.

## 4. Há conjunto aberto de plantas brasileiras com polígonos ou áreas? CubiCasa5K e RPLAN publicam estatística de área por tipo?

### Takeaway
Não achei conjunto aberto de plantas **brasileiras** com polígonos de cômodo. O CubiCasa5K (Finlândia) publica contagens, não áreas: 5.000 plantas e 68.877 cômodos anotados. Estatística de área por tipo teria de ser calculada a partir dos SVGs, o que fica fora deste escopo. Não abri o RPLAN.

### Achados
- [A, estrangeiro] prim. · CubiCasa5K: 5.000 plantas revisadas a partir de 15.000 imagens "mostly Finnish", divididas em 3.732 de alta qualidade arquitetônica, 992 de alta qualidade e 276 coloridas, com mais de 80 categorias. A Tabela 1 dá 83 classes de objeto, 68.877 cômodos, 136.676 ícones e 147.024 paredes. As Figuras 2–4 trazem resolução, frequência de classes e número de cômodos por imagem. **Não há estatística de área por tipo de cômodo.** — [Kalervo et al., 2019, arXiv:1904.01920, seção 3](https://arxiv.org/abs/1904.01920)
- trecho de busca · O DStruct2Design (Hugging Face) tem registros de cômodo com tipo e área, mas não é brasileiro e não foi aberto. — [Hugging Face](https://huggingface.co/datasets/ludolara/DStruct2Design-nightly)

### Inferências
- Para o Brasil, o caminho viável é montar uma amostra própria, transcrevendo plantas rotuladas como fiz com o catálogo, ou derivando áreas de plantas cotadas, sempre marcadas [X].

### Lacunas
- RPLAN: não abri o artigo; não sei se publica área por tipo.

## Fontes

| Fonte | URL | Rótulo | Leitura | O que deu |
|---|---|---|---|---|
| Lopes, TCC IF Sertão-PE (2025) | [PDF](https://releia.ifsertaope.edu.br/jspui/bitstream/123456789/1684/1/TCC%20-%20C%c3%81LCULO%20DOS%20COEFICIENTES%20DE%20%c3%81REA%20EQUIVALENTE%20DA%20NBR%2012721%20COM%20USO%20DA%20METODOLOGIA%20BIM.pdf) | [N] via [A] | prim. (texto, Tabela 18 e Figura 3 renderizada) | 11 cômodos do R1-N (área real); descrição completa do R1-N; totais de R1-B/N/A |
| Maia, Workshop NBR 12.721, IBAPE | [PDF](https://biblioteca.ibape-nacional.com.br/wp-content/uploads/2020/02/Workshop-Formação-de-custo-com-base-na-Norma-ABNT-NBR-12.721-Avaliação-de-custos-unitários-de-construção-para-incorporação-Tacito-Maia.pdf) | [N] via [P] | prim. (slides 9, 29, 30) | totais de R1, RP1Q, PIS e PP-B; casa-exemplo de 6 cômodos (slide 30) |
| Alencar, TCC UFPE | [PDF](https://repositorio.ufpe.br/jspui/bitstream/123456789/46661/1/GUSTAVO%20HENRIQUE%20PEREIRA%20DE%20S%c3%81%20ALENCAR-UM%20ESTUDO%20DO%20CUSTO%20UNIT%c3%81RIO%20B%c3%81SICO_%20SINAPI%20X%20SINDUSCON.pdf) | [N] via [A] | prim. (texto) | totais por edifício (PIS 991,45 m², PP-B 1.415,07 m², R8, R16); sem área por cômodo |
| Santos, dissertação USP São Carlos (2002) | [PDF](https://teses.usp.br/teses/disponiveis/18/18131/tde-16042026-092334/publico/Santos_Denise_ME.pdf) | [A] | prim. (texto OCR) | 113 plantas de condomínios da RMSP; distribuição por dormitórios; faixas qualitativas de área |
| Rios, dissertação UFPA (2019) | [PDF](https://ppgau.propesp.ufpa.br/ARQUIVOS/dissertacoes/2019/Disserta%C3%A7%C3%A3o%20-%20Marylu%20Guedes%20Rios.pdf) | [A] | prim. (texto e Figura 29) | totais por pavimento de casas em condomínios de Belém; sem área por cômodo |
| Construindo Casas (imagens do Projeto Pronto) | [página](https://construindocasas.com.br/blog/dicas/plantas-casas-terreas-3-quartos/) | [P] | prim. (17 imagens lidas) | 210 cômodos de 17 casas térreas de 3 quartos |
| Projeto Pronto T56 | [página](https://projetopronto.com/projeto_casa_3quartos_1suite_t56.html) | [P] | prim. | só total e programa |
| Planta Pronta (catálogo e 1003A) | [catálogo](https://www.plantapronta.com.br/plantas-de-casas/-terreas), [1003A](https://www.plantapronta.com.br/projeto/1003A/projeto-de-casa-terrea-de-alto-padrao) | [P] | prim. (parcial: 100 mil caracteres) | só lote, dormitórios e programa |
| Aquiprojetos G47A | [página](https://aquiprojetos.com/planta-pronta-de-casa-terrea-com-garagem-g47a-0822.html) | [P] | prim. | só total, lote e contagens |
| Plantas de Casas (10 térreas de 3 quartos) | [página](https://plantasdecasas.com/10-plantas-de-casas-terreas-com-3-quartos/) | [P] | prim. | só totais; contagens inconsistentes |
| Kalervo et al., CubiCasa5K (2019) | [arXiv](https://arxiv.org/abs/1904.01920) | [A] estrangeiro | prim. (seção 3, Tabela 1) | contagens; sem área por tipo |
| UTFPR Campo Mourão (2015) | [PDF](https://repositorio.utfpr.edu.br/jspui/bitstream/1/6333/3/CM_COECI_2015_2_27.pdf) | [A] | trecho de busca | pista: 9 plantas de baixo padrão com área por cômodo |
| CAR-BA, casas de 2 e 3 quartos | [PDF](https://www.ba.gov.br/car/sites/site-car/files/2025-08/MEMORIAL%20DESCRITIVO%20CASA%202%20QUARTOS.pdf) | [F/L-est] | trecho de busca | pista: áreas por cômodo de interesse social |

## Lacunas (consolidado)

1. **R1-B, R1-A, RP1Q e unidades do PIS, R8 e R16 sem área por cômodo.** Fonte provável: a NBR 12721:2006 (paga) ou a cartilha do Sinduscon-MG (2007), não localizada em PDF aberto. Sugestão para o responsável: verificar se tem acesso à norma ou à cartilha. Os valores podem ser registrados com citação, sem copiar texto.
2. **Nenhuma amostra acadêmica de casas de padrão normal ou alto com área por cômodo.** As dissertações abertas trazem tipologia e totais.
3. **Sobrados ausentes** dos dados transcritos: só térreas. Também faltam casas de 2 e de 4+ quartos de mercado.
4. **Padrão do catálogo é [X]** (proxy por área total). Nenhuma fonte de mercado declara padrão por casa.
5. **Mistura de área real e útil**: o R1-N é área real (com parede) e o catálogo é provável área útil. A etapa estatística deve tratar as duas separadamente ou documentar a correção.
6. **Dependência de uma só empresa** na amostra de mercado (Projeto Pronto): n efetivo menor que 17.
7. Cidade e ano de projeto desconhecidos no catálogo; o ano no CSV (2021) é o do upload das imagens.
8. Não abertos: Becker (UFRGS, 2005), UTFPR (2015), CAR-BA, RPLAN e outras pistas de baixo padrão (fora do recorte).
9. Não há `casa-summary.csv`: nenhuma fonte publica n, média ou percentis por cômodo de casa.
