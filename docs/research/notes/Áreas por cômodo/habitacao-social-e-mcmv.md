Criado em: 2026-12-06 · Trilha D5 · Status: nota de pesquisa (sem promoção para data/)

# Áreas por cômodo praticadas na habitação de interesse social (MCMV, PAR, COHAB, CDHU): recorte "padrão baixo"

Escopo: área de cada cômodo em plantas reais de habitação social brasileira, casa e apartamento, para a etapa seguinte calcular n, mínimo, P10, mediana, P90, máximo e bootstrap do P10. Rótulos de `data/README.md`: [F] programa federal, [A] acadêmico, [P] prática/notícia, [X] inferência ou cálculo do agente.

Modo de leitura: os PDFs foram baixados e convertidos em texto local (`pdftotext`). As tabelas com layout quebrado (Reis e Lay; Porangaba e Silva) e as plantas (IPEA; Topos) foram **renderizadas em imagem e lidas na figura**. "prim." = tabela ou texto aberto e lido; "derivado [X]" = área calculada pelo agente a partir das cotas; "trecho de busca" = só o resumo do buscador, que **não é dado** e não foi para o CSV.

Dados brutos (UTF-8 sem BOM, cabeçalho padrão da trilha), em `raw-data/`:

| Arquivo | Fonte | Linhas | Unidades |
|---|---|---|---|
| `social-reis-lay-2002.csv` | Reis e Lay, RM Porto Alegre, conjuntos de 1980 a 1996 | 83 | 5 apartamentos, 3 sobrados, 1 casa geminada, 2 "valores de conjunto" de casas, 5 tipos citados só no texto |
| `social-porangaba-silva-2022.csv` | Porangaba e Silva, MCMV Faixa 1, RM Aracaju | 71 | 10 tipos de UH multifamiliar |
| `social-villa-saramago-garcia-2016.csv` | Villa, Saramago e Garcia (IPEA, TD 2234), MCMV Faixa 1, Uberlândia | 13 | 1 casa térrea, 1 apartamento |
| `social-folz-martucci-topos.csv` | Folz e Martucci (*Topos*), CDHU | 6 | 2 apartamentos (derivado das cotas) |
| `social-ba-car-mcmvr-2025.csv` | CAR/Governo da Bahia, MCMV Rural | 7 | 1 casa térrea |
| `social-rezende-ufjf-2018.csv` | Rezende (UFJF), MCMV Faixa 1, Juiz de Fora | 6 | 1 UH em "sobrado" de 4 UH |
| `social-silva-unesp-2011.csv` | Silva (Unesp, TCC), CDHU, São José dos Campos | 2 | 1 apartamento (só cozinha e área de serviço) |
| `social-summary.csv` | Reis e Lay, médias das **moradias ocupadas** (após reformas) | 64 | 12 conjuntos |

Convenções usadas nos CSV [X]:
- "Estar/jantar" e "sala de estar e jantar" → `sala`. "Cozinha/jantar" → `outro` (rótulo mantido), para não inflar `cozinha`.
- Dormitório 1 ou "casal" → `quarto`; demais → `quarto_solteiro`. Quando a fonte não diz qual é o de casal (Bahia, Juiz de Fora, CDHU), o maior vai para `quarto`; o critério está na coluna `locator` ou neste texto.
- Sobrado em fita e casa geminada → `housing = casa`. "Casa sobreposta" e o "sobrado de 4 UH" de Juiz de Fora → `apartamento` (são unidades empilhadas, tratadas como multifamiliares pelas próprias fontes).
- `year` = ano de ocupação (Reis e Lay), de contratação (Aracaju), dos dados (IPEA, 2014) ou do documento (Bahia 2025; CDHU-SJC 2011). Vazio quando a fonte não diz.

## 1. Quais são as áreas por cômodo das unidades reais de HIS/MCMV, por casa e apartamento?

### Takeaway
Foram transcritas **33 unidades** (21 de apartamento e 12 de casa, contando os registros parciais), de 6 cidades ou regiões e de 1980 a 2025. Os apartamentos do MCMV Faixa 1 (Aracaju, Uberlândia e Juiz de Fora, 2010 a 2018) vão de sala 10,0 a 15,22 m², casal 7,32 a 9,86 m², segundo quarto 7,59 a 9,35 m², cozinha 3,95 a 6,50 m², banheiro 2,04 a 3,86 m² e área de serviço 1,38 a 3,06 m². As casas dos conjuntos COHAB/DEMHAB da década de 1980 são bem menores: casal de 5,60 m² e cozinha de 2,22 m² na Restinga. As casas térreas recentes lidas são só duas: uma do MCMV urbano (Uberlândia, casal 7,47 m²) e uma do MCMV Rural (Bahia, 8,76 m²).

