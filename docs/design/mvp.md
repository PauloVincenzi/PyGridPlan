# PyGridPlan — Documento de design do MVP

Versão: 1.10 · Criado em: 2026-11-11 · Atualizado em: 2026-12-06 · Status: **conteúdo aprovado até a seção 22 (DEC-0144, com a 22.2 revista pela DEC-0146); seção 24 (calibração 2) aprovada na conferência visual da S12, que fecha o M1.1; 20.1 e 22.2 com as correções da trilha D4 (S12); os designs do M1.2 (Proposta) e do M1.3 (aprovado) estão em documentos próprios**
Fonte: decisões DEC-0001 a DEC-0061 do [DECISOES.md](../../DECISOES.md). O histórico de versões deste arquivo está no git. Cada item abaixo cita a decisão de origem. O que não vem de decisão do responsável está marcado como **[decisão do Agente]** ou **[a cargo do construtor]**.

---

## 1. Intenção e o porquê

O PyGridPlan gera **plantas baixas residenciais 2D**, offline, a partir de um pedido que mistura campos fixos, campos opcionais e texto livre. A planta é construída **ao vivo, por etapas**, e em cada etapa o sistema oferece **algumas alternativas diferentes entre si** para o usuário escolher. O resultado sai em **DXF** (DEC-0006, DEC-0007, DEC-0008, DEC-0023).

É um projeto de **portfólio e estudo** (arquitetura de software, geometria computacional, otimização, estatística e IA aplicada), feito para dar orgulho ao responsável, que também é o primeiro usuário (DEC-0001).

**Diferencial:** "planta boa" é o que **cada usuário** define pelas próprias preferências. O sistema só impõe um piso mínimo de validade e recomendações que o usuário pode furar de forma consciente (DEC-0029, DEC-0031).

**Critério de sucesso:** versatilidade. O app interpreta pedidos variados e gera plantas boas o bastante para um arquiteto ou engenheiro usar como ponto de partida (DEC-0001).

## 2. Objetivos, não-objetivos e anti-objetivos

### Objetivos do MVP
1. Entrar com terreno e cômodos (campos) e ver a planta nascer na tela, etapa por etapa.
2. Gerar várias alternativas de disposição de cômodos com um solver de restrições (CP-SAT) e deixar o usuário escolher, voltar e escolher outra.
3. Garantir sempre a **validade geométrica** (seção 5.1).
4. Exportar a planta escolhida em DXF com layers organizados.
5. Mostrar o raciocínio: console com cada comando, grafo de relações ao vivo e o "por quê" de cada decisão.

### Não-objetivos (ficam para depois do MVP)
- 3D, multipavimento, terreno irregular, cômodos não retangulares, formas curvas (DEC-0003, DEC-0046 a DEC-0049).
- Plantas elétrica e hidráulica, paisagismo, cores de parede (DEC-0003).
- Os geradores 3 e 4, crescimento em grade e recozimento simulado (DEC-0050).
- Conformidade com normas e legislação municipal. O app **não afirma** conformidade (DEC-0015).
- Instalador desktop (Tauri) e versão aprofundada do servidor MCP (DEC-0011, DEC-0012).

### Anti-objetivos (seria fracasso mesmo funcionando)
- **Interface com cara de dashboard**, lenta ou cheia de botões (DEC-0013).
- **LLM desenhando ou definindo coordenadas**. A geometria é sempre determinística (DEC-0005).
- **Violar uma recomendação em silêncio.** Toda violação aceita aparece na tela, no histórico e no DXF (DEC-0031).
- **Caixa-preta.** Uma decisão do motor que não pode ser explicada (DEC-0021).
- **Depender de internet ou de API paga** para funcionar (DEC-0004).
- **Alternativas quase iguais** apresentadas como escolhas diferentes (DEC-0023).
- **Código inchado**: abstrações e configurações que ninguém pediu (pedido do responsável na S03).

## 3. Restrições

- **Offline e gratuito** (DEC-0004). Nenhuma chamada de rede em tempo de execução.
- **Hardware de referência:** i5-1335U, 8 GB de RAM (DEC-0005). O LLM local e o solver precisam caber nisso.
- **Ambiente presente:** Python 3.13, Node.js 26.13 LTS, Git (DEC-0014, S01).
- **Stack:** motor em Python, interface em HTML/CSS/TypeScript rodando no navegador local (DEC-0011).
- **Dependências** só entram com justificativa e teste (DEC-0009, CLAUDE.md).
- **Repositório público:** normas pagas e livros protegidos não entram; só valores extraídos com a citação (DEC-0024, DEC-0038).

## 4. Arquitetura

### 4.1 Visão geral

```
 Navegador (TypeScript)                       Python (motor)
 ┌──────────────────────────┐   HTTP/WS   ┌──────────────────────────────────────┐
 │ planta · grafo · console │ ◄─────────► │ servidor local (comandos + eventos)  │
 │ premissas · faixa A/B    │             ├──────────────────────────────────────┤
 └──────────────────────────┘             │ interpretação: regras + LLM → JSON  │
                                          │ pipeline de etapas (árvore estados) │
                                          │ geradores (CP-SAT, subdivisão)      │
                                          │ validador · pontuação               │
                                          │ modelo central  →  exportador DXF   │
                                          └──────────────────────────────────────┘
```

Princípios (CLAUDE.md, DEC-0005, DEC-0012):
- O **modelo central** é a fonte da verdade. Tela, DXF e o futuro 3D são derivados dele.
- A **IA é separada** da geometria. Ela só preenche o JSON do pedido.
- O motor expõe **comandos**. Interface, LLM, testes e o futuro MCP usam os mesmos comandos, e o console os mostra.

### 4.2 Motor em 4 camadas (DEC-0009)

1. **Topologia:** grafo de cômodos e relações com pesos, zonas social, íntima e serviço. Candidata: NetworkX.
2. **Geometria:** otimização por restrições numa grade modular. Candidata: OR-Tools CP-SAT.
3. **Alternativas:** várias soluções por etapa, escolhidas para serem diversas.
4. **Estatística:** medida de diversidade agora; calibração e aprendizado de pesos depois.

### 4.3 Comandos e eventos (DEC-0012, DEC-0027)

Toda operação do motor é um comando com nome e argumentos validados, por exemplo:

| Comando | Efeito |
|---|---|
| `site.set` | define o terreno (largura, profundidade, recuos, lado da frente, norte) |
| `rooms.set` | define a lista de cômodos e itens pedidos |
| `relation.set` | define a relação entre dois cômodos (aproximar/afastar, intensidade 1–5) |
| `pref.set` | define o peso de uma preferência |
| `stage.generate` | gera K alternativas para a etapa atual a partir do nó escolhido |
| `stage.choose` | escolhe uma alternativa e avança |
| `tree.goto` | volta a um nó anterior da árvore |
| `warning.accept` | aceita uma violação de recomendação (fica registrada) |
| `export.dxf` | exporta o nó escolhido |

O motor emite **eventos** enquanto trabalha (comando recebido, etapa iniciada, solução parcial, solução encontrada, retrocesso, aviso, fim). O console exibe os eventos como linha do tempo de chat, com horário. Os nomes exatos dos comandos são **[a cargo do construtor]**; o requisito é que sejam os mesmos para a interface, os testes e o futuro MCP.

### 4.4 Árvore de estados (DEC-0023)

O projeto é uma **árvore de estados**, como os ramos do git:
- cada nó guarda a etapa, o estado completo da planta naquele ponto, as premissas em vigor e o nó pai;
- cada etapa gera **K alternativas** (de 3 a 5; **[decisão do Agente]**: padrão K = 4, configurável);
- só o ramo escolhido é expandido; as irmãs ficam "não expandidas" até o usuário voltar a elas (DEC-0028, resposta registrada);
- desfazer, refazer e comparar alternativas saem dessa estrutura.

## 5. Avaliação de uma planta

