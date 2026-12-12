# M1.3 — Forma livre, blocos destacados e edícula

Versão: 1.2 · Criado em: 2026-11-24 · Atualizado em: 2026-12-12 · Status: **design aprovado pelo responsável (S09, DEC-0152 a DEC-0160)**; a versão 1.1 aplica as respostas do responsável à trilha D4, a ventilação cruzada e a entrada pela varanda (S12); a versão 1.2 aplica as aprovações da E0 (DEC-0187) e as definições do plano da E1, marcadas **[A: plano E1]** e ainda à espera da aprovação dele. Implementação por etapas: E0 e M1.2 concluídos; a E1 é a próxima
Base: DEC-0145 (pedido), DEC-0144, DEC-0146 a DEC-0148 (conferência da S08), DEC-0108 (norma é referência, não teto), DEC-0059 (implantação), DEC-0019 a DEC-0021 (retrocesso) no [DECISOES.md](../../DECISOES.md); [mvp.md](mvp.md), seções 6, 8, 9 e 20 a 23; [m1-2-furniture-sizing.md](m1-2-furniture-sizing.md); [teoria do gerador](../theory/cpsat-generator.md).
Desenhos: [mockups/m1-3-form-families.html](mockups/m1-3-form-families.html).
Planos de implementação, um por etapa (DEC-0160): E1 em [m1-3-e1-forms.md](../plans/m1-3-e1-forms.md) (Proposta).
Trilha D4: [Implantação e áreas externas.md](../research/Implanta%C3%A7%C3%A3o%20e%20%C3%A1reas%20externas.md) (S10), com as respostas do responsável na S12. Marcas novas nesta versão: **[R: pN]** = resposta do responsável à pergunta N da D4; **[R: D4]** = mudança proposta no relatório da D4 e aceita pelo responsável com as recomendações (S12).

Marcas usadas: **[R]** decisão do responsável; **[A]** proposta do agente aprovada na conversa; **[X]** número ou regra do agente sem fonte, configurável; **[construtor]** fica para quem implementar. O que não tem marca é fato do código ou dos documentos. Rótulos de fonte, os do `data/README.md`: **[P]** prática ou mercado; **[L-fed]** lei federal; **[L-mun]** lei municipal, que vale só na cidade.

---

## 1. Intenção e o porquê

Na conferência da S08, as 4 alternativas da casa grande repetiam o mesmo retângulo na frente do lote, ocupavam uma fração pequena dele e deixavam cômodos sem parede externa. O responsável quer que a forma e a implantação variem entre as alternativas e que a planta possa ter mais de um bloco.

**O porquê [R]:** mais cômodos com janela, para dispensar duto e claraboia, e um lote mais bem usado. Numa casa média ou grande, o que se quer ganhar com o terreno que sobra é **área externa**: quintal, lazer, oficina, hobbies, esporte, academia, céu aberto.

**O que se mediu nas 16 plantas da conferência** (contando como "sem fachada" o cômodo inteiramente no interior da caixa da casa):

- 7 das 16 têm, fora a circulação, algum cômodo sem fachada: 4 de 4 na casa grande, 2 no programa básico, 1 nos 3 quartos, 0 no lote pequeno. A circulação não conta, porque nenhum tipo exige janela nela;
- na casa grande, a casa tem 11,4 a 11,8 m de largura numa faixa edificável de 12 m, por 9,5 a 10,4 m de profundidade, numa área de 22 m. São **três cômodos de espessura** nos dois sentidos: os do meio ficam sem janela;
- ela ocupa 24 a 27 % do lote, porque as áreas pedidas somam pouco perto de 450 m².

**O que os esquemas mostram** (os mesmos 12 cômodos, desenhados à mão pelo agente, exceto o 1º, que é saída real):

| Forma | Parede externa | Cômodos sem fachada, fora a circulação |
|---|---|---|
| Largo (alt-1 da conferência) | 42 m | 2 banheiros |
| Comprido | 45 m (+7 %) | nenhum |
| L | 50 m (+18 %) | nenhum |
| U com pátio | 67 m (+60 %) | nenhum |
| Casa + bloco com cômodos já pedidos | 60 m (+42 %) | nenhum |

A conclusão é que o perímetro não é o objetivo: **7 % a mais bastam no esquema comprido**, e o U custa 60 %. Os esquemas são ilustração, não prova de que o gerador os alcança. O da última linha separa o escritório, o que a regra 4.1 depois proibiu, e vale só como desenho.

**Cuidado:** ser comprido não basta. Três plantas da conferência (a alt-2 dos 3 quartos e as alt-3 e alt-4 do programa básico) são mais profundas que largas e têm banheiro sem janela. Quem garante a janela é a regra da janela (7.2), não a proporção.

## 2. Objetivos, não-objetivos e anti-objetivos

### Objetivos
1. As 4 alternativas mostram **ideias diferentes de casa**: uma por família de forma, quando o lote permite.
2. Os cômodos que pedem janela têm fachada real, sem duto nem claraboia, sempre que o programa e o lote permitirem, em **todas** as alternativas (7.2).
3. O usuário pede blocos (edícula, oficina, rancho), áreas com medida (piscina, quadra, horta) e quintal mínimo, com relações entre eles ("oficina perto da piscina").
4. A planta guarda blocos, áreas e caminhos, sem quebrar as plantas e os pedidos atuais e sem impedir o 3D.
5. A nota compara formas pelo que elas entregam, e não pela compacidade.
6. Não passar do tempo de hoje para 4 alternativas (linha de base medida logo antes da E1, depois do M1.2).

### Não-objetivos
- Chegar à meta de ~20 s (design 8). Nenhuma das abordagens consideradas promete isso.
- Pátio fechado dos quatro lados (forma em O) gerado pelo app. O MCMV proíbe, no programa, sala e dormitório ventilando por poço, e o tipo `patio` pedido já existe (o pátio pedido segue a seção 9).
- Casa girada em relação à frente (paredes não paralelas), cômodos em L, lote não retangular, mais de um pavimento.
- Portão, carro na rua, calçada pública, paisagismo e relevo.
- Escolher a família antes de gerar e "quero mais como esta": ficam para o M2.
- Portas e janelas (M4). O M1.3 só garante fachada e passagem possível, como o M1.

### Anti-objetivos (fracasso mesmo funcionando)
- **Quatro vezes a mesma forma.** É o problema que originou o marco.
- **Cômodo inventado sem o usuário saber.** Só com o modo surpresa ligado, e sempre marcado.
- **Bloco pedido que some em silêncio.** Se não couber, o app diz por quê.
- **Perímetro por perímetro.** Recorte sem utilidade, que encarece a obra.
- **Medida inventada** de piscina, quadra ou oficina.
- **Aumentar a casa além dos m² pedidos** só para encher o lote.

## 3. Restrições

- O M1.2 e a calibração 2 mexem no `cpsat.py`. Nenhuma etapa do M1.3 corre junto com elas.
- Reprodutibilidade: o contrato da seção 22.5 do mvp.md continua (mesmo pedido, semente e orçamento dão as mesmas plantas).
- Hoje cada alternativa da casa grande leva ≈ 38 s (151 s para 4, DEC-0149). **[v1.2: 257,2 s para 4 na E0 e 242,2 s depois do M1.2 (DEC-0182, DEC-0200); a linha de base da E1 é medida na tarefa 0 do plano dela, depois da tarefa G.]**
- **Calibração 2 (em andamento quando este documento foi escrito).** O plano dela, ainda sem o ok do responsável, já inclui a fachada só a 1,50 m da divisa (a rua conta), as janelas como restrição antes de relaxar, o banheiro social, a entrada e o corredor sem sobra. O M1.3 **usa** o que ela entregar e não repete. Antes da E1, conferir o que foi de fato entregue e ajustar as seções 7, 9 e 10. **[S12: a calibração 2 foi aprovada na conferência visual e fechou o M1.1; o que ela entregou está no mvp.md, seção 24.]**
- `src/` e `tests/` não mudam com este documento, e o que muda no mvp.md está na seção 14. **[S12: as correções da D4 a `data/` e ao mvp.md (20.1 e 22.2) já foram aplicadas, fora das etapas.]**

## 4. O que é pedido e o que é proposto

### 4.1 As três origens de um bloco ou cômodo [R]

| Origem | Quando | Regra |
|---|---|---|
| **Pedido pelo usuário** | "quero uma edícula com passagem coberta até a casa e uma oficina perto da piscina" | as formas em que ele não cabe saem da lista; se não couber em nenhuma, saem as plantas **sem** ele, com o motivo em destaque [R: B1]. O mesmo vale para uma área pedida |
| **Separação do que foi pedido** | um cômodo já pedido e destacável sai da casa | no máximo 1 das 4 alternativas, sem cômodo novo |
| **Acréscimo do gerador** | só com o modo surpresa ligado pelo usuário, que sabe do risco | pode ser bloco ou cômodo interno (a despensa perto da cozinha); sai marcado como "sugerido"; desligado por padrão |

Com o modo surpresa desligado, sobra de lote vira só um **texto** no relatório: "cabe uma edícula de até X m² no fundo".

Se vários elementos pedidos não couberem juntos, a ordem de retirada é: áreas, depois blocos, sempre os últimos do pedido primeiro [X]. A planta sem um elemento pedido forma um grupo à parte na nota (7.3).