### Cited Findings
**MCMV Faixa 1, RM de Aracaju (apartamentos e casas sobrepostas, contratados de 2010 a 2014)** [A] prim.
- Renda familiar de até R$ 1.800; 10 tipos de UH em 6 empreendimentos. Área útil total de 37,25 m² (Jaime Norberto Silva) a 57,90 m² (Getúlio Alves Barbosa, Padrão 2, 3 quartos). Todos acima do mínimo de 37,00 m² exigido de 2009 a 2016 (Tabela 1, p. 111) — [Porangaba e Silva 2022, *Projetar*](https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277)
- Tabela 1, p. 111. Valores de cada tipo, na ordem sala / casal / quarto 2 / quarto 3 / banho / cozinha / área de serviço / circulação:
  - Getúlio Alves Barbosa, Padrão 1: 15,12 / 9,12 / 9,35 / – / 2,89 / 5,85 / 3,06 / 1,80.
  - Getúlio Alves Barbosa, Padrão 2: 15,12 / 9,60 / 8,40 / 8,00 / 2,89 / 5,85 / 3,06 / 4,98.
  - Jaime Norberto Silva: 11,00 / 8,00 / 8,00 / – / 2,04 / 4,37 / 1,84 / 2,00.
  - José Raimundo dos Santos, Padrão 1: 13,35 / 9,17 / 8,32 / – / 2,91 / 3,95 / 2,04 / 3,12.
  - José Raimundo dos Santos, Padrão 2: 15,22 / 9,86 / 8,80 / – / 3,00 / 3,95 / 2,04 / 1,81.
  - Vida Nova Santa Maria (casa sobreposta; térreo e superior iguais): 10,52 / 8,26 / 8,21 / – / 3,86 / 5,29 / 1,54 / 1,89.
  - Zilda Arns: 10,89 / 8,04 / 8,04 / – / 3,66 / 4,50 / 2,52 / 3,13.
  - Gov. Marcelo Déda Chagas, Barra dos Coqueiros (casa sobreposta; térreo e superior iguais): 11,00 / 8,28 / 8,24 / – / 3,77 / 5,47 / 1,38 / 1,76.

  — [Porangaba e Silva 2022](https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277)
- Os autores observam que, nesses projetos, "os quartos de casal [têm] área útil igual ou maior que a área dos quartos (duplos) de solteiro". No Jaime Norberto Silva os dois quartos têm 8,00 m², formato quadrado — [Porangaba e Silva 2022](https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277)