### 5.1 Validade geométrica — inegociável (DEC-0031, DEC-0035)
Uma solução que viola qualquer item abaixo **não é uma planta** e é descartada, nunca pontuada:
- sobreposição de cômodos, paredes, móveis ou quaisquer elementos;
- elementos fora do terreno;
- cômodo inalcançável: todo cômodo tem ao menos uma porta e um caminho até a entrada (verificável a partir da etapa 2);
- incoerência vertical (relevante só no multipavimento futuro).

O **validador** é um módulo independente dos geradores, e todo gerador passa por ele.

### 5.2 Recomendações — negociáveis com sinalização (DEC-0031)
Dimensões e áreas mínimas, folgas de circulação, garagem por veículo, recuos etc. Regras:
- o motor **nunca** viola uma recomendação por conta própria; ele só **propõe** a violação durante uma negociação (DEC-0020). Portanto, **até a negociação existir (M6), mínimos e recuos são restrições rígidas** no solver **[decisão do Agente]**;
- antes da biblioteca de medidas, os mínimos por tipo de cômodo usam **valores provisórios**, marcados como "provisório, sem fonte" nos dados e na tela, até serem substituídos por valores com citação **[decisão do Agente]**;
- uma violação aceita fica sinalizada na planta (⚠ com o valor recomendado vs. o adotado), registrada no histórico como "termo de ciência" e anotada no DXF.

### 5.3 Objetivos do usuário (DEC-0029, DEC-0032)
Cada preferência vira um critério com peso. No MVP, os pesos vêm de:
- campos e botões (sim/não);
- relações entre cômodos com intensidade 1–5 e direção (aproximar/afastar);
- escalas bipolares (−2 a +2) para "o que você valoriza" (DEC-0036);
- texto livre interpretado (seção 7).

**Critérios ativos antes do M5 [decisão do Agente]:** relações entre cômodos (adjacência ponderada), boas práticas padrão (5.4) e **orientação solar**. Como o uso é no Brasil (hemisfério sul), o sol "bom" vem do **norte**: por padrão, quartos e sala preferem fachadas norte/leste, e áreas de serviço aceitam sul/oeste. O hemisfério é um parâmetro do terreno (padrão: sul). Na faixa de baixo do M2, as perguntas são as **escalas bipolares** de uma lista inicial fixa de valores (iluminação, quintal, cozinha integrada, privacidade dos quartos, área de serviço separada), como manda a DEC-0036.

### 5.4 Boas práticas padrão (DEC-0033)
Valem quando o usuário não se manifestou, com peso baixo: minimizar sempre a área de corredor; área verde mínima quando o quintal não foi citado; agrupar áreas molhadas quando viável.

### 5.5 Passagem entre cômodos (DEC-0060)
Todo cômodo precisa ser alcançável a partir da entrada (5.1), mas **nem todo cômodo pode ser atravessado** no caminho até outro:
- **Privativos (não atravessáveis):** quarto, banheiro (incluindo lavabo) e closet. Exceção natural dentro de uma suíte: quarto → closet → banheiro. Isso é circulação interna da suíte, não travessia social.
- **Atravessáveis:** todos os demais cômodos (salas integradas ou separadas, cozinhas, áreas de lazer, varandas, lavanderia, garagem, home theater, academia, spa, quadras etc.).
- A classe de passagem é um **atributo do tipo de cômodo** no catálogo (seção 14). Um tipo novo ou personalizado entra como atravessável, e o usuário pode mudar.
- **[Decisão do Agente]:** atravessar um cômodo é permitido, mas tem um custo suave nas boas práticas (5.4), maior para cômodos de uso concentrado (home theater, escritório, spa). Assim o motor evita, por padrão, que a sala de cinema vire corredor.
- Programas atípicos e de alto padrão (várias cozinhas, cinema, spa, academia, quadras, excesso de cômodos convencionais) precisam ser representáveis: o catálogo é aberto, e nenhuma regra supõe uma lista fixa de cômodos.

A **entrada** fica na frente do terreno ou numa lateral com passagem (seção 24.3, DEC-0148); o motor escolhe a posição, e o usuário pode ajustar **[decisão do Agente]**.

Quando o programa tem um cômodo de **circulação**, ele precisa cumprir essa função: as regras estão na seção 21.2.

### 5.6 Agregação (DEC-0034)
**No MVP [revisto na S08, DEC-0138: descreve o código]:** soma ponderada **linear** de critérios normalizados em [0, 1], dividida pela soma dos pesos dos critérios que se aplicam ao pedido. A nota é sempre exibida **decomposta por critério**.

**Objetivo do solver × nota.** Os dois usam os mesmos pesos (`scoring.WEIGHTS`), mas o objetivo do CP-SAT só **aproxima** a nota. Por exemplo: usa a área conservadora (meia parede externa em todos os lados), mede a sobra do corredor em degraus na fase 1, mede a compacidade pelos recortes (fase 1) ou pela área vazia (fase 2) e o alinhamento só entre cômodos iguais. A nota é a palavra final; a melhor planta para o solver não é, garantidamente, a de maior nota. Detalhes em [docs/theory/cpsat-generator.md](../theory/cpsat-generator.md), seções 4.2 a 4.4.

**Nota (DEC-0138):** a versão 1.7 previa utilidade de **retornos decrescentes** por critério (ex.: raiz ou logaritmo da área de quintal), que o código não tem. O tema volta no **M3** (o A vs. B dá dados para escolher a curva) e no **M7** (comparação de geradores com a mesma nota), junto com a distância entre o objetivo e a nota.

**Depois do MVP:** integral de Choquet (interação entre critérios) e fronteira de Pareto. A interface de pontuação deve aceitar trocar o agregador sem mexer nos geradores.

## 6. Pipeline de etapas

### 6.1 Etapas (DEC-0007, DEC-0017)
0. **Premissas:** terreno, cômodos, relações, preferências e, quando aplicável, a implantação (6.2). O grafo de bolhas nasce aqui.
1. **Cômodos:** posição e dimensões dos retângulos, contidos no terreno com os recuos, sem sobreposição, respeitando mínimos, adjacências e orientação. Inclui a circulação como cômodo próprio, minimizado.
2. **Portas e janelas:** portas garantem a alcançabilidade (5.1); janelas ficam em paredes externas e entram nos critérios de iluminação e ventilação.
3. **Mobiliário simplificado** (retângulos e círculos), começando pela mobília fixa e pelos itens pedidos.

As paredes são **derivadas** da etapa 1: arestas compartilhadas entre cômodos viram paredes internas, e o contorno vira parede externa.

**Modelo de eixos [decisão do Agente]:** os retângulos dos cômodos são desenhados **nos eixos das paredes** e ficam na grade de 100 mm. Dois cômodos vizinhos compartilham a aresta (o eixo da parede entre eles). Consequências:
- "sobreposição" no validador significa interseção de **interiores** de retângulos; tocar pela aresta é permitido e é o que gera parede;
- a adjacência é o comprimento da aresta compartilhada;
- a **área útil** de um cômodo desconta meia espessura de cada parede que o cerca (externa 150 mm, interna 100 mm), e é ela que é comparada com os mínimos;
- o DXF desenha cada parede como faixa centrada no eixo; o contorno externo da casa fica a meia espessura externa para fora dos eixos, e isso entra na checagem de recuos.