**Destacáveis por padrão [A]:** `lavanderia`, `deposito`, `area_gourmet` e `garagem`, com três limites:
- `deposito` só sai se o usuário informou a área; `area_gourmet`, se ele informou a área ou confirmou o valor sugerido (4.5). O catálogo não tem medida dos dois;
- `garagem` (a fechada) sai com um acesso de carro **reto** de 2,75 m livres [X] até a rua, medidos entre a face da casa e a do muro [R: p7]. O abrigo aberto não é destacável: é um tipo próprio (4.3, 8.3);
- sai **um** cômodo por planta.

O `escritorio` **não** sai sozinho da casa [R]; só a pedido. Quarto, sala, cozinha e banheiro, só a pedido. O usuário muda isso por cômodo.

**O modo surpresa** (que cômodos, quantos, em que ponto do fluxo) tem brainstorming próprio antes da E5. Este documento fixa só o consentimento, a marcação e o grupo separado na nota.

### 4.2 Três tipos de elemento no lote [A]

| Tipo | Exemplos | Como entra |
|---|---|---|
| Bloco construído | casa, edícula, oficina, rancho, academia | tem cômodos e paredes; o gerador desenha por dentro |
| Área com medida | piscina, quadra, horta, deck, vaga descoberta | retângulo sem paredes, posicionado pelo gerador; o usuário dá a medida ou parte de um preset [P] editável: piscina e horta primeiro, depois as quadras, todos na E2 [R: p9]. Deck e vaga descoberta: o usuário informa (a vaga parte de 2,50 × 5,00 m, do catálogo) |
| Sobra com nome | quintal, jardim | o que fica livre; aceita um mínimo em m² |

Uma área gourmet ou varanda coberta é **cômodo externo** do catálogo, dentro de um bloco. Uma quadra coberta é um bloco.

### 4.3 Posição padrão dos anexos [R]

Edícula, oficina e rancho pedidos ficam **encostados no fundo, numa lateral ou no canto**, salvo menção específica.

- **Encostado** tem o mesmo sentido do encosto da casa hoje: a face externa da parede fica na divisa, com o eixo no primeiro múltiplo de 100 mm, e a parede do bloco faz o papel do muro naquele trecho.
- O lado encostado não tem janela (Código Civil, art. 1.301), e o bloco abre as janelas para o quintal.
- O encosto zera o recuo recomendado daquele lado por decisão do responsável; a planta leva o aviso "confira a lei do seu município".
- No fundo e nas laterais, o anexo não segue os recuos da casa. A preferência é encostar (0 m) ou deixar pelo menos 1,50 m até a divisa; uma distância entre as duas é aceita, com o aviso "sem janela neste lado" [R: p2]. As leis lidas na D4 dão 0 m sem abertura ou 1,50 m com abertura, e nenhuma usa os 0,90 m da versão 1.0.
- O aviso `annex_setback` cita o que varia por cidade: altura (1 pavimento), comprimento na divisa e esquina. O rancho encostado tem parede cega na divisa [X, R: D4]. Forno ou fogão a lenha encostado na parede divisória leva aviso próprio (Código Civil, art. 1.308, que não fixa distância); a churrasqueira entra por analogia [X], porque o artigo não a cita pelo nome. O aviso diz que depende de fumaça e calor, não de medida.
- O recuo frontal vale para todos os blocos, **menos o abrigo de carro aberto, que pode ficar no recuo frontal por padrão** [R: p5, "é comum"]. A garagem fechada segue o recuo. Proposta do agente [X]: o abrigo no recuo leva o aviso "confira a lei do seu município", porque a única dispensa vigente lida para casa é a do Rio (LC 198/2019, art. 31, IV: estacionamento coberto em telha vã, 1 pavimento).
- O bloco que o **gerador** formou com um cômodo destacado não encosta por padrão: fica perto da casa (4.4).

### 4.4 Ligação entre a casa e um bloco [R: opção B]

| Bloco | Ligação padrão |
|---|---|
| formado pelo gerador com cômodo de **uso diário** (`lavanderia`) | **passagem coberta curta** (até 3,0 m [X]); se não der, a lavanderia fica na casa |
| formado pelo gerador com os demais (`deposito`, `garagem`, `area_gourmet`) | caminho aberto |
| pedido pelo usuário (edícula, oficina, rancho) | caminho aberto, salvo `link: covered` |

Todo bloco tem um caminho, coberto ou não, até a casa ou até a frente do lote. O caminho que parte da casa sai de um **cômodo atravessável**, coberto ou não.

- **Largura:** 0,90 m como piso [X], com 1,20 m como opção do usuário [R: p3]. Nenhum texto lido fixa a largura de um caminho de casa; o 0,90 m é analogia com o corredor interno.
- **Passagem coberta [X]:** cobertura sem paredes laterais, com até 3,00 m de largura e fora da frente de uma janela exigida; altura de 2,50 m como atributo. O "3,00 m" das leis lidas (SP, Cariacica) é largura máxima, não comprimento; o comprimento automático de até 3,0 m continua sem fonte.

### 4.5 Modelos prontos [A]

Preenchem o pedido e são editáveis. As medidas dos cômodos vêm do catálogo. Onde ele não tem, o modelo **sugere um valor rotulado** [P], que o usuário confirma ou muda: oficina 15 ou 24 m²; área gourmet 9, 13 a 18 ou 23 m² (6, 8 ou 10 lugares); academia 9 m² [R: p9]. São medidas de mercado [P], quase todas dos EUA, e a da área gourmet também depende de contas do agente [X]; nenhuma é mínimo. O depósito continua pedindo a área, porque não tem fonte.

| Modelo | Cômodos | Área sem fonte no catálogo |
|---|---|---|
| Edícula de hóspedes | quarto, banheiro | não |
| Edícula completa | sala, cozinha, quarto, banheiro | não |
| Área de lazer | área gourmet, lavabo | sugere |
| Rancho | área gourmet, depósito [X], lavabo opcional, ligado [R: p10] | sugere a do gourmet; pede a do depósito |
| Oficina | oficina | sugere |

A edícula completa leva o aviso "unidade habitacional: confira a lei do seu município", e não "a lei proíbe": Curitiba (Decreto 2.397/2023) proíbe a edícula como moradia independente, mas admite até 3 habitações no lote, conforme a zona; SJC e Londrina admitem. Ela tem um caminho próprio até a rua, que não passa pela casa [X, R: D4].

### 4.6 Casa maior ou mais área externa [R]

Os m² pedidos são respeitados. A preferência `space_priority`, de −2 (casa maior) a +2 (mais área externa), com padrão **+1 [A]**, decide o resto:

| Valor | Cômodo sem área informada | Peso do critério `outdoor` [X, calibrar] |
|---|---|---|
| −2, −1 | alvo no fim da faixa de conforto | 0 |
| 0 | alvo atual (início da faixa) | 0,5 |
| +1 | alvo atual | 1,0 |
| +2 | alvo atual | 2,0 |

Área informada pelo usuário nunca muda.

## 5. Abordagens consideradas

| | 1. Solver único | **2. Implantação primeiro, planta depois (escolhida [R])** | 3. Casa montada por alas |
|---|---|---|---|
| Ideia | uma malha do lote inteiro decide tudo junto | um modelo pequeno posiciona envelopes; o solver atual desenha cada bloco; um ajuste fecha | cada ala é uma minicasa com malha própria, coladas depois |
| Forma | recortes livres | a família define a silhueta e o formato da malha | L e U naturais |
| Qualidade | vê tudo ao mesmo tempo | a casa não renegocia espaço depois de implantada | fixa quem mora em cada ala antes da planta |
| Tempo [hipótese] | tende a piorar | casa perto de hoje ou menos; bloco pequeno em segundos (4 cômodos: 1,8 s por 4 alternativas hoje) | o mais rápido |
| Código | reescreve o gerador | reaproveita | reescreve acesso e adjacência entre malhas |
| Pedido inviável | não diz qual parte falhou | diz qual elemento não coube | diz, mas pode ser culpa da divisão |

O responsável escolheu a 2 e pediu que ela incorpore o ponto forte da 1: **que o solver veja as escolhas futuras** (seção 6). A 3 fica como plano B para o U.

## 6. Algoritmo: implantação que enxerga a planta

```
pedido
  │
  ▼
0. CONTAS RÁPIDAS     por bloco e família, descarta o que não cabe
  ▼
1. IMPLANTAÇÃO        esquemas de envelopes no lote, comparados por uma previsão
  │  ▲
  │  └── volta com motivo (nº fixo de voltas)
  ▼
2. PLANTA DA CASA     solver atual, dentro do envelope, sabendo o que há em cada lado
  ▼
3. PLANTA DOS DEMAIS BLOCOS
  ▼
4. AJUSTE             implantação de novo, com as medidas reais e a topologia fixa
  ▼
validação e nota da planta inteira
```

### 6.1 Contas rápidas

Para cada bloco e família, sem solver:

1. **Área (descarta):** a soma dos mínimos (na regra atual: o maior entre o mínimo do tipo e 0,7 × o alvo) cabe no envelope máximo, descontado o vazio mínimo da família.
2. **Lados (descarta):** todo cômodo cabe em algum sentido. Depois do M1.2, com a escada de medidas.
3. **Fachada (só previsão):** soma das menores larguras de quem pede janela ÷ perímetro com janela possível. Não descarta, porque um cômodo pode tomar janela por um canto vazio com contato de só 0,90 m, ou através de um cômodo externo.

