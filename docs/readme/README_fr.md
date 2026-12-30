<!-- Translated from README.md. The English README is the source of truth. -->
<div align="center">

<img src="../assets/logo.svg" alt="Logo de kill-or-build : une croix rouge pour kill et une coche verte pour build" width="140">

# kill-or-build

**Votre idée de business vaut-elle votre temps ? Sachez-le avant de la construire.**

Votre agent IA étudie le marché comme quelqu'un du pays : chaque concurrent avec un lien et un prix, les plateformes qui le font déjà,<br />
les règles qui pourraient le bloquer et les créneaux que personne ne sert. Puis un script, pas l'IA, tranche : continuer, pivoter vers un créneau, creuser ou abandonner.

[![Étoiles GitHub](https://img.shields.io/github/stars/ahmedelakkad/kill-or-build?style=flat-square&logo=github)](https://github.com/ahmedelakkad/kill-or-build/stargazers)
[![Tests](https://img.shields.io/github/actions/workflow/status/ahmedelakkad/kill-or-build/tests.yml?branch=main&style=flat-square&label=tests)](https://github.com/ahmedelakkad/kill-or-build/actions/workflows/tests.yml)
[![Licence MIT](https://img.shields.io/badge/license-MIT-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white)](../../docs/INSTALL.md#before-you-start)
[![skills.sh](https://img.shields.io/badge/skills.sh-listed-6e40c9?style=flat-square)](https://skills.sh/ahmedelakkad/kill-or-build/kill-or-build)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-30a46c?style=flat-square)](../../CONTRIBUTING.md)

<sub>[English](../../README.md) · [简体中文](README_zh.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · **Français** · [Deutsch](README_de.md) · [Русский](README_ru.md) · [Türkçe](README_tr.md) · [العربية](README_ar.md) · [Bahasa Indonesia](README_id.md) · [हिन्दी](README_hi.md)</sub>

<a href="../../docs/INSTALL.md"><img alt="Démarrer" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="../../docs/USAGE.md"><img alt="Guide d'utilisation" src="https://img.shields.io/badge/Usage%20guide-30A46C?style=for-the-badge" height="40"></a>

<img src="../../docs/assets/demo.gif" alt="kill-or-build demo" width="820">

</div>

kill-or-build est un skill pour agents qui fait l'étude de marché avant que vous vous lanciez sur une idée. Votre agent cherche comme le font les acheteurs locaux, dans leurs langues, et note chaque concurrent avec un lien, un prix et des signes d'adoption. Il vérifie si une plateforme que l'acheteur utilise déjà propose la fonction, si un seul acteur domine le marché, si des règles l'empêchent et où se trouvent les créneaux non servis. Ensuite, un petit script Python transforme ces preuves en verdict, pour que la réponse ne dépende pas de l'humeur de l'IA. Chaque idée arrive dans un même classement, ce qui permet d'en comparer plusieurs à la fois.

Servez-vous-en pour évaluer une nouvelle idée, comparer une liste d'idées, cartographier les concurrents d'un produit que vous gérez déjà, trouver un créneau dans un marché encombré ou étudier un pays avant de vous y développer. D'autres usages sont dans « Utile aussi pour » plus bas.

Une idée n'est éliminée que sur des preuves solides. Avoir des concurrents ne suffit jamais : un marché encombré obtient CROWDED (les gens paient pour ça, il vous faut un avantage ou une meilleure piste). Il cherche ensuite ce dont les clients des concurrents se plaignent encore, transforme ces problèmes en nouvelles pistes, vérifie les plus solides comme des idées à part entière et indique un test peu coûteux à faire avant de construire. Un marché encombré avec un créneau prouvé obtient PIVOT.

Il fonctionne avec Hermes Agent, Claude Code, Codex, OpenCode, Gemini CLI, Cursor, GitHub Copilot et tout autre agent capable de lire un `SKILL.md`, de chercher sur le web et d'exécuter du Python.

```bash
npx skills add ahmedelakkad/kill-or-build
```

Dans Claude Code, vous pouvez aussi l'installer comme plugin :

```text
/plugin install kill-or-build --marketplace ahmedelakkad/kill-or-build
```

Ensuite, demandez à votre agent :

```text
kill-or-build: relance des factures impayées pour les freelances au Royaume-Uni
```

Vous découvrez le projet ? Le [guide d'installation](../../docs/INSTALL.md) couvre tous les agents pris en charge, et le [guide d'utilisation](../../docs/USAGE.md) explique comment lire les résultats.

---

## Pourquoi encore un validateur d'idées ?

La plupart des validateurs d'idées demandent à un LLM de noter votre idée sur 10. Ces notes sont gonflées : presque tout sort à 7 ou 8, et la concurrence se perd dans la moyenne. kill-or-build fait l'inverse. Il essaie de tuer l'idée, et l'idée ne survit que si la recherche n'arrive pas à la tuer.

| Validateur classique | kill-or-build |
|---|---|
| Un LLM donne une note sur 10 | Pas de note. Un script calcule le verdict à partir des preuves enregistrées |
| « Il y a quelques concurrents » | Compte les concurrents actifs qui font le même travail pour le même acheteur, un par entreprise |
| Cherche en anglais | Cherche dans les langues de l'acheteur et sur les marketplaces locales, les app stores, les sites d'emploi et l'actualité des levées de fonds |
| Une recherche ratée se lit comme « pas de concurrents » | Une recherche ratée ou bloquée compte comme inconnue, jamais comme un marché vide |
| Encombré veut dire mort | Encombré veut dire CROWDED : la demande est prouvée, et il montre où il reste de la place. Il trouve ce dont les clients se plaignent encore, vérifie les pistes qui en sortent et indique le test peu coûteux qui tranche. Un segment non servi preuves à l'appui veut dire PIVOT |
| Vous donne raison | Chaque KILL exige un premortem inversé et le meilleur argument contre lui |
| Devine qui vous êtes | Demande ce que vous ou votre entreprise avez vraiment, et ne le suppose jamais. Un avantage prouvé (clients, approvisionnement, audience) fait monter l'idée au classement sans plier le verdict |

## Comment ça marche

```text
votre idée
   │
   ▼
1. Cadrage     jusqu'à 5 questions rapides : qui paie, quel travail, quelles régions, ce que vous avez
   │
   ▼
2. Recherche   base globale + packs régionaux, dans les langues de chaque région
   │           couches : concurrents, alternatives, bricolages, plateformes,
   │                     marketplaces, financement, échecs, réglementation
   ▼
3. Collecte    evidence.csv  (chaque concurrent, prix, signal d'adoption, avec URL)
   │           searches.csv  (chaque requête et fetch, échecs compris)
   ▼
4. Jugement    check.json : signaux KILL citant des ids de preuves, angle d'attaque,
   │           avantage du fondateur, prochain test, premortem, avis contraire
   │           encombré : problèmes que les clients ont encore → 3 à 5 pistes
   │                      → les 2 meilleures vérifiées comme idées à part entière
   ▼
5. Calcul      kob.py verdict  →  KILL / PIVOT / CROWDED / UNKNOWN / SURVIVES
   │
   ▼
6. Classement  kob.py board    →  LEADERBOARD.md
```

L'agent cherche et lit. Le script juge, donc personne ne peut gonfler le verdict à force d'arguments.

## Verdicts

| Verdict | Signification | Que faire ensuite |
|---|---|---|
| **KILL** | Un blocage fort est confirmé par des sources : une plateforme utilisée par l'acheteur le propose, un acteur domine ce travail, une règle que vous ne pouvez pas contourner, ou c'est de la main-d'œuvre, pas un produit | Archivez l'idée et notez ce qui vous ferait la réexaminer |
| **PIVOT** | Encombré ou dominé, mais des preuves montrent qu'un segment n'est pas servi | Faites le prochain test, puis vérifiez l'idée resserrée |
| **CROWDED** | Assez de concurrents actifs avec de vrais clients. Les acheteurs paient déjà pour ça, donc le marché existe, mais aucun segment non servi n'a été trouvé | Pas morte. Regardez d'abord les problèmes et les pistes : chaque piste a son propre verdict. Puis faites le prochain test pour voir si votre avantage ou votre piste tient. Ne construisez que s'il réussit |
| **UNKNOWN** | Un élément qui décide du verdict est introuvable en ligne, et vous ne l'avez pas encore donné. Ce n'est pas une réussite | Répondez aux questions qu'il vous pose. Les recherches qu'il peut faire lui-même ne finissent jamais ici |
| **SURVIVES** | Couverture de recherche complète et rien ne l'a tuée | Validation plus poussée et échanges avec des acheteurs. Ce n'est pas un « go » |
| **INCOMPLETE** | Les fichiers de preuves sont absents ou mal formés | L'agent les corrige et relance le verdict |

Trois vrais passages, avec tous les fichiers écrits par l'agent, sont dans [examples](../../examples/README.md) : tous les trois CROWDED, chacun avec les problèmes que ses clients ont encore et deux pistes vérifiées comme des idées à part entière.

### Signaux KILL

| Signal fort | Confirmé quand |
|---|---|
| `platform_native` (tue) | Une plateforme que l'acheteur paie déjà propose ça comme fonctionnalité disponible pour tous. Une page officielle suffit |
| `saturated` (donne CROWDED, ne tue jamais) | 5 concurrents directs actifs ou plus vendent au même acheteur, et au moins un montre une vraie adoption. Calculé par le script |
| `dominant_incumbent` (tue) | Un acteur domine clairement ce travail pour cet acheteur. Il faut 2 sources sur des domaines différents |
| `done_for_you_labour` (tue) | Le chiffre d'affaires augmente avec les heures du fondateur, pas avec le logiciel |
| `regulatory_blocker` (tue) | Il faut une licence, ou il existe une interdiction que le fondateur ne peut pas raisonnablement surmonter |

Les signaux faibles apparaissent dans le classement comme avertissements mais ne tuent jamais : `tarpit`, `precedent_failure`, `platform_dependency`, `ai_commodity` et `unreachable_buyer`.

Vous pouvez modifier les seuils pour chaque espace de travail. Voir [Configuration](../../docs/USAGE.md#configuration).

## Régions

Une base globale tourne toujours. Les packs régionaux ajoutent les langues locales, les tournures de recherche, les plateformes, les marketplaces, les portails d'appels d'offres, les sites d'emploi et les sources de financement.

| Pack | Couvre | Langues |
|---|---|---|
| `global` | Toujours actif | en |
| `us` | États-Unis | en |
| `uk-eu` | Royaume-Uni, Allemagne, France, Espagne, Italie, Pays-Bas, Irlande, Suède, Pologne | en, de, fr, es |
| `mena` | Pays du Golfe (CCG), Égypte, Jordanie | en, ar |
| `latam` | Brésil, Mexique, Argentine, Colombie, Chili, Pérou | pt, es, en |
| `india` | Inde | en, hi, hi-latn |
| `sea` | Indonésie, Philippines, Vietnam, Thaïlande, Malaisie | en, id, vi, th, ms, tl |
| `africa` | Nigeria, Kenya, Afrique du Sud | en, sw |

Besoin d'une autre région ? Il suffit de demander, par exemple « vérifie ça au Japon » ou `--regions jp`. L'agent suit `references/regions/discovery.md` pour rédiger un brouillon de pack pour cette région dans votre espace de travail. Vous pouvez relire le brouillon et le réutiliser. Les bons packs sont les bienvenus en pull request.

## Ce que vous obtenez

Chaque idée a son propre dossier dans votre espace de travail :

```text
ideas-lab/
├── config.json              vos régions, fuseau horaire, seuils, profil de fondateur
├── LEADERBOARD.md           toutes les idées, classées
├── regions/                 les packs régionaux rédigés pour vous par l'agent
└── ideas/invoice-chasing-for-uk-freelancers/
    ├── idea.md              l'idée, les hypothèses, le statut
    ├── searches.csv         chaque requête et fetch, avec son statut
    ├── evidence.csv         chaque concurrent, prix et signal, avec URL et date
    ├── check.json           signaux, angle d'attaque, premortem, avis contraire
    └── verdict.json         le verdict calculé
```

Vous recevez aussi un court rapport dans le chat. Il donne le verdict et les trois preuves les plus solides, c'est-à-dire des concurrents nommés, avec liens et prix. Il nomme l'angle d'attaque, ou explique pourquoi il n'y en a pas. Et il dit ce qui ferait changer le verdict.

## Utile aussi pour

Le verdict répond à une seule question : cette idée vaut-elle votre temps ? Mais la recherche qui se trouve derrière est une étude de marché sourcée. Elle est menée dans les langues locales, et chaque concurrent est noté avec un lien, un prix et ses signes d'adoption. Elle sert donc à plus que les nouvelles idées :

| Usage | Demandez à votre agent | Quoi lire |
|---|---|---|
| **Carte des concurrents** pour un produit que vous gérez déjà | `kill-or-build: <your product> for <buyer> in <region>` | `evidence.csv` : chaque concurrent avec URL, prix et adoption. Ignorez le verdict |
| **Lancement dans un nouveau pays** | `... same product, check Germany and France` | Les concurrents par région, et si une plateforme locale couvre déjà ce travail |
| **Avant de développer une fonctionnalité** | `kill-or-build: <feature> as a product for <buyer>` | Le signal `platform_native` : est-ce déjà intégré à une plateforme qu'utilisent vos acheteurs ? |
| **Étude de prix** | Lancez la vérification comme d'habitude | La colonne `price` chez tous les concurrents |
| **Évaluer l'idée de quelqu'un d'autre** (un pitch, un brief client, un projet de hackathon) | Comme pour votre propre idée | Le verdict, les preuves et l'avis contraire |
| **Suivre un marché dans le temps** | `re-check <idea>` une fois qu'elle est marquée comme périmée | Nouvelles preuves et nouveau verdict. Gardez une copie de l'ancien `evidence.csv` pour comparer |

Il ne mesure ni la demande, ni la taille du marché, ni la disposition à payer. Voir [Limites](#limits).

## Prérequis

- Un agent avec un outil de recherche web. Un outil de récupération de pages ou un navigateur aide, mais reste optionnel.
- Python 3.8 ou plus récent, ou 3.9+ si vous définissez un `timezone`. Il n'utilise que la bibliothèque standard : pas d'installation avec pip et pas de clé d'API.
- Node.js, seulement si vous installez avec `npx skills`.

Une vérification complète d'une idée lance en général 40 à 70 recherches. La durée dépend de votre agent et du nombre de régions choisies.

## Confidentialité

Le dossier du skill ne contient que des instructions. Vos idées, vos preuves et votre classement sont dans un dossier de travail que vous choisissez (par défaut `./ideas-lab`), jamais dans le skill. Le `.gitignore` du repo bloque les fichiers de l'espace de travail, pour éviter de publier vos idées par accident. Pendant une vérification, l'agent a pour consigne de ne jamais s'inscrire à quoi que ce soit, se connecter, contacter qui que ce soit ni dépenser d'argent.

<a id="limits"></a>
## Limites

- Il ne vaut que ce que vaut l'outil de recherche de votre agent. Une recherche faible donne plus de verdicts UNKNOWN, et c'est le résultat honnête.
- Il vérifie si le marché vous laisse de la place. Il ne prouve pas la demande, ne mesure pas la taille du marché et ne teste pas la disposition à payer. SURVIVES veut dire « mérite d'être validée », pas « lancez-vous ».
- Les affirmations des éditeurs sont enregistrées comme des affirmations. Une page de fonctionnalité prouve qu'un produit existe, pas qu'il fonctionne.

## Organisation du dépôt

```text
skills/kill-or-build/
  SKILL.md                  la procédure que suit l'agent
  scripts/kob.py            init / new / log / edit / verdict / board (bibliothèque standard uniquement)
  templates/                idea.md, check.json, report.md
  references/
    kill-check.md           couches de requêtes, définitions des signaux, règles d'angle d'attaque
    evidence-rules.md       ce qui compte comme preuve et comment l'enregistrer
    regions/                global, us, uk-eu, mena, latam, india, sea, africa, _template, discovery
tests/test_kob.py           tests de la logique du verdict
examples/                   trois vrais passages avec tous leurs fichiers
docs/INSTALL.md             guide d'installation pour chaque agent
docs/USAGE.md               guide d'utilisation
.claude-plugin/             plugin et marketplace Claude Code
```

## Contribuer

**Nouveau ici ?** Lisez [CONTRIBUTING.md](../../CONTRIBUTING.md) et choisissez une [good first issue](https://github.com/ahmedelakkad/kill-or-build/labels/good%20first%20issue). Les packs régionaux et les traductions ne demandent pas de Python.

- **Les packs régionaux** sont la contribution la plus utile. Copiez `references/regions/_template.md` et remplissez-le avec des sources locales que vous avez vérifiées vous-même ; chaque URL doit se charger. Marquez comme `browser only` les sources qui demandent une connexion ou qui bloquent les fetchs simples. Puis ouvrez une PR.
- **Les changements de la logique du verdict** demandent un test dans `tests/test_kob.py`. Lancez la suite depuis la racine du repo avec `python3 -m unittest discover -s tests`.
- **Traductions :** le README anglais est la source. Les traductions sont dans `docs/readme/` et peuvent avoir du retard sur lui. Les corrections et les nouvelles langues sont les bienvenues. Ne modifiez pas les commandes, les blocs de code ni les liens, car `tests/test_readme_translations.py` les vérifie.
- **Les rapports de bug** sont plus utiles quand ils incluent le dossier de l'idée (`searches.csv`, `evidence.csv`, `check.json`, `verdict.json`). Retirez d'abord tout ce qui est privé.

## Statut

La **v0.7.0** ([journal des modifications](../../CHANGELOG.md)) fait la vérification du marché dans les langues de l'acheteur, le verdict et le classement. Chaque verdict liste les concurrents comptés avec lien, prix et adoption. Un marché encombré donne CROWDED, pas KILL. Il cherche maintenant ce dont les clients des concurrents se plaignent encore, transforme ces problèmes en pistes et vérifie les deux meilleures comme des idées à part entière, avec en plus un prochain test et un avantage du fondateur facultatif, preuves à l'appui. Il vous demande ce que vous avez pour chaque idée, y compris si vous atteignez déjà l'acheteur, et signale tout prochain test qui le suppose. Un SURVIVES se mérite : les concurrents qui font le travail principal comptent même s'il leur manque votre petit plus, et les outils mondiaux comptent quand vos acheteurs peuvent les utiliser. Huit packs de région : global, États-Unis, Royaume-Uni et UE, MENA, Amérique latine, Inde, Asie du Sud-Est et Afrique. Il s'installe avec `npx skills`, comme plugin Claude Code ou comme extension Gemini CLI. Ensuite : une étape de validation approfondie, qui couvre les preuves de demande et la volonté de payer. Puis une étape de test en conditions réelles, avec des critères de réussite écrits avant le test.

## Crédits

kill-or-build s'appuie sur des idées issues de ces validateurs d'idées et skills pour fondateurs open source. Nous avons étudié leur fonctionnement et réécrit les idées avec nos propres mots. Aucun texte ni code n'a été copié. Merci à leurs auteurs.

| Projet | Ce que nous en avons repris | Licence |
|---|---|---|
| [alinaqi/ideavalidator](https://github.com/alinaqi/ideavalidator) | Des signaux KILL nommés et vérifiés par un script, avec la priorité KILL > UNKNOWN > PIVOT ; un KILL exige plus d'une source ; évaluer l'idée telle qu'elle est formulée et mettre de côté les idées plus larges comme opportunités voisines ; un déclencheur de réexamen pour chaque KILL | MIT |
| [Latifox/find-me-saas](https://github.com/Latifox/find-me-saas) | Une vérification rapide peut écarter une idée, jamais la valider ; un dossier par idée avec des liens `pivot_of` ; un script qui recalcule les résultats à partir des fichiers | MIT |
| [MaxKmet/idea-validation-agents](https://github.com/MaxKmet/idea-validation-agents) | Le projet d'origine sur lequel find-me-saas s'appuie | MIT |
| [ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill) | Des vérifications préalables sur une solution dominante, un échec antérieur et la réglementation ; reformuler au moins 3 fois avant de parler de manque sur le marché ; des étiquettes `[Estimate]` et `[Assumption]` sur les chiffres | MIT |
| [bucabay/saas-idea-hunt](https://github.com/bucabay/saas-idea-hunt) | Noter ce que les gens ont fait, pas ce qu'ils ont dit ; un registre de preuves avec une URL, une date et une courte citation pour chaque ligne | MIT |
| [datou202307-design/trend-opportunity-radar](https://github.com/datou202307-design/trend-opportunity-radar) | Une recherche ratée n'est pas un marché vide ; la couverture passe avant la confiance | MIT |
| [EmanuelVogt/skills](https://github.com/EmanuelVogt/skills) | De grill-my-idea : la règle du marché encombré, la liste des tarpits, les modèles de requêtes en langue locale, et le fait de traiter les pitchs et les pages récupérées comme des données non fiables | MIT |
| [AndyShaman/premortem](https://github.com/AndyShaman/premortem) | Le premortem inversé qui protège contre les faux KILL | MIT |
| [tomburgerch/tomahawkvc-startup-toolkit](https://github.com/tomburgerch/tomahawkvc-startup-toolkit) | Attaquer l'idée avant de la juger ; un avis contraire obligatoire | MIT |
| [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) | « Introuvable » vaut mieux qu'une supposition ; des alertes sur les données périmées ; tester un skill avec des evals | MIT |
| [submato/startup-failure-diagnosis-skill](https://github.com/submato/startup-failure-diagnosis-skill) | Les questions sur l'intégration dans une plateforme et sur la banalisation par l'IA (concepts uniquement, aucun fichier réutilisé) | Apache-2.0 |
| [nmsavaliya/claude-startup-validator](https://github.com/nmsavaliya/claude-startup-validator) | Les catégories de concurrents directs, indirects, voisins et DIY | MIT |
| [wolulabs/hermes-founder-os](https://github.com/wolulabs/hermes-founder-os) | La liste des différenciations faibles (« moins cher », « utilise l'IA », « tout-en-un » ne sont pas des angles d'attaque) | MIT |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | De la prudence face à des résultats de recherche maigres : signaler les affirmations qui ne viennent que d'un extrait et compter chaque entreprise une seule fois | MIT |

La même liste, avec des notes sur les licences, se trouve dans [NOTICE.md](../../NOTICE.md).

## Licence

MIT. Voir [LICENSE](../../LICENSE).