### 6.2 Implantação no terreno (DEC-0059)
- **Padrão: bloco único.** A casa nem sempre precisa ser um bloco só; blocos separados (ex.: edícula, área de lazer isolada) são representáveis no modelo, mas **o gerador do MVP produz bloco único** **[decisão do Agente]**.
- **Área construída pretendida** é um campo opcional. Sem ele, o motor estima pela soma dos mínimos dos cômodos mais a circulação.
- **Pergunta de implantação** (faz parte da etapa 0): *"A casa pode encostar em alguma divisa?"*, com marcação múltipla de **esquerda**, **direita** e **fundo**. Nenhuma marcada significa casa solta, afastada de todos os lados. A frente nunca encosta (recuo frontal).
- **Quando perguntar:** só quando a ocupação torna a pergunta relevante. A pergunta aparece se **qualquer** das condições for verdadeira **[limiares: decisão do Agente, configuráveis]**:
  1. área pretendida ÷ área do terreno ≥ **0,30**;
  2. a casa, na forma mais compacta possível, não cabe com os afastamentos laterais e de fundo recomendados.
  Exemplo: terreno 10×25 m (250 m²) com 100 m² pretendidos → 0,40 → pergunta. Terreno 100×100 m com 200 m² → 0,02 e cabe folgado → não pergunta; casa solta.
- Sem pergunta, a casa é **solta** e o motor escolhe a posição. A escolha fica nas premissas e pode ser mudada depois.
- Encostar numa divisa zera o afastamento daquele lado; os afastamentos dos lados não marcados continuam como recomendação (5.2).

### 6.3 Pré-dimensionamento (DEC-0018, DEC-0024, DEC-0025)
Antes da etapa 1, cada item pedido ("mesa para 6", "ilha", "pia de 2 m") é convertido em dimensões mínimas do cômodo, usando a **biblioteca de medidas**. Cada mínimo guarda sua **origem** legível ("largura mínima da cozinha = 3,20 m por causa da ilha…"). Os itens têm presets de tamanho e aceitam medida personalizada.

### 6.4 Retrocesso (DEC-0019, DEC-0020, DEC-0021, DEC-0026)
- Uma etapa que não consegue cumprir sua tarefa devolve um **motivo estruturado** (etapa, elemento, tipo, valor, explicação), que vira restrição aprendida na etapa anterior.
- As restrições aprendidas aparecem num **caderno visível**, marcadas como rígidas ou suaves, e o usuário pode removê-las.
- Cada etapa tem um orçamento de tentativas e de tempo. Ao estourar, ao detectar ciclo ou quando a nota cai abaixo de um piso, o sistema **negocia com o usuário** o que ceder, mostrando o custo de cada opção.
- O solver sempre devolve a melhor solução até o momento; a interface nunca trava.
- Todo retrocesso aparece no console e na planta, com a versão anterior em "fantasma".

## 7. Interpretação do pedido (DEC-0005, DEC-0006)

- O pedido vira um **JSON de schema fixo**, validado antes de chegar ao motor.
- Um **parser de regras** cobre o que é estruturado (números, cômodos, palavras-chave). Ele funciona **sem o LLM**.
- Um **LLM pequeno local** cobre o texto livre e só preenche campos do JSON (ex.: "oficina longe dos quartos" → relação afastar, oficina × dormitórios, intensidade 4). Nunca gera coordenadas.
- O provedor de LLM é substituível. O modelo específico e o runtime (llama.cpp, Ollama ou similar) **dependem de um teste no hardware de referência** (seção 12).
- Preferências do texto livre aparecem como premissas editáveis no painel, para o usuário corrigir uma interpretação errada.

## 8. Geradores (DEC-0010, DEC-0050)

Todos os geradores seguem uma **interface comum**: recebem o problema da etapa (premissas, restrições, nó pai), um K, uma semente e um orçamento; emitem eventos de progresso e devolvem soluções no mesmo modelo de planta, avaliadas pela mesma pontuação.

1. **CP-SAT** (primeiro): variáveis inteiras para posição e tamanho de cada cômodo na grade; sem sobreposição (`NoOverlap2D`); contido no terreno com recuos; mínimos de largura e área; adjacência medida como **comprimento de parede compartilhada**. A diversidade das K soluções vem de resolver em sequência, exigindo distância mínima das soluções anteriores, ou de variar pesos e topologia **[a cargo do construtor]**, desde que a métrica de diversidade (seção 9) aprove o resultado.
2. **Árvore de subdivisão** (segundo): corta o terreno recursivamente seguindo o grafo de zonas. É rápida e muito visual.

Os geradores 3 e 4 entram depois do MVP sem refatoração, graças à interface comum.

Desde a calibração do M1.1, o CP-SAT usa a **formulação por malha de linhas em duas fases** descrita na seção 21.1; a descrição do item 1 acima vale como histórico do M1.

**Meta de desempenho [decisão do Agente]:** para 8 a 12 cômodos, cada alternativa sai em até ~5 s no hardware de referência, e o conjunto de K em até ~20 s. O gerador **transmite soluções parciais desde o M1** (eventos), e a interface mostra a melhor até o momento. Se a meta não for atingida no teste da seção 12, a grade ou o K padrão são revistos, e isso é registrado como decisão.

## 9. Diversidade das alternativas (DEC-0023)

As K alternativas de uma etapa precisam ser **diferentes de verdade**. **[Revisto na S08, DEC-0138: descreve o código.]**

- **Distância:** fração dos pares de cômodos cuja **posição relativa** (quem está à esquerda, à direita, à frente ou atrás de quem) mudou de verdade: nenhuma relação que valia numa planta vale na outra. A sobreposição de áreas não entra. Cômodos com o mesmo pedido são intercambiáveis: vale o melhor emparelhamento (24.1).
- **Escolha gulosa e sequencial:** uma planta por vez. Cada resolução exige que pelo menos 15 % dos pares difiram de cada planta já vista e do espelho dela (22.4), também com os cômodos intercambiáveis trocados. As vistas incluem as reprovadas na validação. Não há piso de nota, nem escolha do conjunto mais diverso entre candidatas.
- **Menos de K plantas:** a geração diz o motivo, no aviso de cada planta e na CLI: o **orçamento esgotou** (pode haver mais), **não há mais** plantas diferentes o bastante das já vistas, com aquela implantação (provado pelo solver; quando a busca exige todas as janelas, o aviso diz isso) ou o **limite de tentativas** acabou.
- **Tentativas de forma (22.3):** a partir da 2ª alternativa, a busca começa pela primeira forma ainda não provada inviável (DEC-0126). As plantas são as mesmas sempre que a prova repetida caberia no orçamento, como nos 5 pedidos da bancada; só o tempo muda.

**Nota (DEC-0138):** a versão 1.7 previa uma distância que somasse a sobreposição de áreas e a escolha das K plantas que maximizasse a menor distância entre pares, acima de um piso de nota. O tema volta no **M3** (A vs. B) e no **M7** (comparação de geradores).

## 10. Modelo de dados

**[Decisão do Agente]**, partindo do IDEIA.md (DEC-0015) e de DEC-0046:
- **Unidade interna:** milímetros inteiros. Exibição em m e cm. A grade de snap é independente: padrão 100 mm, configurável.
- **Entidades com ID único:** `Project`, `Site` (polígono, recuos, aresta da frente, direção do norte), `Floor`, `Room` (tipo, zona, geometria, mínimos com origem), `Wall` (eixo, espessura, interna/externa), `Opening` (porta/janela, parede, posição, largura), `Furniture`, `Relation`, `Preference`, `Constraint` (rígida/suave, origem, aprendida ou não), `AcceptedWarning`, `StateNode`.
- A geometria é genérica (polígono), mas os algoritmos do MVP só aceitam retângulos e terreno retangular, com um único `Floor` (DEC-0046).
- Espessuras de parede padrão: externa 150 mm, interna 100 mm **[decisão do Agente; valores a revisar com a biblioteca de medidas]**.
- O projeto salva e abre como um arquivo JSON (o botão "salvar/abrir" da faixa superior).

## 11. Interface (DEC-0013, DEC-0022, DEC-0027, DEC-0028, DEC-0040 a DEC-0045)

Referência visual aprovada: [mockups/layout-v5.html](mockups/layout-v5.html).