As duas primeiras são condições necessárias: reprovar é prova de inviabilidade. Passar não garante nada.

### 6.2 Implantação

Um modelo CP-SAT pequeno, na mesma grade de 100 mm e com a mesma configuração reprodutível da seção 22.5 do mvp.md.

- **Envelope da casa:** a silhueta da família, e não só a caixa. Largo e comprido são um retângulo; o L são dois e o U são três, com o vazio no lugar escolhido. A área externa pode ficar **dentro do vazio**. Os demais blocos são um retângulo.
- **Tamanho:** a área bruta do envelope da casa fica entre a soma dos alvos e 1,3 × ela [X, calibrar], mais o vazio da família. O objetivo tem um termo que puxa para o meio da faixa. Sem esse piso, todos os outros termos empurrariam para a menor casa possível.
- **Variáveis:** posição e tamanho dos envelopes; posição e giro de 90° das áreas com medida; caminhos de um trecho reto ou em L, com pelo menos 0,90 m de largura; o acesso de carro, quando há garagem destacada (4.1).
- **Restrições:** dentro do lote; recuos (casa, menos o abrigo de carro aberto, que pode ocupar o recuo frontal, 4.3) ou encosto (anexos, 4.3); nada se sobrepõe; pelo menos 0,90 m entre blocos, salvo os ligados por passagem coberta; caminho da casa ou da frente até cada bloco; acesso de carro **reto**, com pelo menos 2,75 m livres [X], da frente do lote até a garagem destacada [R: p7]; quintal mínimo pedido.
- **Objetivo (a previsão):** tamanho da casa; relações entre blocos e áreas; a preferência por 1,50 m entre blocos [R: p1]; sol da casa (lado norte livre); lados com janela possível e a conta de fachada; área externa aproveitável (7.3); caminhos curtos.
- **Saída:** um número fixo de esquemas por família, em ordem de previsão [construtor: número].

O que a implantação manda para a planta da casa é um **contrato**: caixa máxima, família, posição da âncora (frente e esquerda, centro ou direita), canto e tamanho mínimo do vazio quando algo foi posto nele, e o contexto de cada lado (6.3).

O quintal mínimo pedido é rígido até a negociação do M6, como os mínimos e os recuos (mvp.md 5.2).

**Na etapa E1 a implantação ainda não existe:** a casa continua na frente e centralizada, e as famílias variam só a forma. Essa implantação continua o padrão quando não há áreas nem blocos a acomodar.

### 6.3 A casa olha para fora

A planta da casa recebe, por lado (frente, fundo, esquerda, direita):
- **o que há ali:** divisa, bloco ou área, com a distância;
- **se o lado aceita janela:** 1,50 m livres até a divisa ou até outro bloco (seção 10). A frente sempre aceita.

Com isso, o objetivo da fase 1 ganha termos por lado, sobre o `on_side` que já existe: uma relação "perto" entre um cômodo e uma área ou bloco premia o cômodo no lado que olha para ela; "longe" premia o lado oposto. Se há um caminho saindo da casa, coberto ou não, um cômodo atravessável toca o lado de onde ele sai.

A calibração 2 compara cada planta com o espelho dela e fica com a melhor (DEC-0168). Com contexto diferente entre esquerda e direita, essa troca fica **proibida**, porque levaria a piscina para o outro lado.

Sem relação pedida, valem preferências fracas [X]: sala para piscina e jardim; cozinha para área gourmet e edícula; quarto longe da quadra. São critérios, com peso baixo.

### 6.4 Planta por bloco

Cada bloco é resolvido pelo gerador atual (malha, duas fases), com:
- **limites no lugar de medidas:** o envelope é um teto, e o bloco pode sair menor;
- a **família** (seção 7.1), que define os vazios e o formato da malha;
- a **entrada**: na casa, a frente (e as regras da DEC-0148); nos outros blocos, um cômodo atravessável no lado por onde chega o caminho. Num bloco **sem** cômodo atravessável (edícula de hóspedes), a entrada é direto no quarto; a exigência atual de um atravessável na entrada vale só para os blocos que têm algum;
- as regras de circulação, banheiro social e zoneamento **só na casa**. Nos anexos valem mínimos, acesso e janela.

### 6.5 Volta com motivo

Se um bloco for **provado** inviável, a implantação recebe uma restrição nova e tenta de novo, até um número fixo de voltas. A restrição proíbe aquela caixa e as menores que ela **com a mesma família e o mesmo contexto** (lados com janela, lado do caminho, vazio reservado). Sem o contexto, o corte eliminaria esquemas viáveis e daria um "não coube" falso.

Se estourar o orçamento sem prova, tenta o esquema seguinte, sem aprender nada. O motivo fica no formato do mvp.md 6.4 (etapa, elemento, tipo, valor, explicação) e vira a mensagem de "não coube".

### 6.6 Ajuste

Com as topologias e os tamanhos reais, a implantação roda uma última vez: ajusta caminhos e passagem coberta e amplia o quintal. O ajuste **não pode** reduzir para menos de 1,50 m um afastamento que contou como fachada, nem mudar o lado em que um vizinho estava.

A casa pode sair menor que o envelope, o que afasta os anexos. A passagem coberta automática (até 3,0 m) é conferida aqui: o bloco destacado pelo gerador se aproxima da casa; se ainda passar de 3,0 m, a alternativa é descartada. Os anexos pedidos continuam encostados, e a passagem coberta pedida pelo usuário tem o comprimento que der.

### 6.7 Sonda curta (não adotada)

Uma busca curta da planta em 2 ou 3 esquemas antes do orçamento completo. **Não entra [R: DEC-0184, DEC-0187]:** no S6, a sonda de 2 lotes custou ~20 % de uma alternativa, mas, pelo limiar de 0,10, descartaria famílias que o orçamento completo mantém.

### 6.8 Custo e reprodutibilidade

- As etapas rodam em ordem fixa, com orçamento em lotes, sementes derivadas da semente do pedido e número fixo de esquemas e voltas. Nenhum relógio.
- **Teto de resoluções da casa por rodada: 4, igual a K** [R: DEC-0186, DEC-0187], contando famílias descartadas, voltas e vagas completadas. Ao atingir o teto, a rodada entrega o que tem e diz o motivo (DEC-0138).
  - **Resolução** [A: plano E1] é uma chamada do solver da casa (fase 1 e polimento) que devolve planta ou esgota o orçamento. A prova de inviabilidade não conta; a planta rejeitada pela validação conta.
  - Com K diferente de 4, o teto é `max(K, número de famílias)` [A: plano E1]: com K = 1, as 3 famílias da E1 rodam e sai a melhor.
  - O teto só para a rodada depois da 1.ª planta [A: plano E1]. Antes dela, valem as regras de hoje (o orçamento esgotado tira a família do nível de janela), e nenhum pedido que hoje dá planta passa a dar erro por causa do teto.
- O custo da casa é o de hoje, vezes o número de resoluções dela. O dos anexos se soma, com a hipótese de segundos por bloco.
- Os esquemas de casa iguais entre si (mesma família, mesmo envelope) não se resolvem duas vezes.

**O que se perde em relação ao solver único:** a implantação decide com uma previsão e pode deixar passar uma combinação ótima.

## 7. Forma, diversidade e nota

### 7.1 Famílias

| Família | Como o solver a impõe | Malha [R: DEC-0183, DEC-0187] | Etapa |
|---|---|---|---|
| Largo | sem vazio; largura ≥ 1,15 × profundidade [X], nas medidas externas | 6 × 6 (hoje) | E1 |
| Comprido | sem vazio; profundidade ≥ 1,15 × largura [X], nas medidas externas | 4 × 8 | E1 |
| L | um vazio num dos dois cantos do fundo, escolhido pelo solver, com cada lado ≥ 1,50 m (o `window_min_distance_mm`) e área ≥ 10 % da caixa [X] | 6 × 6 | E1 |
| U | um vazio no meio do fundo, com os mesmos limites e fundo ≤ largura | 8 × 8, sem alas | E4 |
| Casa + bloco | um destacável sai; a casa segue a família de maior nota entre as mantidas | a da casa | E4 |

A malha 4 × 8 do comprido e o canto do fundo escolhido pelo solver se confirmam na repetição do S1 e do S2 (tarefa 0 do plano da E1). O plano diz o que muda se não se confirmarem: o comprido passa a 6 × 6; se o canto escolhido pelo solver não se confirmar, a execução para antes das famílias e pergunta ao responsável, porque o canto fixo com o espelho perde a melhor planta no lote assimétrico (S2) e a 6.3 proíbe o espelho com contexto.