**MCMV Faixa 1, Uberlândia (dados de 2014)** [A] prim., com rótulos de área lidos nas plantas.
- Residencial Jardim Sucupira, **casa térrea** em lote de 10 × 25 m, com 34,48 m² de área útil sem a área de serviço, que é externa e descoberta. Figura 8, p. 26: sala 9,61; quarto 01 7,47 (cama de casal no leiaute); quarto 02 7,47; cozinha 5,61; banho 2,34 m². A soma dos rótulos é 32,50 m²; a diferença para 34,48 m² deve ser a circulação, que não tem rótulo [X] — [Villa, Saramago e Garcia 2016, IPEA TD 2234](https://repositorio.ipea.gov.br/bitstream/11058/7196/1/td_2234.pdf)
- Residencial Baltimore, **apartamento** em bloco "H" com 4 UH por andar e 37,16 m² de área útil (p. 29). Figura 12, p. 30:
  - sala 10,95; quarto 01 7,32 (240 × 305 cm, de casal no leiaute do apto. 03); quarto 02 7,59 (345 × 220 cm);
  - cozinha 5,00; área de serviço 1,50; banho 2,40 (120 × 200 cm); hall íntimo 0,94; hall de entrada 1,46 m².
  - O rótulo está em baixa resolução, mas a soma das 8 áreas dá exatamente 37,16 m² e confere a leitura.

  — [Villa, Saramago e Garcia 2016](https://repositorio.ipea.gov.br/bitstream/11058/7196/1/td_2234.pdf)

**MCMV Faixa 1, Juiz de Fora (Residencial Miguel Marinho)** [A] prim.
- 344 UH em 86 "sobrados" isolados de 4 UH (2 no térreo e 2 em cima). Medidas do texto:
  - sala "aproximadamente dez metros quadrados (10,00 m²)" (p. 91);
  - cozinha integrada à sala, "aproximadamente 6,50 m²";
  - área de serviço 1,60 m² e banheiro 2,26 m² (p. 96–97);
  - "dois quartos com áreas de 7,70 m² e 7,95 m²".

  Dissertação de 2018; o ano de entrega não foi lido — [Rezende 2018, UFJF](https://repositorio.ufjf.br/jspui/bitstream/ufjf/9220/1/carlabernardesderezende.pdf)

**MCMV Rural, Bahia (memorial-padrão de 2025)** [F] prim.
- Casa rural térrea de 2 quartos, com 51,34 m² construídos e 40,01 m² úteis, adaptável a PCD. Programa:
  - quartos de 8,76 e 8,32 m²; sala de estar e jantar de 13,34 m²;
  - sanitário adaptável a PCD de 4,52 m²; cozinha de 5,07 m²;
  - área de serviço coberta de 2,13 m²; varanda coberta de 4,90 m².

  A ampliação prevista acrescenta um quarto e leva a área útil a 48,71 m² — [CAR-BA, Memorial descritivo casa 2 quartos](https://www.ba.gov.br/car/sites/site-car/files/2025-08/MEMORIAL%20DESCRITIVO%20CASA%202%20QUARTOS.pdf)

**CDHU (Estado de São Paulo)** [A]
- Tipo VI-22F: apartamento de 2 dormitórios com 37,81 m², "versão já modificada por separar o ambiente da cozinha e da sala". Tipo VI-22K: 44,95 m², "certo desperdício de área com a circulação" (p. 34–35), prim. — [Folz e Martucci, *Topos*](https://revista.fct.unesp.br/index.php/topos/article/download/2187/1993/6378)
- Derivado [X] das cotas das Figuras 6 e 7 (p. 35), que estão em baixa resolução:
  - VI-22F: dormitórios de 3,135 × 2,61 = 8,18 m² (os dois) e sala de 3,135 × 3,76 = 11,79 m², supondo a sala retangular.
  - VI-22K: dormitório 1 de 3,21 × 2,51 = 8,06 m², dormitório 2 de 3,21 × 2,41 = 7,74 m² e sala de 2,51 × 5,15 = 12,93 m².
  - Cozinha e banheiro não foram derivados, porque as cotas são ambíguas.
  - Ano do caderno de tipologias não lido; o artigo é posterior a 2001, porque cita o PAR, lançado nesse ano.

  — [Folz e Martucci](https://revista.fct.unesp.br/index.php/topos/article/download/2187/1993/6378)
- CDHU no Parque Interlagos, São José dos Campos: 524 UH, de 2 dormitórios (39,13 m²) e 3 dormitórios (55,55 m²). Moradoras "reclamaram do espaço da cozinha (4,87m²) e área de serviço (1,97m²)", prim. TCC de 2011 — [Silva 2011, Unesp](https://repositorio.unesp.br/server/api/core/bitstreams/c19c3842-185d-4d4a-8f10-84b6d8cda8d8/content)

**COHAB/DEMHAB, RM de Porto Alegre (conjuntos ocupados entre 1980 e 1996)** [A] prim.
- 374 UH em 12 conjuntos (blocos de apartamentos, sobrados em fita e casas), população de renda média/baixa. Tabelas 1 a 3 (p. 9–11): área de cada peça no **projeto original** e média nas **moradias ocupadas** — [Reis e Lay, *Ambiente Construído*](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755)
- Apartamentos de 2 dormitórios, projeto original (Tabela 1), na ordem estar/jantar / dorm. 1 / dorm. 2 / banheiro / cozinha / área de serviço / circulação:
  - Loureiro 1985: 9,26 / 9,12 / 7,87 / 2,52 / 5,03 / 1,8 / 1,35.
  - Guajuviras-blocos 1987: 9,24 / 7,2 / 7,2 / 2,39 / 4,1 / 2,17 / 1,52.
  - Angico 1987: 9,75 / 9 / 7,5 / 2,52 / 5,06 / 2,13 / 1,35.
  - Sapucaia 1981: 8,8 / 8 / 7 / 2,2 / 3,96 / 1,31 / 1,15.
  - Cavalhada 1984: 9,22 / 8,43 / 8,43 / 2,44 / 3,12 / 1,2 / 0,9.

  — [Reis e Lay](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755)
- Sobrados de 2 dormitórios, projeto original (Tabela 2), na ordem estar/jantar / dorm. 1 / dorm. 2 / banheiro / cozinha / circulação; sem área de serviço no projeto:
  - Santo Alfredo e São Jorge 1996 (mesma planta): 7,87 / 7,05 / 7,05 / 2,48 / 3,34 / 2,26.
  - Vale Verde 1991: 8,84 / 7,67 / 7,67 / 2,34 / 3,26 / 2,06.
  - João Vedana 1986: 9,87 / 7,62 / 7,62 / 2,09 / 4,13 / 2,26.

  — [Reis e Lay](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755)
- Casas, projeto original (Tabela 3):
  - Restinga 1980 (geminadas de 2 e 3 dormitórios): estar/jantar 9,90; todos os dormitórios 5,60; banheiro 1,80; cozinha 2,22 m².
  - Guajuviras 1987 e Costa e Silva 1981: valores do conjunto, com mais de um tipo e ocorrência em %. Guajuviras: estar 7,69 (47%), estar/jantar 8,04 (53%), dorm. 1 7,17, dorm. 2 5,27, dorm. 3 5,08, banheiro 2,19, cozinha 3,73, cozinha/jantar 5,48. Costa e Silva: estar 8,48, estar/jantar 11,01, dorm. 1 6,91, dorm. 2 6,35, dorm. 3 5,27, banheiro 2,28, cozinha 3,66, cozinha/jantar 6,38.

  — [Reis e Lay](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755)
- Texto, p. 15: extremos por tipo nas plantas originais.
  - Sala: de 11,08 m² (casa em fita de 2D, Costa e Silva) a 7,5 m² (casa isolada tipo B de 2D, Guajuviras).
  - Dorm. 1: de 9,12 m² (apto, Loureiro) a 5,6 m² (casas geminadas da Restinga, onde "não é possível colocar um armário com 60cm de profundidade").
  - Dorm. 2: de 8,57 m² (apto tipo 3, Sapucaia) a 5,04 m² (casa tipo B, Guajuviras).
  - Dorm. 3: de 5,8 m² (casa 3D isolada, Guajuviras) a 5,27 m² (casa 3D isolada, Costa e Silva).
  - Cozinha: de 6,38 m² (casa 3D isolada, Costa e Silva) a 2,22 m² (Restinga, que "tampouco acomoda[m] uma geladeira").

  — [Reis e Lay](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755)
- **Inconsistência na fonte**: o dorm. 3 da casa 3D isolada do Guajuviras é 5,8 m² no texto, mas a Tabela 3 traz 5,08 m² para o conjunto. Pode ser erro de digitação ou média de tipos; os dois valores foram transcritos com o seu localizador — [Reis e Lay](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755)

**Áreas totais, sem recorte por cômodo** (não entram no CSV por cômodo)
- BNH (1979): conjuntos de 2 quartos para renda de até 6 salários mínimos. Blocos de apartamentos de 42,45 a 56,91 m²; unifamiliares de 33,00 a 52,50 m². COHAB-SP: tipologia de 43,55 m² em 1987 e redução de cerca de 15% entre 1976 e 1987 (via Abiko e Faraco, 1998), sec. — [Folz e Martucci](https://revista.fct.unesp.br/index.php/topos/article/download/2187/1993/6378)
- CAIXA/PAR: "área útil mínima de 37 m², para unidades de dois quartos, sala, cozinha e banheiro", prim. no artigo — [Folz e Martucci](https://revista.fct.unesp.br/index.php/topos/article/download/2187/1993/6378)
- MCMV no Rio (Conjunto Ismael Silva e Zé Keti): casa térrea padrão de "cerca de 36 m² (32 m² de área interna)" e apartamento em prédio H com 39 m² úteis, sec. A dissertação também afirma que as especificações do MCMV "não estabelecem uma área mínima para as divisões" — [dissertação, FAUP 2019](https://repositorio-aberto.up.pt/bitstream/10216/124257/2/367444.pdf)
- Jataí-GO (Cidade Jardim I): casas de 40,656 m² construídos em lotes de 250 m², sem área por cômodo — [Silveira, PUC Goiás](https://tede2.pucgoias.edu.br/bitstream/tede/4798/2/Cynthia%20Rodrigues%20Silveira.pdf)

### Inferences
- [X] O recorte de **apartamento** está razoavelmente coberto: 21 unidades, das quais 12 completas da era MCMV/CDHU e 5 do período COHAB. O de **casa** é fraco: só 6 plantas completas (Restinga, 3 sobrados, Jardim Sucupira e Bahia Rural), e só 2 da era MCMV. É o mesmo viés já apontado no inventário.
- [X] O "casal" e o "solteiro" do MCMV quase não diferem (Aracaju: casal menos 2º quarto de −0,23 a +1,20 m²; Uberlândia: iguais ou o casal menor). Para o projeto, isso sugere que, no padrão baixo, "quarto" e "quarto_solteiro" podem compartilhar a faixa praticada, o que não ocorre nos padrões mais altos.
- [X] Planta idêntica repetida (casas sobrepostas térreo e superior em Aracaju; Santo Alfredo e São Jorge) infla n sem informação nova. Santo Alfredo e São Jorge foram registrados uma vez. Os pares de Aracaju foram mantidos porque a fonte os conta como tipos distintos, e a etapa de estatística deve decidir sobre eles.

### Gaps
- Nenhuma planta de casa térrea MCMV Faixa 1 urbana além do Jardim Sucupira teve áreas por cômodo lidas. A Fig. 16 da dissertação da FAUP ("casa térrea tipologia padrão MCMV") e a especificação CAIXA "casa 38 m²" ([MDR](https://antigo.mdr.gov.br/images/stories/ArquivosSNH/ArquivosPDF/Publicacoes/Especificacoes_CASA_Tabela_I-38m2-19122012.pdf), que falhou no download) são os próximos candidatos.
- Nas Tabelas 1 a 3 de Reis e Lay não li o município de cada conjunto; o CSV usa "RM Porto Alegre".

## 2. Qual é a menor área praticada por tipo, e como ela se compara aos mínimos do MCMV e aos mínimos pelo mobiliário?

### Takeaway
A cauda inferior está nos conjuntos COHAB dos anos 1980 (casal de 5,60 m², cozinha de 2,22 m², banheiro de 1,80 m², todos na Restinga, 1980). Na era MCMV (2010 em diante), os menores valores lidos são: casal 7,32 m² (apto, Uberlândia) e 7,47 m² (casa, Uberlândia); 2º quarto 7,47 m²; sala 9,61 m² (casa) e cerca de 10,0 m² (apto, Juiz de Fora); cozinha 3,95 m²; banheiro 2,04 m²; área de serviço 1,38 m². Ficam **abaixo** do mínimo de casal do catálogo atual (7,6 m², `giro-2021`) e **muito abaixo** dos mínimos funcionais de Elvan Silva (1982) citados por Porangaba e Silva.

### Cited Findings
- Menores valores por tipo na amostra transcrita (sem os "valores de conjunto"):
  - **sala**: casa 7,5 (Guajuviras tipo B, 1987); sobrado 7,87 (Santo Alfredo, 1996); apto 8,8 (Sapucaia, 1981); MCMV casa 9,61 e MCMV apto 10,00 aprox. (Juiz de Fora) e 10,52 (Vida Nova Santa Maria).
  - **quarto (casal)**: casa 5,60 (Restinga, 1980); apto 7,2 (Guajuviras-blocos, 1987); MCMV 7,32 (Baltimore) e 7,47 (Sucupira).
  - **quarto_solteiro**: casa 5,04 (Guajuviras tipo B); MCMV 7,47 (Sucupira) e 7,59 (Baltimore).
  - **cozinha**: casa 2,22 (Restinga); apto 3,12 (Cavalhada, 1984); MCMV 3,95 (José Raimundo dos Santos).
  - **banheiro**: casa 1,80 (Restinga); MCMV 2,04 (Jaime Norberto Silva, 2010).
  - **área de serviço**: apto 1,2 (Cavalhada); MCMV 1,38 (Marcelo Déda Chagas, 2014).
  - **circulação**: 0,9 (Cavalhada).

  Fontes: [Reis e Lay](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755), [Porangaba e Silva 2022](https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277), [Villa et al. 2016](https://repositorio.ipea.gov.br/bitstream/11058/7196/1/td_2234.pdf), [Rezende 2018](https://repositorio.ufjf.br/jspui/bitstream/ufjf/9220/1/carlabernardesderezende.pdf)
- Mínimos funcionais de Elvan Silva (1982), sec. via Porangaba e Silva:
  - sala de estar e jantar de 10,50 m² (4,20 × 2,50 m);
  - casal com "funcionalidade completa" a partir de 9,92 m² (3,10 × 3,20 m);
  - solteiro duplo a partir de 9,00 m² (2,50 × 3,60 m);
  - banheiro de 2,52 m² (retangular) ou 2,40 m² (quadrado ou L);
  - cozinha de 3,60 m² (2,40 × 1,50 m);
  - área de serviço de 3,36 m² (2,10 × 1,60 m, com tanque, máquina e prancha de passar).

  "Nenhum dos quartos (casal ou solteiro duplo) se aproxima" desses parâmetros nos 10 tipos de Aracaju, e o menor banheiro (2,04 m²) fica abaixo de Silva — [Porangaba e Silva 2022](https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277)
- **Contradição entre fontes secundárias sobre Silva (1982)**. A Tabela 5 de Folz e Martucci atribui a Silva: sala 10,50; cozinha 3,60; banheiro 2,52; dorm. 1 7,75; dorm. 2 5,00; área de serviço 2,10; total 31,47 m². Para quartos e área de serviço, esses números divergem dos de Porangaba e Silva (9,92, 9,00 e 3,36). Folz e Martucci dizem que Silva "apresentou várias hipóteses aumentando aos poucos as áreas", o que explica a divergência: são hipóteses diferentes do mesmo livro. O livro não foi aberto — [Folz e Martucci](https://revista.fct.unesp.br/index.php/topos/article/download/2187/1993/6378); [Porangaba e Silva 2022](https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277)
- Outras referências da mesma Tabela 5 (sec.), na ordem sala / cozinha / banheiro / dorm. 1 / dorm. 2:
  - Código Sanitário de SP (1978): 8,00 / 4,00 / 2,00 / 8,00 / 6,00.
  - Boueri (1989): 15,00 / 7,20 / 4,20 / 14,0 / 12,0 (área de serviço 5,40).
  - IPT (1988): 12–14 / 10–12 / 2,5–3,0 / 9–11 / 8–9.

  — [Folz e Martucci](https://revista.fct.unesp.br/index.php/topos/article/download/2187/1993/6378)
- Mínimos do MCMV: a dissertação da FAUP diz que as especificações não fixam área por cômodo e deixam o dimensionamento seguir o mobiliário. É o que o catálogo do projeto já registra a partir da trilha D2: a Portaria 725/2023 dá larguras mínimas por cômodo, não áreas, salvo a varanda de 1,5 m² (`data/room_types.yaml`, fonte `mcmv-725-2023`; não reconferido nesta nota) — [dissertação FAUP](https://repositorio-aberto.up.pt/bitstream/10216/124257/2/367444.pdf)

### Inferences
- [X] Contra o catálogo atual (`data/room_types.yaml`): `quarto` com mínimo de 7,6 m² (`giro-2021`) é **maior** que dois casais MCMV reais (7,32 e 7,47 m²) e que todos os dormitórios 1 dos conjuntos COHAB de casa. `quarto_solteiro` com mínimo de 6,0 m² (Logsdon) é respeitado por todos os quartos MCMV lidos, mas não pelas casas COHAB dos anos 1980 (5,04 a 5,80 m²). `cozinha` com conforto a partir de 3,6 m² fica acima das cozinhas COHAB (2,22 a 3,73 m²) e abaixo de todas as MCMV lidas (≥ 3,95 m²).
- [X] Pela DEC-0108 (o praticado não vira piso), o dado indica que o mínimo de casal de 7,6 m² é **mais exigente que a prática do MCMV**. Isso cabe como aviso, não como bloqueio, e coincide com a nota da própria fonte `giro-2021` no catálogo ("dormitório de casal de 7,62 m² resultante num MCMV real").
- [X] Houve um salto entre o período COHAB e o MCMV nos cômodos molhados e nos quartos (casal de 5,6–7,2 para 7,3–9,9 m²). A cauda inferior "histórica" não deve ser misturada com a do MCMV na mesma estatística sem a variável ano ou período.

### Gaps
- Não confirmei na Portaria 725/2023 se existe algum mínimo de área por cômodo; uso o que o catálogo do projeto já registra.
- Não li Elvan Silva (1982) em primeira mão; os números dele aqui são secundários e divergem entre si.

## 3. Alguma fonte publica média, desvio padrão, mínimo/máximo ou distribuição das áreas por cômodo na HIS?

### Takeaway
Não encontrei fonte com **desvio padrão ou distribuição** por cômodo. A única com médias é Reis e Lay: média da área de cada peça nas **moradias ocupadas** de cada conjunto, depois das reformas dos moradores, só entre as moradias que têm a peça. Ela usa testes não paramétricos (Kruskal-Wallis, Spearman), mas não publica dispersão nas tabelas lidas. Porangaba e Silva destacam o mínimo e o máximo de cada coluna de 10 tipos, mas como valores dos tipos, não como estatística.

### Cited Findings
- As médias das moradias ocupadas foram transcritas para `social-summary.csv`, 64 linhas, com a ocorrência (%) no localizador. Exemplos:
  - dorm. 1 sobe de 7,62 para 13,1 m² (João Vedana) e de 5,60 para 10 m² (Restinga);
  - cozinha das casas do Costa e Silva: 3,66 → 8,4 m²;
  - área útil das casas da Restinga: 26,27 → 86,74 m² (+230%).

  — [Reis e Lay, Tabelas 1 a 3](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755)
- A metodologia inclui "testes estatísticos não-paramétricos, tais como os testes de variação Kruskal-Wallis, de correlação Spearman, e tabulação cruzada", sobre questionários e levantamentos de 374 UH (126 com levantamento detalhado de mobiliário) — [Reis e Lay](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755)
- Porangaba e Silva marcam em azul e vermelho as maiores e menores áreas de cada coluna da Tabela 1 (10 tipos) — [Porangaba e Silva 2022](https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277)

### Inferences
- [X] As médias "ocupadas" de Reis e Lay medem a área **depois** da ampliação feita pelo morador, isto é, a preferência revelada. Elas não medem o projeto entregue. Servem de referência para a área "desejada" no padrão baixo, mas não devem ir para a mesma série das áreas de projeto.
- [X] Com as amostras desta nota, a etapa seguinte terá n de 17 a 21 por tipo em apartamento e de 3 a 10 em casa, já sem os "valores de conjunto" (contagem detalhada na seção 5). O bootstrap do P10 em casa terá intervalos largos.

### Gaps
- O desvio padrão das áreas do MCMV não aparece em nenhuma fonte aberta. O relatório LabCidade 2014 (pesquisa MCMV em SP) poderia ter tipologias; o link devolveu uma página HTML, não o PDF.

## 4. A área por cômodo muda entre faixas do MCMV, ou entre casa e apartamento?

### Takeaway
**Faixas**: todas as plantas MCMV com área por cômodo lidas são da **Faixa 1** (ou MCMV-Entidades/FDS e Rural). Não há dado para comparar com as Faixas 2 e 3. **Casa × apartamento**: nos conjuntos COHAB de Porto Alegre, as casas tinham cômodos menores que os apartamentos da mesma época. As casas eram embriões para ampliar, e os moradores de fato ampliaram. Na era MCMV, a única casa urbana lida (Uberlândia) tem sala menor e quartos parecidos com os dos apartamentos.

### Cited Findings
- Aracaju: os 10 tipos são Faixa 1 (renda de até R$ 1.800), 4 da iniciativa privada e 2 do PMCMV-Entidades (FDS). Getúlio Alves Barbosa é o único com tipo de 3 quartos (57,90 m²) e varanda — [Porangaba e Silva 2022](https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277)
- Uberlândia: Jardim Sucupira (casa, 34,48 m² úteis sem a área de serviço) e Baltimore (apto, 37,16 m²) são ambos Faixa 1 — [Villa et al. 2016](https://repositorio.ipea.gov.br/bitstream/11058/7196/1/td_2234.pdf)
- RM Porto Alegre, projeto original: dorm. 1 dos apartamentos de 7,2 a 9,12 m²; dos sobrados, de 7,05 a 7,67 m²; das casas, de 5,60 a 7,17 m². A área útil das casas cresceu entre 162,74% e 230,19% após a ocupação, contra 3,3% a 15,1% nos apartamentos — [Reis e Lay](https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755)
- "A casa isolada no lote possibilita a sua posterior ampliação, o que não ocorre com os apartamentos" — [Folz e Martucci](https://revista.fct.unesp.br/index.php/topos/article/download/2187/1993/6378)

### Inferences
- [X] O recorte casa/apartamento no padrão baixo confunde dois efeitos: o tipo de edificação e o projeto "embrião" para ampliação. Para o PyGridPlan, que desenha a casa final, a área de projeto da casa social subestima o que a família acaba usando. As médias "ocupadas" de Reis e Lay são o contraponto.
- [X] Sem dado por faixa, "padrão baixo" = Faixa 1 + COHAB/CDHU nesta nota. As Faixas 2 e 3 do MCMV ficam sem dado de cômodo.

### Gaps
- Faixas 2 e 3 do MCMV: nenhuma fonte aberta com área por cômodo. A notícia sobre São Paulo (área útil média de 40,9 → 35,6 m²) deu 403 e ficou como trecho de busca.

## 5. Contagem por tipo coletada (para a etapa de estatística)

Linhas dos CSV por cômodo. A primeira contagem tem tudo; "base" exclui os 2 registros "-conjunto" de Reis e Lay, que são valor do conjunto com tipos misturados. Os tipos citados só no texto ficam na base, porque são plantas reais, mas são extremos escolhidos pelos autores e enviesam a cauda; usar com essa ressalva.

| housing | room_type | todas | base |
|---|---|---|---|
| apartamento | sala | 19 | 19 |
| apartamento | quarto | 19 | 19 |
| apartamento | quarto_solteiro | 21 | 21 |
| apartamento | cozinha | 18 | 18 |
| apartamento | banheiro | 17 | 17 |
| apartamento | lavanderia | 18 | 18 |
| apartamento | circulacao | 17 | 17 |
| casa | sala | 12 | 8 |
| casa | quarto | 8 | 6 |
| casa | quarto_solteiro | 14 | 10 |
| casa | cozinha | 9 | 7 |
| casa | banheiro | 8 | 6 |
| casa | circulacao | 4 | 3 |
| casa | lavanderia | 1 | 1 |
| casa | varanda | 1 | 1 |
| casa | outro (cozinha/jantar) | 2 | 0 |

Plantas idênticas: os 2 pares de casas sobrepostas de Aracaju (térreo = superior) somam 2 em cada tipo de apartamento. Deduzidos os pares, os apartamentos ficam com n de 15 a 19.

## Fontes

| Fonte | URL | Rótulo | Leitura | O que deu |
|---|---|---|---|---|
| Reis e Lay, "Tipos arquitetônicos e dimensões dos espaços da habitação social", *Ambiente Construído* (aceito em 2002) | https://seer.ufrgs.br/index.php/ambienteconstruido/article/download/3424/1839/11755 | [A] | prim. (tabelas lidas em imagem) | 11 plantas de projeto com área por peça, 6 extremos por tipo, médias das moradias ocupadas de 12 conjuntos |
| Porangaba e Silva, "Funcionalidade das habitações do PMCMV na RM de Aracaju", *Projetar* v.7 n.1 (2022) | https://periodicos.ufrn.br/revprojetar/article/download/26694/15345/92277 | [A] | prim. (Tabela 1 em imagem) | 10 tipos MCMV Faixa 1 com área por cômodo; mínimos de Silva (1982), sec. |
| Villa, Saramago e Garcia, IPEA TD 2234 (2016) | https://repositorio.ipea.gov.br/bitstream/11058/7196/1/td_2234.pdf | [A] | prim. (rótulos das plantas, Fig. 8 e 12) | casa térrea e apartamento MCMV Faixa 1, Uberlândia |
| Folz e Martucci, "Habitação mínima", *Topos* (Unesp) | https://revista.fct.unesp.br/index.php/topos/article/download/2187/1993/6378 | [A] | prim. (texto); derivado [X] (cotas da Fig. 6 e 7) | CDHU VI-22F e VI-22K; tabela de mínimos recomendados (sec.); áreas totais BNH/COHAB/PAR |
| CAR-BA, Memorial descritivo casa 2 quartos, MCMV Rural (2025) | https://www.ba.gov.br/car/sites/site-car/files/2025-08/MEMORIAL%20DESCRITIVO%20CASA%202%20QUARTOS.pdf | [F] | prim. | 1 casa rural com área por cômodo |
| Rezende, dissertação UFJF (2018), Residencial Miguel Marinho | https://repositorio.ufjf.br/jspui/bitstream/ufjf/9220/1/carlabernardesderezende.pdf | [A] | prim. (texto; sala e cozinha "aproximadamente") | 1 UH MCMV Faixa 1 |
| Silva, TCC Unesp Guaratinguetá (2011), CDHU Parque Interlagos | https://repositorio.unesp.br/server/api/core/bitstreams/c19c3842-185d-4d4a-8f10-84b6d8cda8d8/content | [A] | prim. | cozinha e área de serviço de 1 apartamento CDHU |
| Dissertação FAUP (2019), Conjunto Ismael Silva e Zé Keti | https://repositorio-aberto.up.pt/bitstream/10216/124257/2/367444.pdf | [A] | prim. (texto) | áreas totais (36/32 m² casa; 39 m² apto) e afirmação de que o MCMV não fixa área por cômodo; sem área por cômodo |
| Silveira, dissertação PUC Goiás (Jataí) | https://tede2.pucgoias.edu.br/bitstream/tede/4798/2/Cynthia%20Rodrigues%20Silveira.pdf | [A] | prim. (busca no texto) | só área total (40,656 m²) |
| Barros, dissertação UFPE (Garanhuns) | https://repositorio.ufpe.br/bitstream/123456789/67017/1/DISSERTA%C3%87%C3%83O%20Bruna%20Matos%20de%20Barros.pdf | [A] | prim. (busca no texto) | nada por cômodo (apartamentos de 44 m²) |
| Saramago, Villa e Portilho, ENTAC 2016 | https://morahabitacao.com/wp-content/uploads/2015/07/entac-2016_saramago-villa-portilho.pdf | [A] | prim. (busca no texto) | repete o 34,48 m² do Jardim Sucupira; nada novo |
| Ferreira e Zambrano, SBQP (MCMV, Juiz de Fora) | https://eventos.antac.org.br/index.php/sbqp/article/download/3209/2663/9557 | [A] | prim. (busca no texto) | só áreas de expansão (27,94 e 25,30 m²); nada por cômodo |
| Pires, dissertação Unesp (mobiliário, Marília) | https://repositorio.unesp.br/server/api/core/bitstreams/4f55bee1-841b-4a35-99b1-e52a2c8a9418/content | [A] | aberto, só busca no texto | nada por cômodo no texto; as plantas não foram examinadas |
| Boueri Filho, Pedro e Scoaris, "Análise das exigências de área... MCMV", ENTECA 2011 (LNEC) | https://repositorio.lnec.pt/bitstream/123456789/1003015/1/Cn04%20-%20An%c3%a1lise%20das%20exig%c3%aancias%20de%20%c3%a1rea%20aplic%c3%a1veis%20%c3%a0s%20habita%c3%a7%c3%b5es%20do%20programa%20MCMV.pdf | [A] | **não abriu** (HTTP 500 no repositório, também na versão cLi03 e no handle) | só trecho de busca, ver lacunas |
| JC Concursos, "MCMV em SP: imóveis cada vez menores" | https://jcconcursos.com.br/noticia/brasil/minha-casa-minha-vida-em-sp-imoveis-estao-cada-vez-menores-indica-estudo-107697 | [P] | **não abriu** (HTTP 403) | só trecho de busca |

## Lacunas

- **LNEC (Boueri Filho, Pedro e Scoaris, 2011)**: o repositório devolveu HTTP 500 em todas as URLs tentadas (Cn04, cLi03, handle). Os trechos de busca falam numa casa de 37,7 m² construídos e 33,7 m² úteis, com sala de 9,9, casal de 7,7, 2º quarto de 7,2 e cozinha de 5,7 m², e num casal de "7,68 → 10,08 m²" com área útil de "33,69 → 38,91 m²" após a revisão do mobiliário. **São trechos de busca, não dados**, e não foram para o CSV. Vale tentar de novo: parece ser a planta de referência da CAIXA, justamente a peça que falta para a casa térrea MCMV.
- **Notícia de São Paulo** (área útil média de 40,9 m² em 2018 → 35,6 m² em 2022): HTTP 403. É área total e secundária; o estudo original não foi identificado.
- **Especificação CAIXA "casa 38 m²"** (MDR, 2012): o download falhou. Pode ter a planta com quadro de áreas.
- **LabCidade/FAU-USP, Pesquisa MCMV 2014**: o link devolveu HTML, não PDF.
- **Faixas 2 e 3 do MCMV, PAR (planta), COHAB-SP**: nenhuma área por cômodo encontrada.
- **Kowaltowski, Palermo, Leite, Logsdon**: não procurados nominalmente nesta rodada, por limite de tempo. Logsdon já está no catálogo como conforto. Elvan Silva (1982) só via fontes secundárias, que divergem entre si (seção 2).
- **Plantas de Folz e Martucci**: baixa resolução (98–118 ppi). As áreas são derivadas [X] e supõem salas retangulares; cozinha e banheiro não foram derivados.
- **Ano** desconhecido: tipologias CDHU (Folz e Martucci) e entrega do Miguel Marinho.
- Viés da amostra: Nordeste (Aracaju) e Sul (RM Porto Alegre) pesam mais; nenhum dado do Norte nem do Centro-Oeste por cômodo.