- **Tema escuro**, inspirado no AutoCAD, muito mais simples. Paleta: preto, cinzas, branco, laranja e roxo.
- **Faixa superior** (30% maior que a do v2): novo, abrir, salvar, excluir, abas de projeto e indicador de etapa.
- **Planta** com malha infinita, pan e zoom; ao definir o terreno, o contorno aparece e a tela centraliza. Mostra só as **cotas do terreno** no MVP, no estilo do AutoCAD (DEC-0044).
- **Painel direito:** 70% premissas, 30% console (DEC-0043).
  - Premissas: grafo de relações em miniatura no topo; depois terreno, cômodos, itens, relações, "o que você valoriza" e avisos, separados por linhas suaves. Fatos em texto corrido; intensidades com **1 a 5 pontos** na cor da direção (verde = quero/aproximar, vermelho = evitar/afastar) (DEC-0045). Item mais recente em laranja.
  - Campo de texto livre 30% maior, com o rótulo "✎ Texto livre: ajuste qualquer coisa que não foi perguntada".
  - Console em monoespaçada pequena, com horário e scroll.
- **Faixa de baixo:** "a decisão da vez", uma pergunta por vez, com texto ~17 px e botões grandes. No A vs. B, duas plantas grandes lado a lado, resumo curto e simétrico das diferenças com barras e "ver detalhes" (DEC-0037, DEC-0039).
- **Grafo de bolhas:** nasce grande no centro com animação de forças com inércia; nós retangulares com tamanho pela área e cor pela zona; ligações de atração e repulsão com estilos diferentes e pesos em números. Quando os primeiros esboços aparecem, encolhe para o painel (DEC-0022, DEC-0028).
- Movimento com propósito, nunca enfeite. Nada de cara de dashboard.

## 12. Validações técnicas antes de fixar dependências

Cada candidata entra só depois de um teste curto que a justifique (DEC-0009):

| Candidata | O que validar |
|---|---|
| OR-Tools CP-SAT | instala no Python 3.13; resolve 8–12 cômodos em grade de 100 mm num terreno 25×10 m em poucos segundos no hardware de referência |
| ezdxf | gera DXF com os layers da seção 13 e abre num visualizador DXF |
| NetworkX | só se o grafo precisar de algoritmos além do trivial; senão, estrutura própria |
| FastAPI + WebSocket | stream de eventos para o console sem travar a interface |
| Pydantic | validação do JSON do pedido e dos comandos |
| LLM local (ex.: modelos de 1–4 B parâmetros quantizados) | cabe em 8 GB junto com o resto, responde em segundos, preenche o JSON corretamente num conjunto de frases de teste |
| Build do TypeScript (ex.: Vite) e desenho da planta (SVG ou Canvas) | **[a cargo do construtor]**, com o requisito de animação fluida e pan/zoom |

## 13. Exportação DXF (DEC-0008)

- Via ezdxf, sem precisar do AutoCAD.
- Layers do MVP **[decisão do Agente, a partir da lista pendente da DEC-0015]**: `A-TERRENO`, `A-EIXOS` (DEC-0068), `A-PAREDES-EXT`, `A-PAREDES-INT`, `A-PORTAS`, `A-JANELAS`, `A-MOBILIARIO`, `A-COTAS`, `A-TEXTOS`, `A-AREAS`, `A-AVISOS` (violações aceitas).
- Representação (DEC-0068): paredes como **hachura sólida**, estendidas até a face da parede perpendicular (quinas e encontros em T fechados); **eixos** em layer próprio, vermelho, traço-ponto; `A-AREAS` com o contorno da **área útil** (faces internas).
- Unidade do desenho em milímetros.

## 14. Biblioteca de medidas e base teórica (DEC-0024, DEC-0038)

- `data/`: dados de referência estruturados (YAML ou JSON) com **fonte, versão e data** em cada valor. Dois conjuntos iniciais:
  - **catálogo de tipos de cômodo:** zona, classe de passagem (5.5), mínimos provisórios ou citados. É a **fonte única** dessas informações; o código não repete listas de cômodos;
  - **medidas de itens:** móveis, eletrodomésticos, louças e folgas, com presets de tamanho.
- `docs/theory/`: uma nota de síntese por tema (o que é, por que importa aqui, fórmulas, exemplo, referências). Temas obrigatórios antes de implementar: agregação multicritério (Choquet, Pareto) e obtenção de pesos (Likert, AHP, conjoint, Bradley-Terry).
- No MVP, a biblioteca começa pequena: os itens que os testes e o exemplo de referência usam.

## 15. Testes

- Uma funcionalidade só está pronta com testes passando (CLAUDE.md).
- O **validador** é a peça mais testada: casos válidos e inválidos para cada regra da seção 5.1.
- Todo gerador roda contra um conjunto de **casos de referência** (terrenos e programas de cômodos), e toda solução gerada passa pelo validador no próprio teste.
- O parser de regras e o LLM têm um conjunto de frases com o JSON esperado.
- O DXF exportado é relido e conferido (layers, entidades, unidades).
- A interface tem testes de ponta a ponta com playwright nos fluxos principais.

## 16. Marcos de construção [decisão do Agente]

Cada marco entrega algo que roda e é testado:

| Marco | Entrega |
|---|---|
| M0 | Esqueleto do repositório, modelo de dados, validador geométrico e exportador DXF (com uma planta escrita à mão) |
| M1 | Gerador CP-SAT da etapa 1 com K alternativas diversas e pontuação decomposta; tudo via linha de comando (a árvore de estados foi para o M2, DEC-0076) |
| M1.1 | Forma e implantação: bloco retangular sem vazios internos, paredes alinhadas, implantação previsível, encostar na divisa em lote pequeno, muro, áreas externas e esquema de 4 cores (seção 20) |
| M1.2 | Dimensionamento pelo mobiliário: dados D2 de mobiliário mínimo e folgas, verificação "cabe?" e perfis de mínimo (seção 20) |
| M2 | Servidor local e interface: malha, terreno com cotas, premissas, console ao vivo, faixa de decisões, escolha entre alternativas, salvar/abrir, exportar DXF |
| M3 | Grafo de bolhas animado e A vs. B com resumo simétrico |
| M4 | Etapa 2: portas (alcançabilidade) e janelas |
| M5 | Interpretação: parser de regras, depois LLM local |
| M6 | Pré-dimensionamento com a biblioteca de medidas e retrocesso com restrições aprendidas e negociação |
| M7 | Gerador por árvore de subdivisão e comparação lado a lado |
| M8 | Etapa 3: mobiliário simplificado |

**Onde termina o MVP:** o responsável decide ao longo do caminho (DEC-0017). **Sugestão do Agente:** considerar o MVP fechado em M5, quando o fluxo completo (pedido em texto → alternativas → escolha → DXF) já funciona.

## 17. Estrutura do repositório (DEC-0058)

```
src/pygridplan/        pacote Python (motor), layout "src"
  model/               entidades e serialização
  validation/          validade geométrica e recomendações
  pipeline/            etapas, árvore de estados, retrocesso
  generators/          cpsat/, subdivision/
  scoring/             critérios, agregação, diversidade
  interpret/           parser de regras, LLM, schema do pedido
  export/              dxf
  server/              comandos e eventos (HTTP/WebSocket)
web/                   interface TypeScript
data/                  dados de referência versionados (catálogo de cômodos, medidas)
tests/                 testes; fixtures/ guarda os casos de referência
docs/design/           documentos de design e mockups aprovados
docs/plans/            planos de implementação, um por marco
docs/theory/           fundamentação teórica
out/                   saídas geradas (DXF, projetos salvos) — fora do git
```

Cada pasta nasce quando o primeiro arquivo dela é criado; não se criam pastas vazias. Os subpacotes de `src/pygridplan/` são o alvo; o construtor pode juntar ou separar módulos conforme o código pedir.

## 18. O que fica a cargo do construtor

- Nomes exatos de comandos, eventos, módulos e funções.
- Estratégia concreta de diversidade no CP-SAT, desde que passe na métrica da seção 9.
- Ferramenta de build do TypeScript e técnica de desenho (SVG ou Canvas).
- Formato dos arquivos da biblioteca de medidas (YAML ou JSON).
- Tempo e tentativas padrão de cada etapa, desde que configuráveis.