- **Lotes estreitos.** Nos pedidos de até 12 m de frente, a casa só caberia larga com menos área do que hoje (a largura máxima nos eixos é de 8,8 m nos 3 quartos e 6,8 m no básico). Ali as famílias se reduzem, na prática, a comprido e L. É limite do lote, não defeito.
- **Quase quadrada.** Uma planta com proporção abaixo de 1,15 não é de nenhuma família; só aparece como reserva (7.2).
- **Malha.** Uma casa comprida tende a pedir mais faixas na profundidade. O esquema comprido do mockup não prova isso: três pares de linhas dele distam 0,40 m (menos que os 0,90 m da malha) e, juntando-os, ele fica em 4 × 6 e cabe na malha de hoje. **[v1.2: no S1, o 4 × 8 foi mais rápido na média, sem perda de nota que conte; no S3, o U coube em 8 × 8 nos dois pedidos (DEC-0182).]**
- **Casa + bloco** é a última da fila e só concorre se o pedido tiver um destacável (4.1) que não esteja num bloco pedido. Sem o escritório, o ganho costuma ser pequeno.

**Recorte útil ou inútil [A].** No lote pequeno, o responsável chamou o recorte de "área perdida"; na casa grande, pediu recortes. A regra que concilia as duas observações:
- **útil:** dá janela a um cômodo que a pede e não a tem por outro lado, ou contém uma área pedida (piscina, jardim, horta) ou parte do quintal pedido. Para dar janela, cada lado precisa de pelo menos 1,50 m: mais estreito é poço, que não aceita janela no modelo (DEC-0166) e que o MCMV veda para sala e quarto. O recorte estreito não é inútil por definição: pode conter área pedida [R: D4];
- **inútil:** qualquer outro. Continua possível, mas custa nota.

A varanda e a garagem são cômodos e ocupam células da malha; não são recorte. Um recorte entre três paredes mais fundo que largo leva o aviso `deep_recess` (seção 10).

### 7.2 Como saem as K alternativas

A ordem proposta na calibração 2 é mantida: **encosto por fora, janela no meio, forma por dentro** (não se encosta na divisa para ganhar janela). As famílias entram no nível de dentro:

```
para cada encosto (solta; esquerda; as duas; e o fundo)
  para cada nível de janela (todas; só as obrigatórias)
    para cada família (E1: comprido, L, largo; E4: U, casa + bloco): teto 1,5 ×; se nenhuma der planta, 2,0 ×
    se alguma família deu planta: para aqui
    senão, a reserva: a sequência de formas de hoje, com até 2 recortes livres
```

1. As contas rápidas descartam famílias.
2. **Janela antes de variedade [R: A1].** Se alguma família dá janela a todos os cômodos que a pedem, só entram as que também dão. O nível seguinte só é tentado se **nenhuma** conseguir, nem a reserva, e aí vale para todas. Com `window_rule = "relaxed"`, há só o nível relaxado.
3. Cada família mantida gera **uma** planta. Família que esgota o orçamento é pulada com o motivo, sem contar como prova; ela sai do nível de janela atual e só volta se o nível acabar sem nenhuma planta [A: plano E1]. As famílias rodam em ordem, cada uma com os padrões proibidos das plantas já achadas na rodada, e a planta rejeitada pela validação também tira a família, com o motivo [A: plano E1].
4. Sai a família com nota mais de 0,10 [X, calibrar] abaixo da melhor. Uma família que sai não volta para completar vaga.
5. Vagas sobrando são completadas com outros arranjos internos das famílias mantidas, **em rodízio**, começando pela de maior nota [A: plano E1]. O rodízio serve ao anti-objetivo "quatro vezes a mesma forma".
6. Com mais famílias mantidas do que K, ficam as de maior nota. No empate, vale a ordem do laço: comprido e L são as preferidas do responsável.
7. As plantas aparecem pela nota, com o nome da família.

**Diversidade.** A regra atual vale entre **todas** as alternativas, inclusive de famílias diferentes: 15 % dos pares, espelho proibido, cômodos iguais intercambiáveis (DEC-0147). Assim, uma mesma topologia esticada não conta duas vezes. A distância usa só os cômodos da casa. Mudar só a posição da casa ou de um anexo no lote **não** é outra alternativa.

**Perdas são medidas, não prometidas.** A reserva mantém as formas de hoje, mas a janela em todas as alternativas e a diversidade entre famílias podem dar menos de K plantas num lote apertado. A E1 compara com a linha de base e explica cada perda. Os motivos de "menos de K" (DEC-0138) passam a valer também por família.

**Reserva [A: plano E1].** É o gerador de hoje. Sem nenhuma família, o comportamento é o de hoje, salvo o teto de resoluções, que substitui as 20 tentativas. A reserva não roda num nível de janela em que alguma família esgotou o orçamento: o orçamento esgotado não prova que a família não cabe, como hoje uma forma só passa à seguinte depois de provada inviável.

### 7.3 Nota

**O defeito de hoje.** Compacidade = área dos cômodos ÷ caixa envolvente, calculada sobre os esquemas:

| | Compacidade | Efeito com os pesos de hoje (soma 14,5) | Com os pesos propostos na calibração 2 (soma 21,5; 22,5 depois da DEC-0172) |
|---|---|---|---|
| L | 0,75 | −0,052 | −0,035 |
| U | 0,58 | −0,09 | −0,06 |
| 2 de 9 cômodos que pedem janela sem fachada | 1,00 | −0,015 | −0,031 |

Nos dois casos, o L que dá janela a todos perde mais que a casa com dois banheiros no escuro.

**Mudanças:**

| Critério | Mudança |
|---|---|
| `compactness` → `form` | 1 − (área de recortes inúteis ÷ caixa envolvente), por bloco, ponderado pela área do bloco. Recorte útil e retângulo valem 1. Peso a recalibrar, porque o critério fica mais neutro |
| `outdoor` (novo) | área externa aproveitável ÷ **área do lote dentro do muro**. Aproveitável é o que pertence a um quadrado livre de pelo menos 2,0 m de lado [X]; áreas com medida contam. Assim uma casa mais compacta, ou sem tiras perdidas, vale mais. Peso por `space_priority` (4.6) |
| `relations` | "perto" entre cômodos do mesmo bloco continua sendo parede em comum; entre elementos de blocos diferentes ou áreas, 1 − distância ÷ 10 m [X], cortado em 0, com a distância entre os retângulos; "longe" como hoje |
| `relations` com cômodo destacado pelo gerador | "perto" vale **0**, como qualquer par não vizinho. Senão, separar a lavanderia daria nota de graça |
| `area_fit`, `ventilation` | sobre todos os blocos |
| circulação, zoneamento, alinhamento, molhadas, sol, e os critérios da calibração 2 (entrada, banheiro social) | só na casa |
| `cross_ventilation` (novo, E1) [R] | fração de sala e quartos (os tipos com janela obrigatória) com parede onde a lei permite janela em **duas fachadas**; fachadas opostas valem mais que adjacentes [X, quanto a mais: calibrar], porque costumam ventilar melhor (nota da D1, `implantacao_conforto.md`, seção 2). Só na casa. É critério de nota, não restrição. Num futuro perfil MCMV, a exigência ("escoamento de ar entre pelo menos duas fachadas diferentes") seria uma checagem da **casa inteira**, não esta fração por cômodo; o potencial para ela existe em todas as plantas da calibração 2, e a conferência real, com janelas e portas, é do M4. Peso a calibrar na E1 |

O peso de `ventilation` é assunto da calibração 2; o M1.3 não mexe.

**`cross_ventilation` na E1 [A: plano E1].**
- Fachadas opostas valem 1,0 e adjacentes 0,5 [X]; uma fachada só vale 0.
- O peso provisório é 0,4. Conta feita sobre as plantas congeladas da S08, sem solver: no lote pequeno, a alt-1 fica 0,004 abaixo da alt-2 e tem mais cômodos com duas fachadas. Com adjacentes em 0,5 e peso acima de ≈ 0,48, ela passa à frente e quebra o gabarito (`test_small_lot_best_two`); com adjacentes em 0,25, a virada vem em ≈ 0,97. O peso final é pergunta ao responsável (Q1 do plano).
- A informação no cartão entra no começo da E1 [R: DEC-0187]; o critério, depois das formas, pelo motivo do parágrafo seguinte.

**Por que `cross_ventilation` só na E1 [R].** Um bloco retangular tem 4 cantos, e só os cantos têm duas fachadas adjacentes; os outros cômodos só as têm atravessando a casa de lado a lado, o que pede casa estreita. Na calibração 2, o potencial caiu de 61 % para 52 % (13.1); a hipótese, ainda não testada, é que, com a janela antes de tudo, banheiros e lavabos passaram a ocupar cantos que antes eram de quartos e sala. Antes das formas L e comprida, o critério só redistribuiria os 4 cantos, contra a regra da janela. O quintal mínimo pedido é restrição da implantação (6.2) e não entra na nota.

**Parede externa** aparece como informação ("45 m, +7 % sobre a mais compacta da rodada"), com peso zero por padrão. O usuário pode dar peso a ela, quando o pedido tiver pesos (M2) [A: plano E1]. Na E1, é o contorno dos cômodos fechados, medido nos eixos [A: plano E1].

**Comparabilidade [R].** A nota só ordena plantas com o **mesmo programa** (os mesmos cômodos e áreas, sem contar em que bloco ficaram). Formam grupos à parte, sem ordem contra as demais: plantas com acréscimos do modo surpresa e plantas sem um elemento pedido que não coube.

**Gabarito.** Os rankings da S08 (DEC-0148) continuam. Entra um teste de coerência a partir da preferência do responsável pelos esquemas 3 (L) e 2 (comprido): com tudo o mais igual, L e comprido não podem ter nota menor que o largo **só por causa da forma**. Os esquemas do mockup servem de plantas de teste do `form`; não precisam caber na malha.

