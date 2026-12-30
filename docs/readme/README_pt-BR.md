<!-- Translated from README.md. The English README is the source of truth. -->
<div align="center">

<img src="../assets/logo.svg" alt="Logo do kill-or-build: um X vermelho para kill e um check verde para build" width="140">

# kill-or-build

**Sua ideia de negócio vale o seu tempo? Descubra antes de construir.**

Seu agente de IA pesquisa o mercado como alguém local: cada concorrente com link e preço, as plataformas que já fazem isso,<br />
as regras que podem bloquear a ideia e as lacunas que ninguém atende. Depois, um script, não a IA, decide: seguir em frente, pivotar para uma lacuna, aprofundar ou desistir.

[![Estrelas no GitHub](https://img.shields.io/github/stars/ahmedelakkad/kill-or-build?style=flat-square&logo=github)](https://github.com/ahmedelakkad/kill-or-build/stargazers)
[![Testes](https://img.shields.io/github/actions/workflow/status/ahmedelakkad/kill-or-build/tests.yml?branch=main&style=flat-square&label=tests)](https://github.com/ahmedelakkad/kill-or-build/actions/workflows/tests.yml)
[![Licença MIT](https://img.shields.io/badge/license-MIT-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white)](../../docs/INSTALL.md#before-you-start)
[![skills.sh](https://img.shields.io/badge/skills.sh-listed-6e40c9?style=flat-square)](https://skills.sh/ahmedelakkad/kill-or-build/kill-or-build)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-30a46c?style=flat-square)](../../CONTRIBUTING.md)

<sub>[English](../../README.md) · [简体中文](README_zh.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Español](README_es.md) · **Português (Brasil)** · [Français](README_fr.md) · [Deutsch](README_de.md) · [Русский](README_ru.md) · [Türkçe](README_tr.md) · [العربية](README_ar.md) · [Bahasa Indonesia](README_id.md) · [हिन्दी](README_hi.md)</sub>

<a href="../../docs/INSTALL.md"><img alt="Começar" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="../../docs/USAGE.md"><img alt="Guia de uso" src="https://img.shields.io/badge/Usage%20guide-30A46C?style=for-the-badge" height="40"></a>

<img src="../../docs/assets/demo.gif" alt="kill-or-build demo" width="820">

</div>

kill-or-build é uma skill para agentes que faz a pesquisa de mercado antes de você se comprometer com uma ideia. Seu agente pesquisa do jeito que os compradores locais pesquisam, nos idiomas deles, e registra cada concorrente com um link, um preço e sinais de adoção. Ele verifica se uma plataforma que o comprador já usa tem o recurso, se uma única empresa domina o mercado, se alguma regra impede e onde estão as lacunas não atendidas. Depois, um pequeno script em Python transforma essas evidências em um veredito, então a resposta não depende do humor da IA. Toda ideia entra no mesmo ranking, para você comparar várias de uma vez.

Use para avaliar uma ideia nova, comparar uma lista de ideias, mapear concorrentes de um produto que você já tem, encontrar uma lacuna em um mercado lotado ou analisar um país antes de expandir para ele. Há mais usos em "Também é útil para", mais abaixo.

Uma ideia só é descartada com evidências sólidas. Ter concorrentes nunca basta: um mercado lotado recebe CROWDED (as pessoas pagam por isso, você precisa de um diferencial ou de um ângulo melhor). Depois ele investiga do que os clientes dos concorrentes ainda reclamam, transforma essas dores em novos ângulos, checa os mais fortes como ideias próprias e indica um teste barato para fazer antes de construir. Um mercado lotado com uma lacuna comprovada recebe PIVOT.

Funciona com Hermes Agent, Claude Code, Codex, OpenCode, Gemini CLI, Cursor, GitHub Copilot e qualquer outro agente que consiga ler um `SKILL.md`, pesquisar na web e rodar Python.

```bash
npx skills add ahmedelakkad/kill-or-build
```

No Claude Code, você também pode instalar como plugin:

```text
/plugin install kill-or-build --marketplace ahmedelakkad/kill-or-build
```

Depois, peça ao seu agente:

```text
kill-or-build: cobrança de faturas atrasadas para freelancers no Reino Unido
```

É novo por aqui? O [guia de instalação](../../docs/INSTALL.md) cobre todos os agentes suportados, e o [guia de uso](../../docs/USAGE.md) explica como ler os resultados.

---

## Por que mais um validador de ideias?

A maioria dos validadores de ideias pede a um LLM que dê uma nota de 0 a 10 para a sua ideia. Essas notas são infladas: quase tudo sai com 7 ou 8, e a concorrência se perde na média. kill-or-build funciona ao contrário. Ele tenta matar a ideia, e a ideia só sobrevive se a pesquisa não conseguir matá-la.

| Validador típico | kill-or-build |
|---|---|
| Um LLM dá uma nota de 0 a 10 | Sem nota. Um script calcula o veredito a partir das evidências registradas |
| "Existem alguns concorrentes" | Conta os concorrentes ativos que fazem o mesmo trabalho para o mesmo comprador, um por empresa |
| Pesquisa em inglês | Pesquisa nos idiomas do comprador e em marketplaces locais, lojas de apps, sites de vagas e notícias de investimento |
| Uma pesquisa que falhou é lida como "sem concorrentes" | Uma pesquisa que falhou ou foi bloqueada conta como desconhecida, nunca como mercado vazio |
| Lotado significa morto | Lotado significa CROWDED: a demanda está comprovada, e ele mostra onde há espaço. Ele descobre do que os clientes ainda reclamam, checa os ângulos que saem disso e indica o teste barato que resolve a questão. Um segmento não atendido comprovado por evidências significa PIVOT |
| Concorda com você | Todo KILL precisa de um premortem reverso e do argumento mais forte contra ele |
| Adivinha quem você é | Pergunta o que você ou sua empresa realmente têm e nunca supõe. Uma vantagem comprovada (clientes, fornecimento, audiência) sobe a ideia no ranking sem distorcer o veredito |

## Como funciona

```text
sua ideia
   │
   ▼
1. Entrada     até 5 perguntas rápidas: quem paga, qual trabalho, quais regiões, o que você tem
   │
   ▼
2. Pesquisa    base global + pacotes regionais, nos idiomas de cada região
   │           camadas: concorrentes, alternativas, gambiarras, plataformas,
   │                    marketplaces, investimento, fracassos, regulação
   ▼
3. Registro    evidence.csv  (cada concorrente, preço, sinal de adoção, com URL)
   │           searches.csv  (cada consulta e fetch, falhas incluídas)
   ▼
4. Julgamento  check.json: sinais de KILL citando ids de evidência, ponto de entrada,
   │           vantagem do fundador, próximo teste, premortem, contraponto
   │           lotado: dores que os clientes ainda têm → 3 a 5 ângulos
   │                   → os 2 melhores checados como ideias próprias
   ▼
5. Cálculo     kob.py verdict  →  KILL / PIVOT / CROWDED / UNKNOWN / SURVIVES
   │
   ▼
6. Ranking     kob.py board    →  LEADERBOARD.md
```

O agente faz a pesquisa e a leitura. O script faz o julgamento, então ninguém consegue melhorar o veredito na conversa.

## Vereditos

| Veredito | Significado | O que fazer depois |
|---|---|---|
| **KILL** | Um bloqueio forte foi confirmado com fontes: uma plataforma que o comprador usa já oferece isso, um player domina o trabalho, uma regra que você não consegue superar, ou é mão de obra, não produto | Arquive e anote o que faria você olhar de novo |
| **PIVOT** | Lotado ou dominado, mas há evidências de que um segmento não é atendido | Rode o próximo teste e depois verifique a ideia mais específica |
| **CROWDED** | Concorrentes ativos suficientes com clientes reais. Os compradores já pagam por isso, então existe mercado, mas nenhum segmento não atendido foi encontrado | Não está morta. Veja primeiro as dores e os ângulos: cada ângulo vem com o seu próprio veredito. Depois rode o próximo teste para ver se o seu diferencial ou ângulo é real. Construa só se passar |
| **UNKNOWN** | Algo que decide o veredito não está na internet, e você ainda não contou. Não é aprovação | Responda às perguntas que ele faz. Pesquisa que ele mesmo pode fazer nunca acaba aqui |
| **SURVIVES** | Cobertura de pesquisa completa e nada a matou | Validação mais profunda e conversas com compradores. Não é um "pode ir" |
| **INCOMPLETE** | Os arquivos de evidências estão faltando ou malformados | O agente corrige e roda o veredito de novo |

Veja três execuções reais, com todos os arquivos que o agente escreveu, em [examples](../../examples/README.md): os três são CROWDED, cada um com as dores que seus clientes ainda têm e dois ângulos checados como ideias próprias.

### Sinais de KILL

| Sinal forte | Confirmado quando |
|---|---|
| `platform_native` (mata) | Uma plataforma que o comprador já paga oferece isso como recurso disponível para todos. Uma página oficial basta |
| `saturated` (dá CROWDED, nunca mata) | 5 ou mais concorrentes diretos ativos vendem para o mesmo comprador, e pelo menos um mostra adoção real. Calculado pelo script |
| `dominant_incumbent` (mata) | Um player claramente domina esse trabalho para esse comprador. Exige 2 fontes em domínios diferentes |
| `done_for_you_labour` (mata) | A receita cresce com as horas do fundador, não com o software |
| `regulatory_blocker` (mata) | Exige uma licença ou esbarra em uma proibição que o fundador não consegue superar de forma realista |

Sinais fracos aparecem no ranking como alertas, mas nunca matam: `tarpit`, `precedent_failure`, `platform_dependency`, `ai_commodity` e `unreachable_buyer`.

Você pode mudar os limiares para cada espaço de trabalho. Veja [Configuração](../../docs/USAGE.md#configuration).

## Regiões

Uma base global sempre roda. Os pacotes regionais adicionam idiomas locais, formas de pesquisar, plataformas, marketplaces, portais de licitação, sites de vagas e fontes de investimento.

| Pacote | Cobre | Idiomas |
|---|---|---|
| `global` | Sempre ativo | en |
| `us` | Estados Unidos | en |
| `uk-eu` | Reino Unido, Alemanha, França, Espanha, Itália, Países Baixos, Irlanda, Suécia, Polônia | en, de, fr, es |
| `mena` | Países do Golfo (CCG), Egito, Jordânia | en, ar |
| `latam` | Brasil, México, Argentina, Colômbia, Chile, Peru | pt, es, en |
| `india` | Índia | en, hi, hi-latn |
| `sea` | Indonésia, Filipinas, Vietnã, Tailândia, Malásia | en, id, vi, th, ms, tl |
| `africa` | Nigéria, Quênia, África do Sul | en, sw |

Precisa de outra região? É só pedir, por exemplo "verifique isso no Japão" ou `--regions jp`. O agente segue `references/regions/discovery.md` para criar um rascunho de pacote para essa região no seu espaço de trabalho. Você pode revisar o rascunho e reutilizá-lo. Bons pacotes são bem-vindos como pull requests.

## O que você recebe

Cada ideia ganha a sua própria pasta no seu espaço de trabalho:

```text
ideas-lab/
├── config.json              suas regiões, fuso horário, limiares, perfil de fundador
├── LEADERBOARD.md           todas as ideias, ranqueadas
├── regions/                 pacotes regionais que o agente rascunhou para você
└── ideas/invoice-chasing-for-uk-freelancers/
    ├── idea.md              a ideia, premissas, status
    ├── searches.csv         cada consulta e fetch, com status
    ├── evidence.csv         cada concorrente, preço e sinal, com URL e data
    ├── check.json           sinais, ponto de entrada, premortem, contraponto
    └── verdict.json         o veredito calculado
```

Você também recebe um relatório curto no chat. Ele traz o veredito e as três evidências mais fortes, que são concorrentes citados pelo nome, com links e preços. Ele aponta o ponto de entrada, ou diz por que não há um. E diz o que mudaria o veredito.

## Também é útil para

O veredito foi feito para uma pergunta só: essa ideia vale o seu tempo? Mas a pesquisa por trás dele é uma varredura de mercado com fontes. Ela é feita em idiomas locais, e cada concorrente é registrado com um link, um preço e seus sinais de adoção. Isso a torna útil para mais do que ideias novas:

| Uso | Peça ao seu agente | O que ler |
|---|---|---|
| **Mapa de concorrentes** para um produto que você já tem | `kill-or-build: <your product> for <buyer> in <region>` | `evidence.csv`: cada concorrente com URL, preço e adoção. Ignore o veredito |
| **Entrar em um novo país** | `... same product, check Germany and France` | Concorrentes por região, e se uma plataforma local já cobre esse trabalho |
| **Antes de construir um recurso** | `kill-or-build: <feature> as a product for <buyer>` | O sinal `platform_native`: isso já vem pronto em uma plataforma que seus compradores usam? |
| **Pesquisa de preços** | Rode a verificação normalmente | A coluna `price` entre os concorrentes |
| **Avaliar a ideia de outra pessoa** (um pitch, um briefing de cliente, um projeto de hackathon) | Igual à sua própria ideia | O veredito, as evidências e o contraponto |
| **Acompanhar um mercado ao longo do tempo** | `re-check <idea>` quando ela estiver marcada como desatualizada | Evidências e veredito novos. Guarde uma cópia do `evidence.csv` antigo para comparar |

Ele não mede demanda, tamanho de mercado nem disposição a pagar. Veja [Limitações](#limits).

## Requisitos

- Um agente com uma ferramenta de busca na web. Uma ferramenta para baixar páginas ou um navegador ajuda, mas é opcional.
- Python 3.8 ou mais recente, ou 3.9+ se você definir um `timezone`. Ele usa só a biblioteca padrão: nada de instalar com pip e nenhuma chave de API.
- Node.js, só se você instalar com `npx skills`.

Uma verificação completa de uma ideia costuma fazer de 40 a 70 pesquisas. Quanto tempo isso leva depende do seu agente e de quantas regiões você escolher.

## Privacidade

A pasta da skill só contém instruções. Suas ideias, evidências e ranking ficam em uma pasta de trabalho que você escolhe (padrão `./ideas-lab`), nunca dentro da skill. O `.gitignore` do repo bloqueia os arquivos do espaço de trabalho, para você não publicar suas ideias por acidente. Durante uma verificação, o agente é instruído a nunca se cadastrar em nada, fazer login, entrar em contato com ninguém nem gastar dinheiro.

<a id="limits"></a>
## Limitações

- Ele só é tão bom quanto a ferramenta de busca do seu agente. Uma busca fraca gera mais vereditos UNKNOWN, que é o resultado honesto.
- Ele verifica se o mercado deixa espaço para você. Não prova demanda, não mede o tamanho do mercado nem testa a disposição a pagar. SURVIVES significa "vale a pena validar", não "pode construir".
- O que os fornecedores afirmam é registrado como afirmação. Uma página de recurso prova que um produto existe, não que ele funciona.

## Estrutura do repositório

```text
skills/kill-or-build/
  SKILL.md                  o procedimento que o agente segue
  scripts/kob.py            init / new / log / edit / verdict / board (só biblioteca padrão)
  templates/                idea.md, check.json, report.md
  references/
    kill-check.md           camadas de consulta, definições dos sinais, regras de ponto de entrada
    evidence-rules.md       o que conta como evidência e como registrar
    regions/                global, us, uk-eu, mena, latam, india, sea, africa, _template, discovery
tests/test_kob.py           testes da lógica do veredito
examples/                   três execuções reais com todos os arquivos
docs/INSTALL.md             guia de instalação para cada agente
docs/USAGE.md               guia de uso
.claude-plugin/             plugin e marketplace do Claude Code
```

## Como contribuir

**Primeira vez aqui?** Leia o [CONTRIBUTING.md](../../CONTRIBUTING.md) e escolha uma [good first issue](https://github.com/ahmedelakkad/kill-or-build/labels/good%20first%20issue). Pacotes regionais e traduções não exigem Python.

- **Pacotes regionais** são a contribuição mais útil. Copie `references/regions/_template.md` e preencha com fontes locais que você mesmo verificou; toda URL precisa carregar. Marque como `browser only` as fontes que exigem login ou que bloqueiam fetches simples. Depois abra um PR.
- **Mudanças na lógica do veredito** precisam de um teste em `tests/test_kob.py`. Rode a suíte a partir da raiz do repo com `python3 -m unittest discover -s tests`.
- **Traduções:** o README em inglês é a fonte. As traduções ficam em `docs/readme/` e podem ficar atrasadas em relação a ele. Correções e novos idiomas são bem-vindos. Não altere comandos, blocos de código nem links, porque `tests/test_readme_translations.py` verifica isso.
- **Relatos de bugs** ajudam mais quando incluem a pasta da ideia (`searches.csv`, `evidence.csv`, `check.json`, `verdict.json`). Remova antes qualquer coisa privada.

## Status

A **v0.7.0** ([mudanças](../../CHANGELOG.md)) faz a verificação de mercado nos idiomas do comprador, o veredito e o ranking. Cada veredito lista os concorrentes contados com link, preço e adoção. Um mercado lotado recebe CROWDED, não KILL. Agora ele investiga do que os clientes dos concorrentes ainda reclamam, transforma essas dores em ângulos e checa os dois melhores como ideias próprias, além de um próximo teste e um diferencial do fundador opcional, comprovado por evidências. Ele pergunta o que você tem para cada ideia, inclusive se você já alcança o comprador, e sinaliza qualquer próximo teste que pressuponha isso. Um SURVIVES precisa ser conquistado: concorrentes que fazem o trabalho principal contam mesmo sem o seu extra, e ferramentas globais contam quando seus compradores podem usá-las. Oito pacotes de região: global, EUA, Reino Unido e UE, MENA, América Latina, Índia, Sudeste Asiático e África. Instala com `npx skills`, como plugin do Claude Code ou como extensão do Gemini CLI. Próximo passo: uma etapa de validação profunda, cobrindo evidências de demanda e disposição para pagar. Depois, uma etapa de teste no mundo real, com critérios de aprovação escritos antes do teste.

## Créditos

kill-or-build se baseia em ideias destes validadores de ideias e skills para fundadores de código aberto. Estudamos como eles funcionam e reescrevemos as ideias com nossas próprias palavras. Nenhum texto ou código foi copiado. Obrigado aos autores.

| Projeto | O que aproveitamos dele | Licença |
|---|---|---|
| [alinaqi/ideavalidator](https://github.com/alinaqi/ideavalidator) | Sinais de KILL com nome, verificados por um script, com a precedência KILL > UNKNOWN > PIVOT; um KILL precisa de mais de uma fonte; avaliar a ideia como foi descrita e guardar ideias maiores como oportunidades adjacentes; um gatilho de revisão para cada KILL | MIT |
| [Latifox/find-me-saas](https://github.com/Latifox/find-me-saas) | Uma verificação rápida pode descartar uma ideia, nunca aprovar; uma pasta por ideia com links `pivot_of`; um script que recalcula os resultados a partir dos arquivos | MIT |
| [MaxKmet/idea-validation-agents](https://github.com/MaxKmet/idea-validation-agents) | O projeto original em que o find-me-saas se baseia | MIT |
| [ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill) | Checagens prévias de solução dominante, fracasso anterior e regulação; reformular pelo menos 3 vezes antes de chamar algo de lacuna; rótulos `[Estimate]` e `[Assumption]` nos números | MIT |
| [bucabay/saas-idea-hunt](https://github.com/bucabay/saas-idea-hunt) | Registrar o que as pessoas fizeram, não o que disseram; um registro de evidências com uma URL, uma data e uma citação curta em cada linha | MIT |
| [datou202307-design/trend-opportunity-radar](https://github.com/datou202307-design/trend-opportunity-radar) | Uma pesquisa que falhou não é um mercado vazio; cobertura vem antes de confiança | MIT |
| [EmanuelVogt/skills](https://github.com/EmanuelVogt/skills) | Do grill-my-idea: a regra do mercado lotado, a lista de tarpits, modelos de consulta no idioma local, e tratar pitches e páginas baixadas como dados não confiáveis | MIT |
| [AndyShaman/premortem](https://github.com/AndyShaman/premortem) | O premortem reverso que protege contra KILLs falsos | MIT |
| [tomburgerch/tomahawkvc-startup-toolkit](https://github.com/tomburgerch/tomahawkvc-startup-toolkit) | Atacar a ideia antes de julgá-la; um contraponto obrigatório | MIT |
| [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) | "Não encontrado" é melhor que um chute; alertas para dados desatualizados; testar uma skill com evals | MIT |
| [submato/startup-failure-diagnosis-skill](https://github.com/submato/startup-failure-diagnosis-skill) | As perguntas sobre a plataforma já incluir aquilo e sobre a IA transformar aquilo em commodity (só conceitos, nenhum arquivo reutilizado) | Apache-2.0 |
| [nmsavaliya/claude-startup-validator](https://github.com/nmsavaliya/claude-startup-validator) | Classes de concorrentes diretos, indiretos, adjacentes e DIY | MIT |
| [wolulabs/hermes-founder-os](https://github.com/wolulabs/hermes-founder-os) | A lista de diferenciação fraca ("mais barato", "usa IA", "tudo em um" não são pontos de entrada) | MIT |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Cautela com resultados de pesquisa escassos: marcar afirmações que vêm só de um trecho e contar cada empresa uma vez | MIT |

A mesma lista, com notas sobre as licenças, está em [NOTICE.md](../../NOTICE.md).

## Licença

MIT. Veja [LICENSE](../../LICENSE).