## 19. Questões em aberto

- Ponto final do MVP (seção 16).
- Modelo e runtime do LLM local (seção 12).
- Fontes de referência das medidas (Neufert, NBR 15575, outras) e como citá-las (DEC-0018).
- Perguntas, ordem e escala do quiz de preferências (DEC-0032).

## 20. Qualidade das plantas: M1.1 e M1.2 (S04, DEC-0080 a DEC-0083)

Contexto: as 4 plantas do M1 são válidas, mas têm silhueta recortada, vãos internos sem uso, pouca parede "na mesma reta" e implantação aleatória no lote. **Não é um erro de código; é uma lacuna do modelo:** no M1, o solver só penalizava o perímetro da caixa envolvente e buscava o tamanho-alvo de cada cômodo isoladamente. Nada pedia um bloco cheio, alinhamento de paredes, cômodos iguais enfileirados ou uma posição definida no lote. O solver escolheu, entre milhões de arranjos válidos, um qualquer.

### 20.1 M1.1 — Forma e implantação

1. **Bloco cheio.** Novo critério `void_area` = área da caixa envolvente − soma das áreas dos cômodos, com peso alto. A planta tende ao retângulo cheio; formas em L e T continuam possíveis quando o programa ou o lote pedirem.
2. **Sem vazio interno sem uso.** Um vazio cercado por cômodos dos quatro lados é **rejeitado**, a menos que o pedido peça um pátio ou jardim de inverno (aí o vazio vira área externa rotulada). Recortes na borda do bloco viram área externa.
3. **Paredes na mesma reta.** Novo critério `alignment`, que premia cômodos vizinhos com faces na mesma linha (mesmo x, x2, y ou y2) e cômodos do mesmo tipo com a mesma profundidade e alinhados (ex.: 3 quartos enfileirados). É um critério **suave**: nunca passa por cima de uma relação ou área pedida pelo usuário.
4. **Implantação previsível.** Por padrão, a casa encosta no **recuo frontal** (o quintal fica no fundo) e fica **centralizada na largura** do lote. **[decisão do Agente]**
5. **Lote pequeno: encostar na divisa.** Sem `attached_sides` no pedido, se o programa não couber com os afastamentos laterais e de fundo, o gerador tenta de novo permitindo encostar: uma lateral, depois as duas, depois o fundo. A escolha aparece como **aviso**. Lado a menos de 1,5 m da divisa fica marcado **"sem janela"** (Código Civil, art. 1.301), regra que o M4 vai aplicar às aberturas. Com interface (M2), isso vira a pergunta de implantação da seção 6.2.
6. **Muro.** Todo o perímetro do lote recebe muro (frente, fundos e laterais), por dentro da divisa, com espessura padrão de 150 mm **[decisão do Agente; valor a confirmar numa trilha de dados]**. Layer DXF novo: `A-MURO`. O portão entra com as aberturas (M4).
7. **Áreas externas e cores.** Toda área do lote vira uma de **4 categorias**, com uma cor cada (DXF por layer, SVG e interface):
   - **interna seca** (salas, quartos, closet, circulação, escritório, garagem fechada…);
   - **interna molhada** (banheiro, lavabo, cozinha, lavanderia), útil para a hidráulica;
   - **externa construída** (varanda, área gourmet, calçadas, pátio; no M1.3, o abrigo de carro aberto);
   - **externa verde** (quintal, jardim, o que sobra dentro do muro).

   A zona (social, íntima, serviço) continua aparecendo no grafo de bolhas, não na cor da planta.

   **[Corrigido na S12 (trilha D4, DEC-0162, pergunta 5):** a garagem saía na lista de externa construída, mas o catálogo nunca a marcou como `exterior`, e o código a pinta de interna seca. Nenhuma lei lida chama a garagem de área externa: a lei separa garagem fechada, abrigo aberto e vaga descoberta. A garagem do catálogo é a fechada; o abrigo aberto (`exterior`) é um tipo novo, previsto para a E3 do M1.3.]
8. **Permeabilidade.** Aviso quando a área verde ficar abaixo de 25% do lote. É uma referência municipal (Curitiba, Decreto 1733/2020, art. 5º, II); a lei local manda. As zonas urbanas comuns lidas na D4 pedem de 10 a 30 %. **[Corrigido na S12 (DEC-0163): a frase dizia "a referência mais comum da D1", mas a D1 tinha uma cidade só com 25 %.]**

### 20.2 M1.2 — Dimensionamento pelo mobiliário

Conclusão da D1, aceita pelo responsável: **a área mínima de um cômodo é consequência do mobiliário mínimo mais as circulações.**

1. **Trilha D2 (dados):** mobiliário mínimo por tipo de cômodo (cama, guarda-roupa, sofá, mesa, pia, fogão, geladeira, louças, tanque, lavadora) e as folgas de uso. Fontes: anexo da NBR 15575-1, MCMV e fabricantes, registradas em `data/furniture.yaml`, com fonte por valor.
2. **Verificação "cabe?":** para cada cômodo, um pequeno empacotamento (CP-SAT) testa se o mobiliário mínimo com as folgas cabe no retângulo útil e se sobra uma faixa de passagem até a porta. Ela roda como validação de cada alternativa e **deriva a largura e a área mínimas** de cada tipo.
3. **Perfis de mínimo.** As fontes divergem, e isso não é problema: o usuário escolhe o perfil.
   - **conservador** (padrão): o maior mínimo entre as fontes;
   - **mediana**: a mediana das fontes;
   - **personalizado**: o valor que o usuário informar.

   O objetivo é o gerador nunca propor um cômodo em que o que foi pedido não cabe, **sem** precisar de dezenas de perguntas.
4. **Itens pedidos** ("mesa para 6", "cama king", "pia de 2 m"): entram no conjunto de mobiliário daquele cômodo e aumentam os mínimos dele. É o pré-dimensionamento da seção 6.3, antecipado do M6.

**Design detalhado (S07, aprovado na DEC-0139):** [m1-2-furniture-sizing.md](m1-2-furniture-sizing.md). Ele troca os perfis do item 3 por perfis nomeados pela fonte (DEC-0114) e detalha a verificação do item 2 (DEC-0115). **Implementado na S13** (DEC-0195 a DEC-0205).

Ordem: **M1.1 → M1.2 → M2.** A interface só deve mostrar plantas que já pareçam plantas.

## 21. Calibração do M1.1 e função da circulação (S05, DEC-0089 a DEC-0094)

Contexto: o M1.1 fechou **pausado** porque a meta de bloco cheio não era atingida (compacidade de 0,78 a 0,89) e o responsável apontou que a circulação não tinha função: era só um cômodo pequeno, colocado em qualquer lugar. As medições e as alternativas descartadas estão em [docs/plans/m1-1-calibration.md](../plans/m1-1-calibration.md). **[Tudo nesta seção é decisão do Agente, a aprovar.]**

### 21.1 Formulação por malha de linhas, em duas fases

A causa não era o peso dos critérios. Com retângulos livres numa grade de 10 cm, o solver parava longe do ótimo mesmo com 8 vezes mais tempo. A formulação mudou:

1. **Malha de linhas de parede.** A casa é uma malha de até 6 × 6 faixas. As linhas têm **posição variável** (múltiplos de 100 mm) e distam pelo menos uma passagem (900 mm). Cada cômodo ocupa um bloco de células.
2. **Cobertura exata.** Cômodos e até 2 **recortes de borda** cobrem a malha inteira. O bloco cheio e as paredes na mesma reta deixam de ser preferências: saem **por construção**. Um vazio fechado é impossível; a casa em L, T ou degrau continua possível, mas custa.
3. **Fase 1 — topologia.** Decide quem fica ao lado de quem. O objetivo é só combinatório: relações, sol, áreas molhadas, cômodos iguais, recortes e uma **janela de área** (prêmio por cada cômodo ficar entre 0,8 e 1,25 vez o alvo).
4. **Fase 2 — medidas.** Com a topologia fixa, só as linhas se movem. O objetivo é o exato: desvio de área, área vazia e área de circulação, com os mesmos pesos da nota.
5. **Busca reprodutível.** Oito estratégias do CP-SAT rodam lado a lado com tempo determinístico e vale a melhor: a mesma semente dá a mesma planta. (O mecanismo foi revisto na S07: orçamento em lotes, sem LNS; ver 22.5.)