### 7.4 Objetivo do solver

O solver segue aproximando a nota (mvp.md 5.6). Na fase 1, o custo do recorte (`VOID_FIXED`, `VOID_CELL`) some se ele tocar um cômodo que pede janela e não está em nenhum lado externo com janela possível (a mesma regra da nota), ou se contiver uma área reservada. Na fase 2, a "área vazia" descontada é a inútil.

**Formulação [A: plano E1]:**
- **Fase 1:** o recorte é útil quando tem os dois lados ≥ 1,50 m e encosta num cômodo que pede janela e não tem outro lado com janela possível. O custo de hoje só vale para o recorte presente e inútil.
- **Fase 2:** desconta-se a caixa menos os cômodos menos a área dos recortes úteis (largura × fundo do recorte).

**Janela pela face do recorte [R: DEC-0185].** O solver aceita como janela a face voltada a um recorte presente com os dois lados ≥ 1,50 m, inclusive os da reserva [A: plano E1]. O que o solver aceita é subconjunto do que a nota aceita (`walls.window_sides`): nada que ele dê como janela é negado depois.

## 8. Modelo de dados

### 8.1 Pedido

Campos novos, todos opcionais. Um pedido atual continua válido, com o mesmo significado. **[v1.2] A E1 não acrescenta campo ao pedido nem à planta** [A: plano E1]: `forms` vem com a escolha de família no M2, e `site_rules`, com a E2 e a E3. A família fica na `Alternative` (8.2).

```json
{
  "rooms":  [ {"id": "cozinha", "type": "cozinha"},
              {"id": "sala_ed", "type": "sala", "block": "edicula"},
              {"id": "q_ed", "type": "quarto", "block": "edicula"},
              {"id": "ofic", "type": "oficina", "block": "oficina", "target_area_m2": 14} ],
  "blocks": [ {"id": "edicula", "link": "covered", "attach": ["back"]},
              {"id": "oficina"} ],
  "areas":  [ {"id": "piscina", "type": "piscina", "w_mm": 3000, "d_mm": 6000},
              {"id": "quintal", "type": "quintal", "min_area_m2": 40} ],
  "relations": [ {"a": "oficina", "b": "piscina", "kind": "near", "intensity": 4} ],
  "forms": "auto",
  "space_priority": 1,
  "surprise": false
}
```

| Campo | Significado | Padrão |
|---|---|---|
| `rooms[].block` | bloco do cômodo | `"casa"` |
| `rooms[].detachable` | pode sair sozinho da casa | por tipo (4.1) |
| `blocks[].link` | `covered`, `open` ou `auto` | `auto` (4.4) |
| `blocks[].attach` | divisas onde encostar; lista vazia = solto, com os recuos da casa | ausente: o gerador escolhe fundo, lateral ou canto (4.3) |
| `areas[]` | com medida (`w_mm`, `d_mm`) ou com mínimo (`min_area_m2`), conforme o tipo | nenhuma |
| `forms` | `"auto"` ou lista de famílias aceitas | `"auto"` |
| `space_priority` | −2 a +2 | +1 |
| `surprise` | autoriza cômodos não pedidos | `false` |
| `site_rules` | passagem entre blocos (restrição e preferência), largura de caminho, respiro de janela, profundidade de varanda e abrigo (aviso leve e forte), acesso de carro, largura máxima da passagem coberta, limiar do aviso de permeabilidade, pátio fechado com janela (e os mínimos dele), limite de ocupação | 900 e 1500 mm, 900 mm, 1500 mm, 2500 e 3000 mm, 2750 mm, 3000 mm, 0,25, desligado (2000 mm e 6 m²), sem limite. Todos [X] com fonte `agente`, menos o respiro (`codigo-civil`) e o limiar do aviso de permeabilidade, rotulado como referência municipal (`curitiba-1733-2020`), que o usuário troca pelo da cidade dele [R: p8] |

**Regras:**
- um bloco usado por um cômodo e ausente em `blocks` existe com os padrões;
- ids de cômodos, blocos e áreas são únicos no pedido inteiro, e `relations` aceita qualquer um deles; `"casa"` é reservado;
- um cômodo de anexo sem área-alvo, sem faixa de conforto e sem mínimo de área recebe o valor sugerido e rotulado, se houver (oficina, área gourmet, academia, 4.5), e o relatório o mostra como sugestão. Sem valor sugerido (depósito), ou numa área com medida sem `w_mm`, `d_mm` nem preset, dá erro que pede a medida. Nada é inventado;
- `blocks` sem cômodos dá erro.

### 8.2 Planta

```
Plan
├── site    Site + rules (os `site_rules` do pedido)
├── rooms   Room + block: str = "casa", origin: "requested" | "suggested"
├── blocks  Block: id, kind ("main" | "annex"), attached_sides
├── areas   SiteArea: id, type, rect
└── paths   Path: id, kind ("foot" | "car"), covered, rects, connects (bloco ou frente, bloco)
```

- `Block.attached_sides` e `Site.rules` ficam na planta porque os validadores e o `export-dxf` só veem o `Plan`. O `Site.attached_sides` atual continua valendo para a casa; o bloco principal não o repete.
- A checagem do quintal mínimo recebe o pedido, como `score_plan` já faz.
- As coordenadas continuam no lote. Paredes continuam derivadas dos cômodos, sem código por bloco.
- O acesso de carro é um `Path` com `kind: "car"`: reto, com a largura livre de `site_rules`, impermeável (seção 9).
- Quintal e jardim (sobra) **não** são guardados: derivam do que sobra. Só a área com medida tem retângulo.
- A família, o esquema de implantação e a parede externa são da `Alternative`, não da planta.
- Planta antiga sem os campos novos = um bloco `"casa"`. O `save_plan` grava os campos novos só quando existirem [construtor].

### 8.3 Catálogo (`data/`)

- Tipos de cômodo novos: `oficina`, `academia`. Sem mínimo enquanto não houver fonte; `window_need: preferred` nos dois [X, R: D4] (BH trata trabalho e exercício como permanência prolongada).
- Valores sugeridos de oficina, área gourmet e academia (4.5) e presets de piscina, horta e quadras (4.2): em `data/`, com fonte [P] por valor, promovidos da D4 quando a etapa que os lê começar (processo da DEC-0074).
- Campo novo `detachable` por tipo (4.1), com fonte `agente`. O `RoomType` recusa campos desconhecidos, então o modelo do catálogo muda junto.
- **Garagem em dois tipos [R: p5, opção B].** `garagem` é a fechada: interna, tapa a fachada de quem está atrás e segue o recuo frontal (o mvp.md 20.1 foi corrigido na S12). O **abrigo de carro aberto** (pelo menos 50 % do perímetro sem parede, como em SP) é um tipo novo, com `exterior: true`, vaga de 2,50 × 5,00 m e o aviso de profundidade da varanda, permitido no recuo frontal por padrão (4.3). É um cômodo do bloco da casa que pode passar do recuo frontal até o muro da frente (6.2) [construtor: formulação na malha]. Entra na **E3** [proposta do agente, DEC-0177]: no gerador de hoje ele seria uma varanda, dentro dos recuos e tapando a fachada, o contrário do decidido. A vaga descoberta é área com medida (4.2), impermeável.
- Arquivo novo de **tipos de área** (piscina, quadra, horta, deck, vaga descoberta, quintal, jardim): categoria de cor, se é permeável (seção 9) e se exige medida ou tem preset (4.2).
- Modelos prontos de bloco (4.5), só com tipos de cômodo.

### 8.4 3D futuro

O bloco é a unidade de telhado, de altura e de extrusão. O `floor` do cômodo já existe, e cada bloco poderá ter os seus pavimentos. O caminho coberto é um telhado sem paredes; piscina e quadra são faces no terreno. Nada no modelo supõe uma casa só.

## 9. Validação

| Checagem | Hoje | Com blocos |
|---|---|---|
| Sobreposição | entre cômodos | também entre blocos, áreas e caminhos; o caminho pode encostar num bloco e cruzar a borda do quintal |
| Vazio fechado | caixa da planta | por bloco |
| Acesso | da frente da planta inteira | casa: pela regra de entrada vigente; uma varanda herda, para a entrada, o maior `access_hub` entre os cômodos atravessáveis, fora da zona íntima, com que ela divide parede onde cabe uma porta de 0,90 m (E1) [R; a formulação, sem portas até o M4, é do agente, X]; outros: do caminho, que chega à casa ou à frente. Bloco sem atravessável entra por um privativo. Lote encostado dos dois lados chega ao fundo **por dentro** da casa, por um cômodo atravessável: é válido |
| Recuo | todos os cômodos | casa; anexos, só o frontal (4.3); o abrigo de carro aberto pode ficar no recuo frontal [R: p5] |
| Janela e divisa | aviso | por bloco; o lado encostado avisa uma vez por bloco, não por cômodo |
| Fachada | trecho sem vizinho | um cômodo **externo** (varanda, gourmet, abrigo aberto) não tapa a fachada do vizinho, se ele próprio tiver um lado para fora; a profundidade dá aviso, não tira a fachada. A garagem fechada tapa. **Defeito de hoje:** a varanda conta como vizinho e tira a janela de quem está atrás. O pátio fechado dos quatro lados **pedido** não dá janela a sala nem a quarto por padrão; com a opção do usuário (`site_rules`), dá, se tiver pelo menos 2,00 m de lado e 6 m² [X; números de códigos municipais lidos em textos de vigência não conferida]. Opção desligada por padrão; o futuro perfil MCMV a proíbe [R: p4] |
| Permeabilidade | lote − muro − cômodos | desconta também áreas não permeáveis e caminhos: piscina, quadra, caminho e acesso de carro não são permeáveis (Curitiba, Decreto 2.397/2023, art. 35), salvo canteiro entre rodas; deck também não [X], com a opção "deck sobre base permeável"; quintal e horta são. O aviso usa 25 %, rotulado como referência de Curitiba (Decreto 1733/2020), ou o valor que o usuário informar [R: p8] |

