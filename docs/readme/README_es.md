<!-- Translated from README.md. The English README is the source of truth. -->
<div align="center">

<img src="../assets/logo.svg" alt="Logo de kill-or-build: una cruz roja para kill y una marca verde para build" width="140">

# kill-or-build

**¿Tu idea de negocio merece tu tiempo? Descúbrelo antes de construirla.**

Tu agente de IA investiga el mercado como alguien local: cada competidor con enlace y precio, las plataformas que ya lo hacen,<br />
las normas que podrían bloquearlo y los huecos que nadie cubre. Luego un script, no la IA, decide: seguir adelante, pivotar hacia un hueco, investigar más o abandonar.

[![Estrellas en GitHub](https://img.shields.io/github/stars/ahmedelakkad/kill-or-build?style=flat-square&logo=github)](https://github.com/ahmedelakkad/kill-or-build/stargazers)
[![Tests](https://img.shields.io/github/actions/workflow/status/ahmedelakkad/kill-or-build/tests.yml?branch=main&style=flat-square&label=tests)](https://github.com/ahmedelakkad/kill-or-build/actions/workflows/tests.yml)
[![Licencia MIT](https://img.shields.io/badge/license-MIT-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white)](../../docs/INSTALL.md#before-you-start)
[![skills.sh](https://img.shields.io/badge/skills.sh-listed-6e40c9?style=flat-square)](https://skills.sh/ahmedelakkad/kill-or-build/kill-or-build)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-30a46c?style=flat-square)](../../CONTRIBUTING.md)

<sub>[English](../../README.md) · [简体中文](README_zh.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · **Español** · [Português (Brasil)](README_pt-BR.md) · [Français](README_fr.md) · [Deutsch](README_de.md) · [Русский](README_ru.md) · [Türkçe](README_tr.md) · [العربية](README_ar.md) · [Bahasa Indonesia](README_id.md) · [हिन्दी](README_hi.md)</sub>

<a href="../../docs/INSTALL.md"><img alt="Empezar" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="../../docs/USAGE.md"><img alt="Guía de uso" src="https://img.shields.io/badge/Usage%20guide-30A46C?style=for-the-badge" height="40"></a>

<img src="../../docs/assets/demo.gif" alt="kill-or-build demo" width="820">

</div>

kill-or-build es un skill para agentes que hace el estudio de mercado antes de que te comprometas con una idea. Tu agente busca como lo hacen los compradores locales, en sus idiomas, y registra cada competidor con un enlace, un precio y señales de adopción. Comprueba si una plataforma que el comprador ya usa tiene la función, si un solo actor domina el mercado, si alguna norma lo impide y dónde están los huecos sin cubrir. Después, un pequeño script de Python convierte esas evidencias en un veredicto, así que la respuesta no depende del humor de la IA. Todas las ideas acaban en una misma clasificación, para que puedas comparar varias a la vez.

Úsalo para evaluar una idea nueva, comparar una lista de ideas, mapear la competencia de un producto que ya tienes, encontrar un hueco en un mercado concurrido o estudiar un país antes de expandirte a él. Hay más usos en "También sirve para", más abajo.

Las ideas solo se descartan con evidencias sólidas. Tener competidores nunca basta: un mercado concurrido recibe CROWDED (la gente paga por esto, necesitas una ventaja o un ángulo mejor). Después investiga de qué se siguen quejando los clientes de los rivales, convierte esos problemas en ángulos nuevos, comprueba los más fuertes como ideas propias e indica una prueba barata que hacer antes de construir. Un mercado concurrido con un hueco respaldado por evidencias recibe PIVOT.

Funciona con Hermes Agent, Claude Code, Codex, OpenCode, Gemini CLI, Cursor, GitHub Copilot y cualquier otro agente que pueda leer un `SKILL.md`, buscar en la web y ejecutar Python.

```bash
npx skills add ahmedelakkad/kill-or-build
```

En Claude Code también puedes instalarlo como plugin:

```text
/plugin install kill-or-build --marketplace ahmedelakkad/kill-or-build
```

Después, pídele a tu agente:

```text
kill-or-build: reclamación de facturas impagadas para freelancers del Reino Unido
```

¿Eres nuevo? La [guía de instalación](../../docs/INSTALL.md) cubre todos los agentes compatibles, y la [guía de uso](../../docs/USAGE.md) explica cómo leer los resultados.

---

## ¿Por qué otro validador de ideas?

La mayoría de los validadores de ideas le piden a un LLM que puntúe tu idea sobre 10. Esas puntuaciones se inflan: casi todo sale con un 7 o un 8, y la competencia se diluye en la media. kill-or-build funciona al revés. Intenta matar la idea, y la idea solo sobrevive si la búsqueda no consigue matarla.

| Validador típico | kill-or-build |
|---|---|
| Un LLM da una puntuación sobre 10 | Sin puntuación. Un script calcula el veredicto a partir de las evidencias registradas |
| "Hay algunos competidores" | Cuenta los rivales activos que hacen el mismo trabajo para el mismo comprador, uno por empresa |
| Busca en inglés | Busca en los idiomas del comprador y en marketplaces locales, tiendas de apps, portales de empleo y noticias de financiación |
| Una búsqueda fallida se lee como "sin competidores" | Una búsqueda fallida o bloqueada cuenta como desconocida, nunca como un mercado vacío |
| Concurrido significa muerto | Concurrido significa CROWDED: la demanda está probada, y muestra dónde hay espacio. Encuentra de qué se siguen quejando los clientes, comprueba los ángulos que salen de ahí e indica la prueba barata que lo decide. Un segmento desatendido respaldado por evidencias significa PIVOT |
| Te da la razón | Cada KILL necesita una premortem inversa y el argumento más fuerte en su contra |
| Adivina quién eres | Pregunta qué tienes tú o tu empresa de verdad y nunca lo supone. Una ventaja demostrada (clientes, suministro, audiencia) sube la idea en la clasificación sin torcer el veredicto |

## Cómo funciona

```text
tu idea
   │
   ▼
1. Entrada     hasta 5 preguntas rápidas: quién paga, qué trabajo, qué regiones, qué tienes
   │
   ▼
2. Búsqueda    base global + packs regionales, en los idiomas de cada región
   │           capas: competidores, alternativas, apaños, plataformas,
   │                  marketplaces, financiación, fracasos, regulación
   ▼
3. Registro    evidence.csv  (cada rival, precio, señal de adopción, con URL)
   │           searches.csv  (cada consulta y descarga, fallos incluidos)
   ▼
4. Juicio      check.json: señales de KILL que citan ids de evidencia, cuña,
   │           ventaja del fundador, siguiente prueba, premortem, argumento en contra
   │           concurrido: problemas que los clientes aún tienen → 3 a 5 ángulos
   │                       → los 2 mejores, comprobados como ideas propias
   ▼
5. Cálculo     kob.py verdict  →  KILL / PIVOT / CROWDED / UNKNOWN / SURVIVES
   │
   ▼
6. Ranking     kob.py board    →  LEADERBOARD.md
```

El agente busca y lee. El script juzga, así que nadie puede maquillar el veredicto a base de argumentos.

## Veredictos

| Veredicto | Significado | Qué hacer después |
|---|---|---|
| **KILL** | Se confirma con fuentes un bloqueo duro: una plataforma que usa el comprador ya lo ofrece, un actor domina el trabajo, una norma que no puedes superar, o es mano de obra y no un producto | Archívala y anota qué te haría volver a mirarla |
| **PIVOT** | Concurrido o dominado, pero hay evidencias de que un segmento está desatendido | Haz la siguiente prueba y luego comprueba la idea más acotada |
| **CROWDED** | Suficientes rivales activos con clientes reales. Los compradores ya pagan por esto, así que hay mercado, pero no se encontró ningún segmento desatendido | No está muerta. Mira primero los problemas y los ángulos: cada ángulo trae su propio veredicto. Luego haz la siguiente prueba para ver si tu ventaja o tu ángulo es real. Construye solo si la supera |
| **UNKNOWN** | Algo que decide el veredicto no se encuentra en internet y aún no se lo has dicho. No es un aprobado | Responde las preguntas que te hace. La investigación que puede hacer por sí mismo nunca acaba aquí |
| **SURVIVES** | Cobertura de búsqueda completa y nada la ha matado | Validación más profunda y conversaciones con compradores. No es un "adelante" |
| **INCOMPLETE** | Faltan los archivos de evidencias o tienen un formato incorrecto | El agente los corrige y vuelve a calcular el veredicto |

Mira tres ejecuciones reales, con todos los archivos que escribió el agente, en [examples](../../examples/README.md): las tres son CROWDED, cada una con los problemas que sus clientes aún tienen y dos ángulos comprobados como ideas propias.

### Señales de KILL

| Señal dura | Se confirma cuando |
|---|---|
| `platform_native` (mata) | Una plataforma por la que el comprador ya paga ofrece esto como función disponible para todos. Basta con una página oficial |
| `saturated` (da CROWDED, nunca mata) | 5 o más rivales directos activos venden al mismo comprador, y al menos uno muestra adopción real. Lo calcula el script |
| `dominant_incumbent` (mata) | Un actor domina claramente este trabajo para este comprador. Hacen falta 2 fuentes en dominios distintos |
| `done_for_you_labour` (mata) | Los ingresos crecen con las horas del fundador, no con el software |
| `regulatory_blocker` (mata) | Necesita una licencia o se enfrenta a una prohibición que el fundador no puede superar de forma realista |

Las señales suaves aparecen en la clasificación como avisos, pero nunca matan: `tarpit`, `precedent_failure`, `platform_dependency`, `ai_commodity` y `unreachable_buyer`.

Puedes cambiar los umbrales para cada espacio de trabajo. Consulta [Configuración](../../docs/USAGE.md#configuration).

## Regiones

Siempre se ejecuta una base global. Los packs regionales añaden idiomas locales, formas de buscar, plataformas, marketplaces, portales de licitaciones, portales de empleo y fuentes de financiación.

| Pack | Cubre | Idiomas |
|---|---|---|
| `global` | Siempre activo | en |
| `us` | Estados Unidos | en |
| `uk-eu` | Reino Unido, Alemania, Francia, España, Italia, Países Bajos, Irlanda, Suecia, Polonia | en, de, fr, es |
| `mena` | Países del Golfo (CCG), Egipto, Jordania | en, ar |
| `latam` | Brasil, México, Argentina, Colombia, Chile, Perú | pt, es, en |
| `india` | India | en, hi, hi-latn |
| `sea` | Indonesia, Filipinas, Vietnam, Tailandia, Malasia | en, id, vi, th, ms, tl |
| `africa` | Nigeria, Kenia, Sudáfrica | en, sw |

¿Necesitas otra región? Solo pídelo, por ejemplo "comprueba esto en Japón" o `--regions jp`. El agente sigue `references/regions/discovery.md` para redactar un borrador de pack para esa región en tu espacio de trabajo. Puedes revisar el borrador y reutilizarlo. Los buenos packs son bienvenidos como pull requests.

## Qué obtienes

Cada idea tiene su propia carpeta en tu espacio de trabajo:

```text
ideas-lab/
├── config.json              tus regiones, zona horaria, umbrales, perfil de fundador
├── LEADERBOARD.md           todas las ideas, ordenadas
├── regions/                 packs regionales que el agente redactó para ti
└── ideas/invoice-chasing-for-uk-freelancers/
    ├── idea.md              la idea, supuestos, estado
    ├── searches.csv         cada consulta y descarga, con su estado
    ├── evidence.csv         cada rival, precio y señal, con URL y fecha
    ├── check.json           señales, cuña, premortem, argumento en contra
    └── verdict.json         el veredicto calculado
```

También recibes un informe breve en el chat. Da el veredicto y las tres evidencias más fuertes, que son rivales con nombre, con enlaces y precios. Nombra la cuña, o explica por qué no la hay. Y dice qué cambiaría el veredicto.

## También sirve para

El veredicto está pensado para una sola pregunta: ¿esta idea merece tu tiempo? Pero la investigación que hay debajo es un análisis de mercado con fuentes. Se hace en idiomas locales, y cada rival queda registrado con un enlace, un precio y sus señales de adopción. Eso lo hace útil para algo más que ideas nuevas:

| Uso | Qué pedirle a tu agente | Qué leer |
|---|---|---|
| **Mapa de competidores** para un producto que ya tienes | `kill-or-build: <your product> for <buyer> in <region>` | `evidence.csv`: cada rival con URL, precio y adopción. Ignora el veredicto |
| **Entrar en un país nuevo** | `... same product, check Germany and France` | Rivales por región, y si una plataforma local ya cubre ese trabajo |
| **Antes de construir una función** | `kill-or-build: <feature> as a product for <buyer>` | La señal `platform_native`: ¿ya viene incluida en una plataforma que usan tus compradores? |
| **Investigación de precios** | Haz la comprobación como siempre | La columna `price` de todos los rivales |
| **Evaluar la idea de otra persona** (un pitch, el brief de un cliente, un proyecto de hackathon) | Igual que con tu propia idea | El veredicto, las evidencias y el argumento en contra |
| **Seguir un mercado a lo largo del tiempo** | `re-check <idea>` cuando esté marcada como obsoleta | Evidencias y veredicto nuevos. Guarda una copia del `evidence.csv` antiguo para comparar |

No mide la demanda, el tamaño del mercado ni la disposición a pagar. Consulta [Límites](#limits).

## Requisitos

- Un agente con una herramienta de búsqueda web. Una herramienta para descargar páginas o un navegador ayuda, pero es opcional.
- Python 3.8 o superior, o 3.9+ si configuras un `timezone`. Solo usa la biblioteca estándar: sin instalaciones con pip y sin claves de API.
- Node.js, solo si instalas con `npx skills`.

Una comprobación completa de una idea suele hacer entre 40 y 70 búsquedas. Cuánto tarda depende de tu agente y de cuántas regiones elijas.

## Privacidad

La carpeta del skill solo contiene instrucciones. Tus ideas, evidencias y clasificación viven en una carpeta de trabajo que eliges tú (por defecto `./ideas-lab`), nunca dentro del skill. El `.gitignore` del repo bloquea los archivos del espacio de trabajo, para que no publiques tus ideas por accidente. Durante una comprobación, el agente tiene instrucciones de no registrarse nunca en nada, no iniciar sesión, no contactar con nadie y no gastar dinero.

<a id="limits"></a>
## Límites

- Solo es tan bueno como la herramienta de búsqueda de tu agente. Una búsqueda débil da más veredictos UNKNOWN, que es el resultado honesto.
- Comprueba si el mercado te deja espacio. No demuestra la demanda, no mide el tamaño del mercado ni prueba la disposición a pagar. SURVIVES significa "vale la pena validarla", no "constrúyela".
- Lo que dicen los proveedores se registra como afirmaciones. Una página de funciones demuestra que un producto existe, no que funcione.

## Estructura del repositorio

```text
skills/kill-or-build/
  SKILL.md                  el procedimiento que sigue el agente
  scripts/kob.py            init / new / log / edit / verdict / board (solo biblioteca estándar)
  templates/                idea.md, check.json, report.md
  references/
    kill-check.md           capas de consultas, definiciones de señales, reglas de cuña
    evidence-rules.md       qué cuenta como evidencia y cómo registrarla
    regions/                global, us, uk-eu, mena, latam, india, sea, africa, _template, discovery
tests/test_kob.py           tests de la lógica del veredicto
examples/                   tres ejecuciones reales con todos sus archivos
docs/INSTALL.md             guía de instalación para cada agente
docs/USAGE.md               guía de uso
.claude-plugin/             plugin y marketplace de Claude Code
```

## Contribuir

**¿Eres nuevo?** Lee [CONTRIBUTING.md](../../CONTRIBUTING.md) y elige un [good first issue](https://github.com/ahmedelakkad/kill-or-build/labels/good%20first%20issue). Los packs regionales y las traducciones no requieren Python.

- **Los packs regionales** son la contribución más útil. Copia `references/regions/_template.md` y rellénalo con fuentes locales que hayas comprobado tú mismo; cada URL debe cargar. Marca como `browser only` las fuentes que piden iniciar sesión o que bloquean las descargas simples. Después abre un PR.
- **Los cambios en la lógica del veredicto** necesitan un test en `tests/test_kob.py`. Ejecuta la suite desde la raíz del repo con `python3 -m unittest discover -s tests`.
- **Traducciones:** el README en inglés es la fuente. Las traducciones están en `docs/readme/` y pueden quedarse atrás. Se agradecen correcciones e idiomas nuevos. No cambies los comandos, los bloques de código ni los enlaces, porque `tests/test_readme_translations.py` los comprueba.
- **Los informes de errores** ayudan más cuando incluyen la carpeta de la idea (`searches.csv`, `evidence.csv`, `check.json`, `verdict.json`). Quita antes todo lo privado.

## Estado

La **v0.7.0** ([cambios](../../CHANGELOG.md)) hace la comprobación del mercado en los idiomas del comprador, el veredicto y la clasificación. Cada veredicto lista los rivales contados con enlace, precio y adopción. Un mercado concurrido es CROWDED, no KILL. Ahora investiga de qué se siguen quejando los clientes de los rivales, convierte esos problemas en ángulos y comprueba los dos mejores como ideas propias, además de una siguiente prueba y una ventaja opcional del fundador respaldada por evidencias. Te pregunta qué tienes para cada idea, incluido si ya llegas al comprador, y señala cualquier siguiente prueba que lo dé por hecho. Un SURVIVES hay que ganárselo: los rivales que hacen el trabajo principal cuentan aunque no tengan tu extra, y las herramientas globales cuentan cuando tus compradores pueden usarlas. Ocho paquetes de región: global, EE. UU., Reino Unido y UE, MENA, América Latina, India, el Sudeste Asiático y África. Se instala con `npx skills`, como plugin de Claude Code o como extensión de Gemini CLI. Lo siguiente: una fase de validación profunda que cubre la evidencia de demanda y la disposición a pagar. Después, una fase de prueba en el mundo real, con criterios de éxito escritos antes de la prueba.

## Créditos

kill-or-build se apoya en ideas de estos validadores de ideas y skills para fundadores de código abierto. Estudiamos cómo funcionan y reescribimos las ideas con nuestras propias palabras. No se copió ningún texto ni código. Gracias a sus autores.

| Proyecto | Qué tomamos de él | Licencia |
|---|---|---|
| [alinaqi/ideavalidator](https://github.com/alinaqi/ideavalidator) | Señales de KILL con nombre comprobadas por un script, con la precedencia KILL > UNKNOWN > PIVOT; un KILL necesita más de una fuente; puntuar la idea tal como se plantea y aparcar las ideas más grandes como oportunidades adyacentes; un disparador para revisar cada KILL | MIT |
| [Latifox/find-me-saas](https://github.com/Latifox/find-me-saas) | Una comprobación rápida puede descartar una idea, nunca aprobarla; una carpeta por idea con enlaces `pivot_of`; un script que recalcula los resultados a partir de los archivos | MIT |
| [MaxKmet/idea-validation-agents](https://github.com/MaxKmet/idea-validation-agents) | El proyecto original en el que se basa find-me-saas | MIT |
| [ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill) | Comprobaciones previas de una solución dominante, un fracaso anterior y la regulación; reformular al menos 3 veces antes de llamar hueco a algo; etiquetas `[Estimate]` y `[Assumption]` en las cifras | MIT |
| [bucabay/saas-idea-hunt](https://github.com/bucabay/saas-idea-hunt) | Registrar lo que la gente hizo, no lo que dijo; un registro de evidencias con una URL, una fecha y una cita breve en cada fila | MIT |
| [datou202307-design/trend-opportunity-radar](https://github.com/datou202307-design/trend-opportunity-radar) | Una búsqueda fallida no es un mercado vacío; la cobertura va antes que la confianza | MIT |
| [EmanuelVogt/skills](https://github.com/EmanuelVogt/skills) | De grill-my-idea: la regla del mercado concurrido, la lista de tarpits, plantillas de consultas en el idioma local, y tratar los pitches y las páginas descargadas como datos no fiables | MIT |
| [AndyShaman/premortem](https://github.com/AndyShaman/premortem) | La premortem inversa que protege contra los falsos KILL | MIT |
| [tomburgerch/tomahawkvc-startup-toolkit](https://github.com/tomburgerch/tomahawkvc-startup-toolkit) | Atacar la idea antes de juzgarla; un argumento en contra obligatorio | MIT |
| [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) | "No encontrado" es mejor que una suposición; avisos sobre datos obsoletos; probar un skill con evals | MIT |
| [submato/startup-failure-diagnosis-skill](https://github.com/submato/startup-failure-diagnosis-skill) | Las preguntas sobre si una plataforma ya lo incluye y si la IA lo convierte en commodity (solo conceptos, sin reutilizar archivos) | Apache-2.0 |
| [nmsavaliya/claude-startup-validator](https://github.com/nmsavaliya/claude-startup-validator) | Clases de competidores directos, indirectos, adyacentes y DIY | MIT |
| [wolulabs/hermes-founder-os](https://github.com/wolulabs/hermes-founder-os) | La lista de diferenciación débil ("más barato", "usa IA", "todo en uno" no son cuñas) | MIT |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Cautela con resultados de búsqueda escasos: marcar las afirmaciones que solo salen de un fragmento y contar cada empresa una sola vez | MIT |

La misma lista, con notas sobre las licencias, está en [NOTICE.md](../../NOTICE.md).

## Licencia

MIT. Consulta [LICENSE](../../LICENSE).