### 21.2 Circulação com função

Quando o programa tem um cômodo de circulação:

1. **Ela liga cômodos.** Toda circulação tem parede comum (onde cabe uma porta) com pelo menos 2 cômodos.
2. **Os privativos da zona íntima abrem para ela.** Quarto, banheiro e closet têm parede comum com a circulação ou com um cômodo que os aceite como suíte (`suite_access`: quarto → closet → banheiro). Como o pedido ainda não diz qual closet é de qual quarto, vale qualquer quarto. Não abrem direto para a sala ou a cozinha. Despensa, depósito e lavabo continuam podendo abrir para qualquer cômodo atravessável.
3. **Pelo menos um banheiro é social:** um banheiro abre para a circulação, ou um lavabo abre para um cômodo atravessável. Abrir só para dentro de um quarto não conta.
4. **A entrada principal não é pela circulação**, se houver outro cômodo atravessável. A circulação ainda pode tocar a fachada (pendência).
5. **Ela é uma faixa.** O lado menor tem no máximo 1,50 m (medido no eixo das paredes). Circulação não serve para encher o bloco.
6. **A nota mede a função.** O critério `circulation` passa a ser **função × economia**: a fração dos privativos íntimos que abrem para a circulação, vezes (1 − área de circulação / área útil total). Sem cômodo de circulação, o critério não entra na nota. **[Revisto na calibração 2: a economia virou ausência de sobra, seção 24.4.]**

Sem circulação no programa, vale a regra antiga: o privativo abre para qualquer cômodo atravessável. A **validade** (seção 5.1) não mudou: uma planta em que o quarto abre para a sala continua válida; é o gerador que não a propõe quando há circulação.

### 21.3 Regras de forma dos cômodos

1. **Proporção.** O lado maior de um cômodo interno tem no máximo 2,5 vezes o menor. Circulação e áreas externas (varanda, pátio) ficam de fora.
2. **Cômodos iguais.** Só se premiam medidas iguais entre cômodos do mesmo tipo **e com o mesmo alvo de área**: dois quartos pedidos com 12 e 10 m² não são forçados a ficar iguais.
3. **Espelho não é alternativa.** Num lote simétrico na largura (sem um lado só encostado, norte na frente ou no fundo), a planta espelhada de uma alternativa não conta como outra alternativa.
4. **Janela de área.** Um cômodo com área-alvo fica entre **0,7 e 1,5 vezes** o alvo (área útil aproximada). Se o alvo for menor que o menor cômodo possível (o maior entre a área mínima do tipo e a largura mínima ao quadrado), o teto vale sobre esse mínimo. Um alvo que não cabe no lote dá erro com a soma das áreas pedidas. Substitui a trava de 1,8 vezes do M1.1 (DEC-0093).

### 21.4 Resultado e o que fica pendente

- Compacidade de **0,97 a 1,00** nos 5 pedidos de referência (antes: 0,79 a 0,98) e área de 0,80 a 0,89 (antes: 0,60 a 0,96), sem cômodo acima de 1,5 vez o alvo.
- **Tempo:** 1 a 15 s por resolução; 26 a 111 s para 4 alternativas (máquina livre). A meta da seção 8 (~5 s e ~20 s) **não é atingida**; fica como pendência para o M2, onde a transmissão de soluções parciais muda o que o usuário percebe.
- No programa mínimo a área piorou (0,96 → 0,88): a malha alinha cômodos pequenos com os grandes e eles crescem até o teto. Detalhes no relatório.

## 22. Regras da conferência visual do responsável (S06, DEC-0099 a DEC-0102 e DEC-0106 a DEC-0108)

Contexto: o responsável conferiu as 16 plantas da calibração (4 pedidos × 4 alternativas), imaginando por onde as pessoas entrariam e circulariam. As regras abaixo traduzem as observações dele. **[Regras formuladas pelo Agente a partir das observações; aguardam aprovação.]**

**Princípio (DEC-0108, do responsável):** norma e lei são **referência**, não teto. Nenhuma regra do gerador é mais rígida que a lei por padrão. O que a lei não exige, ou exige só em alguns municípios, vira **critério de nota** ou **sugestão** que o usuário avalia, e o usuário pode apertar ou afrouxar o rigor. O gerador deve achar a solução mais inteligente e oferecer opções, sem tratar nenhuma preferência como verdade absoluta.

### 22.1 Zoneamento: por onde se chega à circulação (DEC-0107, substitui a DEC-0097)

- É **critério de nota** (`zoning`, peso 2), não proibição.
- Cada circulação e cada cômodo de uso concentrado (escritório, home theater) vale o maior `access_hub` entre os cômodos com que tem passagem:
  - sala de estar, sala de jantar, hall e sala íntima valem **1**;
  - cozinha e copa valem **0,5**: é aceitável, e o responsável aceita a cozinha grande como ponte;
  - área de serviço e os demais valem **0**.
- Para o escritório, a circulação também vale 1. Sem nenhum cômodo de acesso no programa, o critério não entra.
- `access_hub` é preferência de projeto [X], registrada no catálogo.
- **Futuro (M2):** o usuário ajusta essas preferências em tempo real; o valor da cozinha pode crescer com a área dela.

### 22.2 Janelas em níveis (DEC-0106, substitui a DEC-0098)

O catálogo diz, com fonte, quanto cada tipo precisa de janela para o exterior (`window_need`):

| Nível | Tipos | Fonte | Comportamento padrão |
|---|---|---|---|
| obrigatória | sala, quarto, quarto de solteiro | MCMV 725: janela de sala e dormitório não pode dar para poço | restrição |
| preferida | cozinha, banheiro, lavabo, área de serviço, escritório | códigos municipais (DF, Porto Alegre) pedem abertura, mas aceitam duto ou meio mecânico para banheiro, lavabo e serviço | critério de nota (`ventilation`, peso 1) e aviso |
| nenhuma | closet, circulação, despensa, depósito, hall e o resto | nenhuma fonte exige | nada |

- **Aviso:** um cômodo "preferida" sem parede externa recebe a sugestão "duto, poço ou claraboia" para o usuário avaliar. Um banheiro bem encaixado no meio de uma casa de médio ou alto padrão pode ser a melhor solução.
- O lavabo sem chuveiro segue a mesma regra: abertura para uma área mais interna é aceitável.
- **Rigor no pedido** (`window_rule`):
  - `default`: a tabela acima;
  - `strict`: toda janela pedida vira restrição;
  - `relaxed`: nenhuma vira, e o usuário assume a solução.

**[Escopo da fonte, corrigido na S12 (trilha D4, DEC-0163):** o item do MCMV obriga só o programa, e a 1ª frase dele é incondicional, mas o fim fala em área comum do edifício: a redação **sugere edifício** (inferência, não fato). Fora do programa, vários códigos municipais aceitam pátio ou poço com dimensão mínima. Na casa, a janela obrigatória de sala e quarto é decisão de projeto, apoiada no MCMV e nos códigos municipais que pedem janela para sala e quarto [L-mun]. O nível e a fonte no catálogo não mudam (DEC-0162, pergunta 11).]

**[Revisto na calibração 2 (DEC-0146): a janela preferida também é tentada como restrição antes de relaxar, o peso de `ventilation` passa a 3, só conta a parede onde a lei permite janela e a claraboia vem antes do duto. Ver a seção 24.2.]**

### 22.3 Retângulo antes de recorte (DEC-0099)