**Cômodo externo na E1 [A: plano E1].**
- **Lado para fora** é um lado onde a lei permite janela, pela regra do próprio `window_sides`. O cômodo externo aberto é ignorado como vizinho e como parede em frente.
- No solver, ele só dá janela ao vizinho quando está aberto no mesmo sentido da face; assim, o solver nunca dá janela que a nota negaria.
- O cômodo externo cercado (varanda ou pátio sem lado para fora) não dá janela a ninguém na E1. A opção do usuário para o pátio fechado, acima, fica para quando `site_rules` existir.
- A herança da entrada vale para todo cômodo externo atravessável (varanda, pátio, área gourmet), com a mesma formulação (Q3 do plano).
- Até `site_rules` existir, os limites do `porch_depth` (2,50 e 3,00 m) ficam em `data/site_defaults.yaml`, com fonte `agente` (Q5 do plano).

Regras novas de aviso: `annex_setback` (encosto do anexo), `independent_dwelling` (edícula completa), `missing_requested` (elemento pedido que não coube, com o motivo), `deep_recess` (recorte entre três paredes mais fundo que largo), `occupancy` (só com limite informado; mostra o total coberto e as parcelas de varanda, garagem e passagem, porque cada cidade conta diferente [R: D4]), `porch_depth` (varanda, área gourmet ou abrigo aberto na frente de uma janela obrigatória ou preferida: aviso leve acima de 2,50 m e forte acima de 3,00 m ou quando mais funda que larga [X], R: p6), aviso do abrigo no recuo frontal (4.3) [X] e aviso de churrasqueira ou forno na parede divisória (4.3). Nomes dos dois últimos [construtor].

## 10. Regras do lote e trilha D4

Vale a DEC-0108. Só são duras a geometria, a lei federal e o que o usuário informou. A coluna "Fonte" resume a D4 (S10); o relatório tem os artigos e os links. Os números [X] ficam em `site_rules` (8.1), com fonte `agente`; lei municipal ou estadual aparece no aviso, nunca como padrão nacional (regra 4 do `data/README.md`).

| Assunto | Fonte (D4) | Comportamento no M1.3 |
|---|---|---|
| Janela a menos de 1,50 m da divisa | Código Civil, art. 1.301 [L-fed]: 1,50 m; 0,75 m se a visão não incide na divisa | regra da calibração 2, **mais estrita que a lei** [X]: lado a menos de 1,50 m não conta como fachada; a rua conta. O M1.3 a estende aos anexos. `relaxed` relaxa a exigência da janela, **nunca** o que é fachada. Os 0,75 m ficam para o M4 |
| Recuos da casa | nenhum nacional; frontal de 3,00 a 5,00 m nas cidades lidas | informados pelo usuário; rígidos até o M6 |
| Encosto de edícula, oficina e rancho | SJC e SSP citam fundo, lateral e canto; Código Civil, arts. 1.301 e 1.308 | 4.3: 0 m ou pelo menos 1,50 m, o meio com aviso [R: p2]; lado encostado sem janela; aviso de forno ou churrasqueira na parede divisória |
| Distância entre blocos | nenhuma lei federal; casa–edícula 1,50 m em SJC e SSP; Rio, LC 198/2019, art. 31, parágrafo único, 1,50 m "quando exigidos" | 0,90 m como restrição [X], com preferência e aviso em 1,50 m [R: p1]; vão menor que 1,50 m não conta como fachada no térreo (2,00 m num futuro sobrado [X, R: D4]) |
| Caminho e passagem | nenhuma medida direta vigente; 0,90 m é analogia com corredor | 0,90 m como piso [X]; 1,20 m como opção [R: p3]; passagem coberta definida em 4.4 |
| Recorte e pátio aberto | 1,50 m de largura para iluminar sala ou quarto (Rio, casa; Resende); profundidade até a largura em Vitória, Indaiatuba, Limeira e Canoas | menos de 1,50 m de largura não dá janela (é poço, DEC-0166), mas não é "inútil" por definição (pode conter área pedida, 7.1) [R: D4]; três paredes e mais fundo que largo = `deep_recess`; com janela na lateral do recorte, largura menor que 2 × o fundo = aviso [X, R: D4] |
| Pátio fechado pedido | MCMV veda poço (a redação sugere edifício [X]); SP, Rio, Vitória, Teresina, Indaiatuba e Manaus aceitam com dimensão mínima | seção 9: não dá janela a sala e quarto por padrão; opção do usuário com 2,00 m e 6 m² [R: p4] |
| Varanda e abrigo na frente da janela | 3,0 m não é limite vigente para casa; 2,00 m (Nova Iguaçu), 2,50 m (Irecê) e até o pé-direito (Indaiatuba, Limeira) | não tapam; `porch_depth` leve acima de 2,50 m e forte acima de 3,00 m ou quando mais funda que larga, igual para os dois e para a área gourmet [R: p6] |
| Garagem | a lei separa fechada, aberta (abrigo) e descoberta; nenhum texto lido a chama de área externa | dois tipos [R: p5, opção B]: `garagem` fechada (interna) e abrigo aberto (`exterior`, no recuo frontal por padrão); vaga descoberta como área com medida (8.3) |
| Acesso de carro | 2,50 m é a única medida de casa lida (Curitiba); 2,75 m (Cariacica) e 3,00 m (Goiânia) são regras gerais | 2,75 m livres [X], só reto, entre a face da casa e a do muro [R: p7]; libera a garagem destacável (4.1) |
| Taxa de ocupação | todas as cidades medem projeção coberta e divergem em varanda, garagem, passagem e piscina | informação: total coberto e as parcelas; aviso só com limite do usuário |
| Permeabilidade | 25 % em Curitiba (Decreto 1733/2020, art. 5º, II, `curitiba-1733-2020`) e em parte de Goiânia; 10 a 30 % nas zonas urbanas comuns lidas | aviso com 25 % rotulado como Curitiba, ou com o valor do usuário [R: p8]; conta da seção 9 |
| Edícula completa | Curitiba proíbe a edícula como moradia independente e admite até 3 habitações no lote; SJC e Londrina admitem | aviso "unidade habitacional: confira a lei"; caminho próprio até a rua (4.5) |
| Medidas de piscina, quadra, horta, oficina, área gourmet, academia | piscina e horta com boa base [P], quadras pelas federações; oficina, gourmet e academia só mercado | presets [P] editáveis de piscina e horta, depois quadras, na E2; oficina, gourmet e academia como valor sugerido e rotulado [R: p9]; deck e depósito, o usuário informa |
| Passagem coberta | o "3,00 m" das leis lidas é largura máxima; sem vedação lateral | 4.4 [X]; comprimento automático até 3,0 m, sem fonte |
| Rancho | DF antigo lista churrasqueira, depósito e banheiro | modelo com lavabo opcional, ligado [R: p10] |
| Janela obrigatória de sala e quarto | MCMV, só no programa; redação que sugere edifício [X] | mantém a fonte `mcmv-725-2023` com nota de escopo; o nível não muda [R: p11] |

**Trilha D4 [R: aprovada; pesquisa na S10; respostas na S12]:** as perguntas 1 a 11 foram respondidas com as recomendações do agente, menos a 5 (garagem), que não tinha recomendação. As lacunas da D4 (vigência de textos de SP, Fortaleza e Rio; anexos do DF) não bloqueiam o algoritmo.

## 11. Relatório, DXF e interface

- **Relatório:** nome da família, parede externa, ocupação e área externa aproveitável em cada cartão; áreas e caminhos no SVG; grupo separado para plantas com acréscimos, com os cômodos "sugeridos" marcados; texto da sugestão de bloco. **Ventilação cruzada [R]:** em cada cartão, como informação, quantos de sala e quartos têm janela possível em duas fachadas (opostas ou adjacentes). O responsável decidiu "informação no relatório e medição na E0", mas a E0 só tem código descartável e o relatório é código de produto. **Respondido [R: DEC-0187]:** a informação entra no começo da E1.
  - **Mínimo de ventilação [R: DEC-0185, DEC-0187]:** a sala e ao menos um quarto com duas fachadas. Nos lotes com casa encostada, é só informação no cartão. Nos lotes soltos, a proposta do plano é um aviso comum (Q2 do plano).
  - **Avisos da rodada** (`fewer_alternatives` e `family_out`): uma vez, num quadro no topo do relatório (Q6 do plano).