- Observação: o "buraco" no lote pequeno é "área perdida que poderia ser um banheiro maior, quarto maior", e dificulta a obra.
- O gerador tenta, em ordem:
  1. retângulo cheio com o teto de área de 1,5 × o alvo;
  2. retângulo cheio com teto de 2,0 ×;
  3. só então recortes de borda (L, T, degrau).
- Cada tentativa só roda se a anterior for **provada** inviável.

### 22.4 Espelho nunca é alternativa (DEC-0100)

Duas alternativas que são o espelho uma da outra pareceram repetidas ao responsável, mesmo com a casa encostada num lado só. O espelho passa a ser proibido sempre (substitui o item 3 da seção 21.3). Das duas orientações, fica a melhor (24.1).

### 22.5 Orçamento de busca e reprodutibilidade (DEC-0101, revista pela DEC-0123 na S07)

**Contrato.** O mesmo pedido, com a mesma semente e o mesmo orçamento, dá as mesmas plantas, inclusive quando a busca para sem provar o ótimo e com a máquina carregada. É o que o M2 ao vivo precisa. Foi medido com o OR-Tools 9.15.6755 nesta máquina (Windows, x86-64). Com outra versão do OR-Tools ou outro processador, a planta pode mudar, e a reprodutibilidade precisa ser conferida de novo: o teste abaixo faz isso. **[decisão do Agente]**

**Orçamento em lotes, não em tempo.** A busca para depois de um número fixo de **lotes sincronizados** do CP-SAT (`max_num_deterministic_batches`). O 1º lote de cada fase só carrega o modelo:

- fase 1: `DEFAULT_BATCHES` = 9 (6 até a calibração 2; ver 24.6). Pedidos pequenos param antes, ao provar o ótimo. Na bancada da calibração 2, 7 das 20 alternativas param no orçamento;
- fase 2: `POLISH_BATCHES` = 2. Na bancada, a fase 2 provou o ótimo nas 20 alternativas. Se um dia ela não terminar, vale a planta da fase 1, como antes.

Na CLI, `--batches` substitui `--time-limit`; o mínimo útil é 2, e `batches` < 1 é recusado, porque no CP-SAT 0 lote significa "sem limite". O limite antigo de 20 unidades (DEC-0101) existia porque, com 4, a casa de 12 cômodos saía como "casa-corredor".

**Configuração do CP-SAT:** 8 estratégias de busca completa intercaladas (`interleave_search`), **sem LNS** (`use_lns = False`) e **sem troca de cláusulas binárias** (`share_binary_clauses = False`). A troca de cláusulas *glue*, a de limites e as sementes não mudaram.

**Diagnóstico (S07).** Medido com 3 execuções simultâneas por configuração, comparando o vetor de solução inteiro:

| Causa | Evidência |
|---|---|
| **LNS** (busca por vizinhança) | No modelo da 2ª alternativa da casa grande, mesmo com todas as trocas desligadas e lotes fixos, o objetivo variou de 6,42 a 7,76. Só com o LNS desligado, as 3 execuções saíram idênticas. Com 1 worker e `interleave_search` (todas as estratégias, LNS incluído, numa thread só) também varia: 7,72 / 7,16 / 6,57. |
| **Troca de cláusulas binárias** | Com o LNS desligado e as binárias ligadas: 7,55 / 7,69 / 7,81. No modelo da 1ª alternativa, ligar só as binárias já muda a planta. |
| **Parada por tempo determinístico** | A parada só acontece entre lotes: com limite 20 a busca gastava de 20,0 a 21,1 (o total oscila com o LNS) e chegava a 28 no programa básico. Com o LNS desligado, o total fica exato, mas a contagem de lotes é determinística por construção e não depende disso. |

O próprio código do OR-Tools reconhece a lacuna: em `ortools/sat/cp_model_solver.cc` (tag v9.15), um comentário de `FullProblemSolver` diz que parte da troca de informação entre threads ainda não acontece nos pontos de sincronização ("Fix that so we can have a deterministic parallel mode").

**Opções medidas e descartadas:**
- 1 worker com `interleave_search`: 3,7 × o tempo de relógio e ainda não reprodutível, por causa do LNS. Uma estratégia só, sem intercalar (e portanto sem LNS), já tinha sido descartada na calibração do M1.1, porque o resultado variava muito de um pedido para outro (`docs/plans/m1-1-calibration.md`, seção 4);
- só a parada por lotes: não reprodutível;
- binárias desligadas com LNS ligado: reprodutível na 1ª alternativa, não na 2ª;
- sem LNS com 4 ou 5 lotes: mais rápido (até 35 % com 4 lotes), mas a pior alternativa da casa grande cai para 0,849 (4 lotes) ou 0,850 (5 lotes), abaixo de todas as execuções antigas (0,854 a 0,887).

**Efeito na bancada** (5 pedidos × 4 alternativas; tabela na DEC-0123):
- **Nota:** a média e a pior alternativa ficam dentro da faixa das execuções antigas ou acima dela, e a melhor fica igual ou acima.
- **Área:** sobe nos 3 quartos (0,871). Na casa grande, a média (0,827) fica 0,003 abaixo da pior execução antiga.
- **Tempo:** sobe ≈ 19 % (de 13 a 35 % nos 3 pedidos maiores), medido alternando antes e depois nas mesmas condições. É o custo da reprodutibilidade.
- **Reprodutibilidade:** as 20 alternativas saíram idênticas em 3 execuções, duas delas simultâneas.

**Teste:** `test_same_request_same_plans_when_the_search_stops_at_its_budget` gera 2 alternativas da casa grande duas vezes, ao mesmo tempo, confere que alguma resolução parou no orçamento e exige as mesmas plantas. A 2ª alternativa é a que exercita o LNS. O teste falhava antes da correção.

### 22.6 Segunda porta externa, para o M4 (DEC-0102)

- Observação do responsável: as casas maiores ganham com uma segunda porta para a área externa.
- O MCMV (Portaria 725/2023) exige duas portas de acesso na casa: uma na sala e outra de serviço, na cozinha ou na área de serviço.
- A regra entra com as aberturas no M4. A regra 22.2 já favorece (como preferência) a parede externa da cozinha e da área de serviço, onde essa porta cabe.

## 23. Aberturas e interação com o usuário (M2 e M4, DEC-0109)

### 23.1 O que o M1 garante e o que fica para depois

- O M1 decide **cômodos**, não portas. Uma parede comum de pelo menos 900 mm entre dois cômodos é uma **passagem possível**, não uma porta.
- As regras de acesso (circulação, suíte, banheiro social, zoneamento) garantem que existam boas posições de porta. A escolha das portas fica para a etapa de aberturas.
- Isso evita que preferências de porta "vazem" para o gerador de cômodos como restrições escondidas.

### 23.2 Observações do responsável guardadas para as aberturas

Nas conferências da S06, o responsável imaginou portas e trajetos. O que ele indicou entra como ponto de partida das etapas de aberturas:

1. **Entrada principal pela sala** e, nas casas maiores, uma **segunda porta externa** de serviço pela cozinha ou área de serviço (DEC-0102; o MCMV exige duas portas de acesso).
2. **Quartos e banheiro social pela circulação**, e a circulação pela sala. A cozinha como ponte é aceitável quando é grande.
3. **A porta não precisa ser centralizada**: perto do canto, ela encurta o corredor. Um corredor não precisa ir até o fim da casa, e o último quarto pode ser mais largo e abrir no fim do corredor.
4. **Escritório:** perto da sala, ele recebe visitas e clientes; perto dos quartos, fica mais íntimo. As duas opções são válidas e o usuário escolhe. Nunca só pelo closet ou pela área de serviço.
5. **Banheiro de suíte versus social:** o mesmo banheiro pode abrir para o quarto (suíte) ou para a circulação (social). É uma escolha da etapa de portas, que o usuário deve poder alternar.
6. **Ordem das etapas:** primeiro portas e passagens abertas (circulação interna); depois janelas, pensando em iluminação, ventilação e ventilação cruzada entre janelas e portas ou passagens.