- **DXF:** layers novos para áreas e caminhos (nomes no padrão atual, `A-…`) [construtor]. As 4 cores continuam: piscina, quadra, deck, caminho, acesso de carro, vaga descoberta e abrigo aberto são externa construída; horta, quintal e jardim, externa verde.
- **M2:** a família como rótulo e filtro; "quero mais como esta"; `space_priority` e `surprise` como controles. Este documento só garante os dados.

## 12. Etapas

| Etapa | Entrega, útil sozinha | Pronta quando |
|---|---|---|
| **E0. Spikes** (concluída, DEC-0182) | as medições da seção 13, inclusive a de ventilação cruzada (S5); código descartável | números para malha, famílias, tempo e ventilação cruzada, com dados brutos em `docs/research/notes/` (DEC-0141), e as decisões que eles destravam registradas |
| **E1. Formas** | largo, comprido e L; seleção por família; `form`; varanda não tapa a fachada e herda o `access_hub` do cômodo vizinho na entrada (seção 9); parede externa informada; critério `cross_ventilation` (7.3). **[v1.2]** Também: informação de ventilação no cartão e aviso de mínimo (11); janela pela face do recorte no solver (7.4); contas rápidas 1 e 2 (6.1); `porch_depth` (9) | **[v1.2, DEC-0185 e DEC-0187]** meta de 3 famílias na casa grande e nos 3 quartos (com 2, só com o motivo medido e o ok do responsável); 4 de 4 com janela nos 5 pedidos de referência, como regressão (o teste lento que exige 4 plantas, todas com janela; o choque com o teto quando uma família é descartada é a Q9 do plano); toda perda de alternativa em relação à linha de base vem explicada; tempo de cada pedido ≤ o da linha de base |
| **E2. Terreno** | implantação, áreas com medida, quintal mínimo, `outdoor`, casa que olha para fora, permeabilidade | um pedido com piscina e quintal sai sem sobreposição, e "sala perto da piscina" muda a planta |
| **E3. Blocos pedidos** | edícula, oficina e rancho; validação e planta por bloco; caminhos e acesso de carro; garagem destacável; abrigo de carro aberto no recuo frontal (8.3); modelos; avisos | pedido de referência novo (casa + edícula + oficina + piscina) com acesso válido em todos os blocos |
| **E4. U e casa + bloco** | pátio aberto; destacáveis com passagem coberta | U na casa grande, ou a medição de que pede alas (abordagem 3) |
| **E5. Surpresas** | modo surpresa e sugestão escrita, depois de um brainstorming próprio | desligado: plantas idênticas às de antes; ligado: todo acréscimo marcado |

Cada etapa fecha com testes, `pyright`, revisão independente e conferência visual (CLAUDE.md). E1 a E3 cobrem o que o responsável pediu na conferência, menos o U, que é a E4. Em todas, um pedido sem campos novos continua válido.

### Ordem [R: aprovada]

```
calibração 2 ─► E0 ─► M1.2 ─► E1 ─► E2 ─► E3 ─► E4 ─► E5
                │                   └──► M2 (implementação), em paralelo com E3 em diante
                └─ em paralelo, só documentos: D4 e design do M2
```

- **M1.2 antes da E1:** os dois mexem no `cpsat.py`; a escada de medidas alimenta as contas rápidas; calibrar as formas antes obrigaria a recalibrar.
- **M2 depois da E2:** o modelo já tem famílias e áreas. E3 a E5 mexem no gerador; o M2, em servidor e tela. O design do M2 lê a seção 8 desde o começo.
- **Linha de base:** a bancada é medida logo antes da E1, já com o M1.2, e os spikes S1 e S2 se repetem ali, porque o M1.2 muda o modelo e os mínimos depois da E0.
- **Plano de implementação:** depois da calibração 2 e da E0, um plano por etapa (E1 primeiro). **[v1.2: a calibração 2, a E0 e o M1.2 estão concluídos; o plano da E1 é [m1-3-e1-forms.md](../plans/m1-3-e1-forms.md), que começa pela linha de base e pela repetição do S1 e do S2.]**

### Testes

| O quê | Etapa |
|---|---|
| Famílias: silhueta, proporção e vazio de cada uma, conferidos na planta | E1 |
| `form`: recorte útil e inútil; L = retângulo na nota; esquemas do mockup como gabarito | E1 |
| Fachada: varanda não tapa; varanda cercada e pátio fechado não dão janela a sala e quarto | E1 |
| Entrada pela varanda: com a casa encostada dos dois lados, a varanda na frente da sala vale como a sala em `entry`, sem `no_main_entrance` | E1 |
| `cross_ventilation`: cômodo com fachadas opostas vale mais que com adjacentes, e este mais que com uma só; banheiro, cozinha e serviço não contam | E1 |
| Janela antes de variedade: família com cômodo no escuro sai quando outra consegue; relaxa só se nenhuma consegue | E1 |
| Seleção: limiar de 0,10, desempate, vaga completada, reserva, teto de resoluções, mesma topologia esticada não repete | E1 |
| Reprodutibilidade nas duas execuções simultâneas, com famílias | E1, E2, E3 |
| Pedidos e plantas antigos lidos sem mudança | todas |
| Implantação: áreas e caminhos sem sobreposição, encosto, giro de 90°, quintal mínimo, motivo de "não coube" | E2, E3 |
| Contas rápidas 1 e 2: nunca reprovam um pedido que o solver resolve | E1, E2 |
| Elemento pedido que não cabe: formas saem; se nenhuma serve, plantas sem ele com `missing_requested` | E2, E3 |
| Corte da volta com motivo: nunca elimina um esquema de contexto diferente | E3 |
| Validação por bloco: acesso, vazio fechado, recuo de anexo, avisos novos | E3 |
| Abrigo de carro aberto: pode ocupar o recuo frontal, não tapa a fachada, avisa pela profundidade; a garagem fechada segue o recuo e tapa | E3 |
| Modo surpresa desligado não muda nada | E5 |

## 13. Spikes da E0

Só depois do merge da calibração 2 e com a máquina livre (método de medição da DEC-0149). Pedidos: casa grande e 3 quartos; nota medida pelos critérios de então. **[v1.2: feitos na S12; resultados na DEC-0182 e em [Spikes do M1.3](../research/notes/Spikes%20do%20M1.3/README.md); recomendações aprovadas na DEC-0187.]**

| Spike | Pergunta | Decide |
|---|---|---|
| S1 | comprido com malha 4 × 8 contra 6 × 6: tempo, nota, cômodos sem fachada | formato da malha por família |
| S2 | L com o canto vazio fixo contra 2 recortes livres: tempo e nota | se a silhueta reduz a busca |
| S3 | U em malha de até 8 × 8: viável em quanto tempo? | plano B (alas) na E4 |
| S4 | implantação com casa, 2 blocos e 2 áreas: tempo até o ótimo | se cabe em ~1 s por esquema |
| S5 | plantas da calibração 2: quantos cômodos ainda ficam sem fachada, quantas formas diferentes aparecem, e quantos de sala e quartos têm janela possível em duas fachadas (opostas ou adjacentes)? Quem ocupa os cantos, na S08 e na calibração 2? | o ganho real do M1.3, a meta de famílias da E1 e a linha de base de `cross_ventilation` |
| S6 | sonda curta (2 lotes) prevê a nota final da alternativa? | seção 6.7 |

### 13.1 Medição preliminar da ventilação cruzada (S12)

Feita antes da E0, sobre as plantas de saída, com o script e os dados de [notes/Ventilação cruzada/](../research/notes/Ventila%C3%A7%C3%A3o%20cruzada/medicao-do-potencial.md). Conta o **potencial** (parede onde a lei permite janela), não janelas: portas e janelas são do M4, e o pedido ainda não tem cidade nem vento.

- Nos 4 pedidos que existem nos dois conjuntos, sala e quartos com janela possível em duas fachadas: **34 de 56 (61 %) nas plantas da S08 e 29 de 56 (52 %) na calibração 2**. As plantas não são as mesmas: é o efeito do conjunto de mudanças, não de uma regra.
- Fachadas opostas são raras: 1 caso nesses 4 pedidos na calibração 2 (2 na S08); no pedido de 1 quarto, 5.
- **Limite dos 4 cantos** (geometria): um bloco retangular tem 4 cantos, então no máximo 4 cômodos têm duas fachadas adjacentes. Os outros só ventilam direto atravessando a casa, o que pede casa estreita. O L acrescenta cantos; a forma comprida, com cômodos de lado a lado, permite fachadas opostas.
- A casa inteira tem parede onde a lei permite janela em 3 ou 4 fachadas em todas as plantas: o **potencial** para a exigência do MCMV para casa (escoamento entre duas fachadas, opostas ou adjacentes) existe; a conferência real, com janelas e portas, é do M4.

O S5 repete a conta na linha de base e testa a hipótese dos cantos.

A meta de famílias também depende da A1: se só uma forma der janela a todos na casa grande, as quatro alternativas serão dela.

Se o S1 mostrar que o comprido passa do tempo de hoje, reduzimos a malha ou o número de famílias. Se o S5 mostrar que a calibração 2 resolveu quase todas as janelas, a E1 continua pela variedade, e os objetivos dela são revistos com o responsável.

## 14. O que muda depois no mvp.md e nos outros documentos