### 23.3 Interação em tempo real (fundamental no projeto)

Pedido do responsável para o M2 e as etapas seguintes. A interação é o centro da experiência, não um detalhe de interface.

- **Portas surgindo:** depois de escolher a planta, o usuário vê as portas e passagens aparecerem. A parede "some" visualmente na largura de cada porta.
- **Sugestões do algoritmo** aparecem em outra cor em todas as posições recomendadas.
- **Aceitar tudo:** um botão acata de uma vez todas as sugestões, sem clicar em cada uma.
- **Colocar uma porta:**
  - com o mouse sobre uma parede, aparece um retângulo na largura da porta, que acompanha o cursor;
  - perto de um ponto sugerido, o retângulo **gruda** (snap) nele;
  - ao clicar, a porta se abre em tempo real.

  O usuário pode escolher o ponto sugerido, um ponto próximo ou um lugar que o algoritmo não sugeriu, criando passagens novas.
- **Configuração em tempo real** também para a disposição dos cômodos e a escolha entre plantas (seções 4.3, 4.4 e 11). As preferências do usuário, como o rigor das janelas (22.2) e o peso do zoneamento (22.1), mudam a geração ao vivo.

## 24. Calibração 2 do M1.1 (S11, DEC-0146 a DEC-0148 e DEC-0165 a DEC-0172)

Contexto: na conferência da S08, o responsável aprovou parte das 16 plantas e apontou banheiro sem janela, entrada pela cozinha ou pela lavanderia, corredor sem uso, banheiro social depois dos quartos e duas alternativas que eram a mesma. Plano, medições e o que não saiu: [docs/plans/m1-1-calibration-2.md](../plans/m1-1-calibration-2.md). As plantas conferidas estão congeladas em `tests/fixtures/plans/s08-calibration/`.

### 24.1 Cômodos intercambiáveis e a melhor orientação (DEC-0147)

- Dois cômodos são **intercambiáveis** se têm o mesmo tipo, a mesma área-alvo pedida e as mesmas relações (trocá-los não muda o pedido). A diversidade, o espelho e os padrões proibidos usam o melhor emparelhamento. Com 4 quartos iguais, são 24 permutações por padrão.
- No modelo, os intercambiáveis entram numa ordem fixa (quebra de simetria).
- Depois de cada resolução, a planta é comparada com a sua espelhada **no mesmo lugar do lote**. Fica a de maior nota, se o espelho não perder janela nem acesso. As duas contam como a mesma.

### 24.2 Janela antes da forma (DEC-0146)

- **Só conta a parede onde a lei permite janela:** a da rua, ou a que fica a pelo menos 1,50 m da divisa (`window_min_distance_mm`, Código Civil, art. 1.301). Até a S08, a parede colada na divisa contava, e uma sala saía sem janela possível.
- **Ordem das tentativas:** encosto por fora, janela no meio, forma por dentro.
  1. casa solta, **todas** as janelas como restrição: retângulo 1,5 × o alvo; retângulo 2,0 ×; recortes;
  2. casa solta, só as obrigatórias: as mesmas 3 formas;
  3. as divisas, na sequência da 20.1, repetindo 1 e 2.

  Não se encosta na divisa para ganhar janela. Sem cômodo `preferred`, há um nível só.
- **Relaxar só com prova.** Se o orçamento esgota no nível 1, a busca segue no nível 2, e a planta que ficou sem alguma janela diz que isso **não foi provado** (`windows_unproven`). Com a prova, o aviso é `windows_relaxed`.
- **As alternativas seguintes ficam no nível da 1ª.** Se não houver K plantas com todas as janelas, a geração entrega menos e diz o motivo.
- `strict` nunca relaxa; `relaxed` nunca tenta.
- **A parede voltada para um recorte estreito não aceita janela:** com outra parede da casa a menos de 1,50 m na frente, é poço, e o MCMV o veda para sala e quarto. No modelo, a face do recorte não conta como janela. Uma planta que ainda assim perder uma janela exigida é reprovada.
- **Avisos:** claraboia, poço ou duto, nessa ordem. A circulação sem parede que aceite janela recebe a sugestão de claraboia (`skylight`, só informativo).
- O lavabo tenta junto com os outros; no nível relaxado, nada o distingue.

### 24.3 Entrada principal (DEC-0148)

- **Por onde se entra:** a frente, ou uma lateral não encostada, com recuo em que cabem o muro (150 mm) e uma passagem (900 mm), se a parede do cômodo começar na **metade da frente** da casa. Mais para trás é entrada pelos fundos e não vale.
- **Quanto vale (`entry`, peso 2):** o `access_hub` do cômodo (sala 1, cozinha 0,5; fora da zona íntima), vezes (1 − distância da fachada ÷ fundo da casa) quando se entra pela lateral. **[A gradação é do Agente: com a lateral valendo cheio, o gerador propunha a sala a 7,9 m da rua. Confirmada pelo responsável na S12, com a interpretação da alt-2 do lote pequeno.]**
- **Restrição:** nunca pela circulação nem por cômodo de serviço que não dá acesso (lavanderia, garagem), se houver outro atravessável.
- **Avisos:** `kitchen_entrance` (só pela cozinha: alternativa) e `no_main_entrance`.
- `check_access` aceita a entrada pela lateral, com a mesma regra.

### 24.4 Corredor sem sobra (DEC-0148)

- `circulation` (peso 1 → **3**) = fração dos íntimos servidos × (1 − sobra ÷ necessário), cortado em 0.
- **Necessário:** a menor faixa do corredor, no eixo do lado maior, em que ainda cabe uma porta de 900 mm para cada dependente: um dos cômodos por onde se chega a ele, os privativos íntimos fora de suíte, um banheiro, os cômodos de uso concentrado que só têm acesso natural por ele e os atravessáveis que ficariam isolados. Código: `scoring/routes.py`.
- O peso é o da compacidade: corredor sem função é área construída sem uso.

### 24.5 Banheiro social (DEC-0148)

- `social_bath` (peso 1) = 1 − quartos por cuja porta a visita é **obrigada** a passar ÷ quartos do corredor. Vale 1 se um banheiro ou lavabo abre direto para a área social. Sem circulação, sem banheiro ou sem área social, não se aplica.

### 24.6 Busca

- Na fase 1, os termos novos são combinatórios (degraus de sobra, faixas da malha até a entrada lateral, quartos atravessados por índices). Com eles em milímetros, a busca gastava o orçamento em microajustes, a patologia da seção 21.1. A fase 2 usa os valores exatos.
- **Peso da área 2 → 3 [decisão do Agente, confirmada pelo responsável na S12]:** os quatro critérios novos tinham diluído a área de 2/14,5 para 2/21,5 da nota, e a 1ª planta da casa grande saiu com área 0,72, abaixo do piso de 0,75 da calibração da S05. Com 3, a participação volta a ≈ 13 %, e o gabarito não muda.
- O orçamento da fase 1 passou de 6 para 9 lotes (`DEFAULT_BATCHES`, confirmado na S12). Na casa grande, com 6 lotes, a nota da 1ª planta ia de 0,89 a 0,92 conforme a semente (3 sementes, degraus por ponta); com 9 lotes e os degraus atuais, de 0,91 a 0,95 (6 sementes). As duas medidas são de antes do peso 3 da área.

### 24.7 Gabarito do responsável

Os rankings da S08 viraram teste (`tests/test_owner_rankings.py`). A nota reproduz o 1º lugar dos 3 quartos, a ordem 1, 3, 4 entre as plantas que cumprem as regras, e põe as alt-2 e alt-4 do lote pequeno acima das outras. Três lugares ficam como falha esperada, com o motivo, para o aprendizado de pesos (M3): 2 acima de 4 e 1 em último no lote pequeno; 4 em último nos 3 quartos.