Nada disto foi aplicado. Entra quando a etapa correspondente for implementada.

| Onde | Mudança | Etapa |
|---|---|---|
| mvp.md 5.1 | alcançabilidade por bloco, com caminho externo | E3 |
| mvp.md 5.4 e 5.6 | `compactness` → `form`; critérios `cross_ventilation` e `outdoor`; comparabilidade por programa | E1, E2 |
| mvp.md 6.1 | implantação como etapa própria entre 0 e 1 | E2 |
| mvp.md 6.2 | "o gerador do MVP produz bloco único" deixa de valer; encosto padrão dos anexos | E3 |
| mvp.md 8 | famílias, malha por família e fluxo da seção 6 daqui | E1, E2 |
| mvp.md 9 | uma planta por família; regra dos 15 % entre todas | E1 |
| mvp.md 10 | `Block`, `SiteArea`, `Path`, `Room.block`, `Room.origin` | E2, E3 |
| mvp.md 13 | layers de áreas e caminhos | E2 |
| mvp.md 16 | linha do M1.3 e a ordem M1.2 → M1.3 → M2 | com a aprovação deste documento, quando o mvp.md estiver livre |
| mvp.md 20.1 | itens 1 (bloco cheio), 2 (recortes), 4 (implantação), 7 e 8 (cores das áreas novas e permeabilidade com áreas e caminhos). A cor da garagem e a fonte dos 25 % já foram corrigidas na S12 | E1, E2 |
| mvp.md 21.1 | malha 6 × 6 e até 2 recortes | E1 |
| mvp.md 22.2 | varanda não tapa; janela antes de variedade (a fachada a 1,50 m é da calibração 2) | E1 |
| mvp.md 24.3 | a varanda herda o `access_hub` do cômodo vizinho na entrada | E1 |
| mvp.md 22.3 | retângulo antes de recorte (DEC-0099, já substituída pela DEC-0145) vira seleção por família | E1 |
| cpsat-generator.md | seções 1.2, 3.4, 4.1, 5 e 7 | E1 em diante |
| m1-2-furniture-sizing.md | 7.3: escada usada nas contas rápidas | E1 |
| data/README.md, README.md | arquivos e trilha novos | conforme nascem |

## 15. Arquivos afetados (mapa) [construtor: detalhe]

| Arquivo | Mudança |
|---|---|
| `model/request.py`, `model/plan.py` | campos da seção 8 |
| `model/walls.py` | fachada ignora cômodo externo |
| `generators/cpsat.py` | família, malha por família, contexto externo, custo do recorte |
| `generators/` (módulo novo) | implantação e ajuste |
| `scoring/score.py`, `diversity.py` | `form`, `outdoor`, relações entre blocos e áreas, distância só com a casa |
| `model/catalog.py`, `model/site_defaults.py`, `__main__.py` | `detachable`, tipos de área, números [X] com fonte `agente`, saída da CLI |
| `validation/*.py` | seção 9 |
| `export/*.py` | seção 11 |
| `data/` | seção 8.3 |

**Na E1 [v1.2]:** dois arquivos novos de pontuação, `scoring/ventilation.py` (ventilação cruzada) e `scoring/shape.py` (regiões vazias, `form` e parede externa). Mais um módulo novo, `generators/families.py`. O detalhe por tarefa está no plano da E1.

## 16. O que fica a cargo do construtor

- Formulação CP-SAT da implantação, dos caminhos e da família; número de esquemas e de voltas.
- Formulação do recorte útil na fase 1.
- Algoritmo da área aproveitável e das contas rápidas, mantidas as propriedades descritas.
- Calibração dos pesos (`form`, `outdoor`, preferências fracas de 6.3) na bancada, respeitado o gabarito.
- Nomes de módulos, funções, layers e mensagens, no padrão atual.

**[v1.2]** O plano da E1 fixa, para a E1: a formulação da família, a do recorte útil nas duas fases, o algoritmo das contas rápidas 1 e 2 e os nomes do que ela cria. O resto desta lista continua para as etapas seguintes.

## 17. Números e regras do agente a conferir

São [X], configuráveis ou calibráveis. Os da D4 foram respondidos na S12; os demais podem mudar com a E0 ou a conferência visual.

1. **Respondidos na S12 (D4):**
   - 0,90 m entre blocos como restrição, com preferência e aviso em 1,50 m [R: p1];
   - 0,90 m de caminho e de passagem, 1,20 m como opção [R: p3];
   - 1,50 m de respiro, mais estrito que a lei, e 1,50 m de largura mínima do recorte para dar janela [R: D4];
   - anexo solto à divisa: 0 m ou pelo menos 1,50 m, o meio com aviso; os 0,90 m saíram [R: p2];
   - varanda e abrigo: aviso em 2,50 e 3,00 m [R: p6];
   - acesso de carro de 2,75 m, só reto [R: p7];
   - passagem coberta automática até 3,0 m de comprimento (sem fonte) e até 3,00 m de largura [R: D4];
   - piscina, quadra, caminho e acesso de carro não permeáveis; deck não permeável, com opção [R: D4];
   - modelo do rancho com lavabo [R: p10];
   - recuo frontal para todos os blocos, menos o abrigo de carro aberto [R: p5].
2. Proporção de 1,15 para largo e comprido; vazio do L e do U com pelo menos 10 % da caixa.
3. Envelope da casa entre 1,0 e 1,3 × a soma dos alvos.
4. Quadrado de 2,0 m para área aproveitável (sem fonte brasileira; a referência estrangeira lida usa 4 m); 10 m de alcance para "perto" entre blocos.
5. Limiar de 0,10 para descartar uma família. **[v1.2]** O teto de resoluções foi respondido: 4 (= K), pela DEC-0187.
6. `space_priority` em +1 e os pesos da tabela 4.6.
7. Ordem de retirada quando vários elementos pedidos não cabem (4.1).
8. Preferências fracas sem relação pedida (6.3).
9. Peso de `cross_ventilation` e quanto as fachadas opostas valem a mais que as adjacentes (7.3), na E1. **[v1.2]** Proposta do plano: 1,0 e 0,5, com peso provisório de 0,4 e o conflito com o gabarito do lote pequeno (7.3).
10. Aviso do abrigo de carro no recuo frontal (4.3), proposta do agente.

## 18. Revisão independente

Feita sobre a versão 0.1, lendo o código e as 16 plantas congeladas, sem rodar o solver: 11 perguntas e 26 achados. Duas perguntas foram ao responsável (A1 e B1); as demais foram resolvidas aqui, com as principais decisões mostradas a ele antes. O que mudou de mais importante:

- a conta de fachada não era condição necessária e deixou de descartar famílias;
- o objetivo da implantação encolhia a casa;
- "perto" entre blocos premiava separar cômodos;
- o corte da volta com motivo eliminava esquemas viáveis;
- o esquema comprido não provava o limite da malha;
- havia escopo duplicado com a calibração 2;
- as fontes de BH e do Rio estavam mal aplicadas.

**Versão 1.1 (S12).** Uma revisão independente leu as mudanças da S12 contra o relatório da D4, as notas e as decisões, sem rodar o solver. Não achou nada crítico; achou 10 importantes e cerca de 20 menores. Os importantes de documento foram corrigidos aqui:
- a 7.1 contradizia a 10 sobre o recorte estreito;
- faltavam o lugar do abrigo de carro nas etapas e o acesso de carro no modelo;
- a entrada pela varanda não era calculável sem portas;
- o MCMV aparecia como atendido, quando só o potencial foi medido;
- a 8.1 contradizia os valores sugeridos da 4.5.

Uma pergunta foi ao responsável: onde entra a informação de ventilação no relatório (seção 11).

**Versão 1.2 (S14).** Aplica as aprovações da DEC-0187 (6.7, 6.8, 7.1, 11, 12, 13 e 17) e as definições do plano da E1, marcadas [A: plano E1], que seguem o status do plano. As definições cobrem:
- o que é uma resolução, o teto com K diferente de 4 e o teto que só para a rodada depois da 1.ª planta (6.8);
- a reserva, que não roda num nível de janela em que uma família esgotou o orçamento (7.2);
- a ordem e o rodízio das famílias;
- a formulação do recorte útil e da janela pela face do recorte (7.4);
- o lado aberto do cômodo externo (9).

Nenhuma decisão aprovada foi revogada, mas o plano reinterpreta quatro pontos, que vão ao responsável como perguntas:
- o "4 de 4 com janela" se choca com o teto quando uma família é descartada: a rodada entrega 3 de 4 (Q9 do plano);
- as vagas vão em rodízio entre as famílias mantidas, onde o texto aprovado só dizia "começando pela de maior nota" (Q9);
- o portão de tempo compara medianas de 3 rodadas, com até +10 % por pedido, porque o ruído chega a 10 % (Q7);
- a 7.1 deixa de ter o canto fixo com espelho como saída automática: se o canto escolhido pelo solver não se confirmar na tarefa 0, a execução para e pergunta.

A revisão independente do plano, contra este documento e as DEC, achou 2 pontos críticos e 10 importantes, todos corrigidos no plano e, onde cabia, aqui. Os críticos eram testes que tratavam "encostada" como lado fechado para janela e a rodada sem as regras do teto e do orçamento esgotado. O registro está no DECISOES.md.
