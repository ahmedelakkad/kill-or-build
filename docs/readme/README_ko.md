<!-- Translated from README.md. The English README is the source of truth. -->
<div align="center">

<img src="../assets/logo.svg" alt="kill-or-build 로고: 접기를 뜻하는 빨간 X와 만들기를 뜻하는 초록 체크" width="140">

# kill-or-build

**그 비즈니스 아이디어, 시간을 쓸 가치가 있을까요? 만들기 전에 확인하세요.**

AI 에이전트가 현지인처럼 시장을 조사합니다. 경쟁자마다 링크와 가격, 이미 같은 일을 하는 플랫폼,<br />
발목을 잡을 수 있는 규제, 아무도 채우지 않은 빈틈까지요. 그리고 AI가 아니라 스크립트가 결정합니다. 계속 갈지, 빈틈으로 방향을 틀지, 더 파고들지, 접을지를요.

[![GitHub stars](https://img.shields.io/github/stars/ahmedelakkad/kill-or-build?style=flat-square&logo=github)](https://github.com/ahmedelakkad/kill-or-build/stargazers)
[![Tests](https://img.shields.io/github/actions/workflow/status/ahmedelakkad/kill-or-build/tests.yml?branch=main&style=flat-square&label=tests)](https://github.com/ahmedelakkad/kill-or-build/actions/workflows/tests.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white)](../../docs/INSTALL.md#before-you-start)
[![skills.sh](https://img.shields.io/badge/skills.sh-listed-6e40c9?style=flat-square)](https://skills.sh/ahmedelakkad/kill-or-build/kill-or-build)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-30a46c?style=flat-square)](../../CONTRIBUTING.md)

<sub>[English](../../README.md) · [简体中文](README_zh.md) · [日本語](README_ja.md) · **한국어** · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [Français](README_fr.md) · [Deutsch](README_de.md) · [Русский](README_ru.md) · [Türkçe](README_tr.md) · [العربية](README_ar.md) · [Bahasa Indonesia](README_id.md) · [हिन्दी](README_hi.md)</sub>

<a href="../../docs/INSTALL.md"><img alt="시작하기" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="../../docs/USAGE.md"><img alt="사용 가이드" src="https://img.shields.io/badge/Usage%20guide-30A46C?style=for-the-badge" height="40"></a>

<img src="../../docs/assets/demo.gif" alt="kill-or-build demo" width="820">

</div>

kill-or-build는 아이디어에 뛰어들기 전에 시장 조사를 해 주는 에이전트 스킬입니다. 에이전트는 현지 구매자처럼 그들의 언어로 검색하고, 경쟁자마다 링크, 가격, 실제로 쓰이고 있다는 신호를 기록합니다. 구매자가 이미 쓰는 플랫폼에 그 기능이 있는지, 한 업체가 시장을 장악했는지, 규제가 막는지, 채워지지 않은 빈틈이 어디인지 확인합니다. 그다음 작은 Python 스크립트가 그 증거로 판정을 내립니다. 그래서 답이 AI의 기분에 좌우되지 않습니다. 모든 아이디어가 하나의 리더보드에 올라가므로 여러 아이디어를 한 번에 비교할 수 있습니다.

새 아이디어 검토, 여러 아이디어 비교, 이미 운영 중인 제품의 경쟁자 파악, 붐비는 시장에서 빈틈 찾기, 진출 전 국가 점검에 쓸 수 있습니다. 더 많은 용도는 아래 "이런 용도로도 유용합니다"에 있습니다.

아이디어는 확실한 증거가 있을 때만 걸러집니다. 경쟁자가 있다는 것만으로는 결코 부족합니다. 붐비는 시장은 CROWDED(돈을 내는 사람이 있으니 당신에게는 강점이나 더 나은 각도가 필요함) 판정을 받습니다. 그런 다음 경쟁사 고객이 여전히 불만을 갖는 점을 파고들어 그 불만을 새로운 각도로 바꾸고, 가장 유력한 각도는 하나의 독립된 아이디어로 점검하며, 만들기 전에 해 볼 저렴한 테스트 하나를 알려 줍니다. 붐비는 시장이라도 빈틈에 대한 증거가 있으면 PIVOT 판정을 받습니다.

Hermes Agent, Claude Code, Codex, OpenCode, Gemini CLI, Cursor, GitHub Copilot, 그리고 `SKILL.md`를 읽고 웹을 검색하고 Python을 실행할 수 있는 다른 모든 에이전트에서 동작합니다.

```bash
npx skills add ahmedelakkad/kill-or-build
```

Claude Code에서는 플러그인으로도 설치할 수 있습니다.

```text
/plugin install kill-or-build --marketplace ahmedelakkad/kill-or-build
```

그런 다음 에이전트에게 이렇게 요청하세요.

```text
kill-or-build: 영국 프리랜서를 위한 미수금 독촉 서비스
```

처음이신가요? [설치 가이드](../../docs/INSTALL.md)에서 지원하는 모든 에이전트를 다루고, [사용 가이드](../../docs/USAGE.md)에서 결과를 읽는 법을 설명합니다.

---

## 왜 또 다른 아이디어 검증 도구인가요?

대부분의 아이디어 검증 도구는 LLM에게 아이디어를 10점 만점으로 채점하게 합니다. 이런 점수는 부풀려집니다. 거의 모든 아이디어가 7점이나 8점을 받고, 경쟁 상황은 평균에 묻혀 사라집니다. kill-or-build는 반대로 접근합니다. 아이디어를 걸러내려고 시도하고, 검색으로도 걸러내지 못했을 때만 아이디어가 살아남습니다.

| 일반적인 검증 도구 | kill-or-build |
|---|---|
| LLM이 10점 만점으로 점수를 매김 | 점수가 없습니다. 기록된 증거로 스크립트가 판정을 계산합니다 |
| "경쟁자가 좀 있습니다" | 같은 구매자에게 같은 일을 해결해 주는, 운영 중인 경쟁자를 셉니다. 회사당 하나씩만 셉니다 |
| 영어로 검색 | 구매자의 언어로, 현지 마켓플레이스, 앱 스토어, 채용 사이트, 투자 뉴스까지 검색합니다 |
| 검색 실패를 "경쟁자 없음"으로 읽음 | 실패하거나 차단된 검색은 알 수 없음으로 처리하고, 빈 시장으로 보지 않습니다 |
| 붐비는 시장이면 끝 | 붐비면 CROWDED입니다. 수요는 증명되었고, 어디에 여지가 있는지 보여 줍니다. 고객이 여전히 불만을 갖는 점을 찾아 거기서 나온 각도를 점검하고, 이를 판가름할 저렴한 테스트를 알려 줍니다. 채워지지 않은 세그먼트에 대한 증거가 있으면 PIVOT입니다 |
| 당신 말에 맞장구침 | 모든 KILL에는 역 프리모템과, 그 판정에 반대하는 가장 강한 논거가 필요합니다 |
| 당신이 누구인지 짐작함 | 당신이나 회사가 실제로 무엇을 가졌는지 묻고, 절대 짐작하지 않습니다. 증명된 강점(고객, 공급처, 오디언스)은 순위에 반영하되 판정은 바꾸지 않습니다 |

## 작동 방식

```text
아이디어
   │
   ▼
1. 질문        짧은 질문 최대 5개: 누가 돈을 내는지, 어떤 일인지, 어느 지역인지, 무엇을 가졌는지
   │
   ▼
2. 검색        글로벌 기본 검색 + 지역 팩, 각 지역의 언어로
   │           계층: 경쟁자, 대안, 우회 방법, 플랫폼,
   │                 마켓플레이스, 투자, 실패 사례, 규제
   ▼
3. 기록        evidence.csv  (모든 경쟁자, 가격, 도입 신호를 URL과 함께)
   │           searches.csv  (모든 검색어와 페이지 가져오기, 실패 포함)
   ▼
4. 평가        check.json: 증거 id를 인용한 킬 플래그, 공략 지점,
   │           창업자 강점, 다음 테스트, 프리모템, 반대 의견
   │           붐빌 때: 고객에게 남은 불만 → 각도 3~5개
   │                    → 상위 2개를 독립 아이디어로 점검
   ▼
5. 계산        kob.py verdict  →  KILL / PIVOT / CROWDED / UNKNOWN / SURVIVES
   │
   ▼
6. 순위        kob.py board    →  LEADERBOARD.md
```

검색하고 읽는 일은 에이전트가 합니다. 판정은 스크립트가 하므로, 말로 판정을 부풀릴 수 없습니다.

## 판정

| 판정 | 의미 | 다음 할 일 |
|---|---|---|
| **KILL** | 결정적인 장애물이 출처와 함께 확인됨: 구매자가 쓰는 플랫폼이 이미 제공하거나, 한 업체가 이 일을 장악했거나, 넘을 수 없는 규제가 있거나, 제품이 아니라 노동임 | 보관하고, 무엇이 바뀌면 다시 볼지 적어 두세요 |
| **PIVOT** | 붐비거나 한 업체가 장악했지만, 한 세그먼트가 채워지지 않았다는 증거가 있음 | 다음 테스트를 해 본 뒤, 범위를 좁힌 아이디어를 확인하세요 |
| **CROWDED** | 실제 고객이 있는 운영 중인 경쟁자가 충분히 많음. 구매자가 이미 돈을 내고 있으니 시장은 있지만, 채워지지 않은 세그먼트는 찾지 못함 | 끝난 게 아닙니다. 먼저 불만과 각도를 보세요: 각도마다 자체 판정이 붙습니다. 그런 뒤 다음 테스트로 당신의 강점이나 각도가 진짜인지 확인하세요. 통과할 때만 만드세요 |
| **UNKNOWN** | 판정을 좌우하는 정보를 온라인에서 찾을 수 없고, 당신도 아직 알려주지 않았습니다. 통과가 아닙니다 | 묻는 질문에 답하세요. 스스로 조사할 수 있는 것은 절대 여기로 오지 않습니다 |
| **SURVIVES** | 검색을 빠짐없이 했고, 아무것도 아이디어를 걸러내지 못함 | 더 깊은 검증과 구매자 인터뷰로 넘어가세요. "진행해도 된다"는 뜻은 아닙니다 |
| **INCOMPLETE** | 증거 파일이 없거나 형식이 잘못됨 | 에이전트가 파일을 고치고 판정을 다시 실행합니다 |

에이전트가 작성한 모든 파일이 담긴 실제 실행 사례 3개를 [examples](../../examples/README.md)에서 볼 수 있습니다. 3개 모두 CROWDED이며, 각각 고객이 여전히 겪는 불만과 독립 아이디어로 점검한 각도 2개가 함께 있습니다.

### 킬 플래그

| 하드 플래그 | 확인 조건 |
|---|---|
| `platform_native` (걸러냄) | 구매자가 이미 돈을 내고 쓰는 플랫폼이 이 기능을 정식 기능으로 제공함. 공식 페이지 하나면 충분 |
| `saturated` (CROWDED 판정, 걸러내지 않음) | 같은 구매자에게 파는, 운영 중인 직접 경쟁자가 5곳 이상이고, 그중 하나 이상이 실제 도입 실적을 보임. 스크립트가 계산 |
| `dominant_incumbent` (걸러냄) | 한 업체가 이 구매자의 이 일을 확실히 장악함. 서로 다른 도메인의 출처 2개 필요 |
| `done_for_you_labour` (걸러냄) | 매출이 소프트웨어가 아니라 창업자의 근무 시간에 비례해 늘어남 |
| `regulatory_blocker` (걸러냄) | 면허가 필요하거나 금지 규제가 있어, 창업자가 현실적으로 넘을 수 없음 |

소프트 플래그는 리더보드에 경고로 표시되지만 아이디어를 걸러내지는 않습니다: `tarpit`, `precedent_failure`, `platform_dependency`, `ai_commodity`, `unreachable_buyer`.

기준값은 워크스페이스마다 바꿀 수 있습니다. [설정](../../docs/USAGE.md#configuration)을 참고하세요.

## 지역

글로벌 기본 검색은 항상 실행됩니다. 지역 팩은 현지 언어, 검색 표현, 플랫폼, 마켓플레이스, 입찰 포털, 채용 사이트, 투자 정보원을 더합니다.

| 팩 | 범위 | 언어 |
|---|---|---|
| `global` | 항상 켜짐 | en |
| `us` | 미국 | en |
| `uk-eu` | 영국, 독일, 프랑스, 스페인, 이탈리아, 네덜란드, 아일랜드, 스웨덴, 폴란드 | en, de, fr, es |
| `mena` | 걸프협력회의(GCC) 국가, 이집트, 요르단 | en, ar |
| `latam` | 브라질, 멕시코, 아르헨티나, 콜롬비아, 칠레, 페루 | pt, es, en |
| `india` | 인도 | en, hi, hi-latn |
| `sea` | 인도네시아, 필리핀, 베트남, 태국, 말레이시아 | en, id, vi, th, ms, tl |
| `africa` | 나이지리아, 케냐, 남아프리카공화국 | en, sw |

다른 지역이 필요한가요? 그냥 요청하세요. 예를 들어 "일본에서 확인해 줘"나 `--regions jp`처럼요. 에이전트가 `references/regions/discovery.md`를 따라 워크스페이스에 그 지역용 팩 초안을 만듭니다. 초안은 검토한 뒤 다시 쓸 수 있습니다. 좋은 팩은 풀 리퀘스트로 보내 주시면 환영합니다.

## 결과물

아이디어마다 워크스페이스에 전용 폴더가 생깁니다.

```text
ideas-lab/
├── config.json              지역, 시간대, 기준값, 창업자 프로필
├── LEADERBOARD.md           모든 아이디어의 순위
├── regions/                 에이전트가 만들어 준 지역 팩 초안
└── ideas/invoice-chasing-for-uk-freelancers/
    ├── idea.md              아이디어, 가정, 상태
    ├── searches.csv         모든 검색어와 페이지 가져오기, 상태 포함
    ├── evidence.csv         모든 경쟁자, 가격, 신호, URL과 날짜 포함
    ├── check.json           플래그, 공략 지점, 프리모템, 반대 의견
    └── verdict.json         계산된 판정
```

채팅으로 짧은 보고서도 받습니다. 판정과 가장 강력한 증거 세 가지를 알려 주는데, 링크와 가격이 붙은 실명 경쟁자들입니다. 공략 지점을 짚거나, 왜 없는지 설명합니다. 그리고 무엇이 판정을 바꿀 수 있는지 알려 줍니다.

## 이런 용도로도 유용합니다

판정은 한 가지 질문을 위해 만들어졌습니다. 이 아이디어는 시간을 쓸 가치가 있는가? 하지만 그 밑에 있는 조사는 출처가 붙은 시장 스캔입니다. 현지 언어로 진행되고, 모든 경쟁자가 링크, 가격, 도입 신호와 함께 기록됩니다. 그래서 새 아이디어가 아니어도 쓸모가 있습니다.

| 용도 | 에이전트에게 요청 | 볼 부분 |
|---|---|---|
| 이미 운영 중인 제품의 **경쟁자 지도** | `kill-or-build: <your product> for <buyer> in <region>` | `evidence.csv`: 모든 경쟁자를 URL, 가격, 도입 현황과 함께. 판정은 무시하세요 |
| **새로운 국가 진출** | `... same product, check Germany and France` | 지역별 경쟁자, 그리고 현지 플랫폼이 이미 그 일을 해결하고 있는지 |
| **기능을 만들기 전에** | `kill-or-build: <feature> as a product for <buyer>` | `platform_native` 플래그: 구매자가 쓰는 플랫폼에 이미 들어 있는가? |
| **가격 조사** | 평소처럼 확인 실행 | 경쟁자별 `price` 열 |
| **다른 사람의 아이디어 선별** (피치, 고객 요청서, 해커톤 출품작) | 내 아이디어와 똑같이 | 판정, 증거, 반대 의견 |
| **시장을 꾸준히 지켜보기** | 오래된 것으로 표시되면 `re-check <idea>` | 새 증거와 판정. 비교할 수 있게 예전 `evidence.csv` 사본을 보관하세요 |

수요, 시장 규모, 지불 의사는 측정하지 않습니다. [한계](#limits)를 참고하세요.

## 요구 사항

- 웹 검색 도구가 있는 에이전트. 페이지 가져오기 도구나 브라우저가 있으면 도움이 되지만 필수는 아닙니다.
- Python 3.8 이상. `timezone`을 설정한다면 3.9 이상. 표준 라이브러리만 사용하므로 pip 설치도, API 키도 필요 없습니다.
- Node.js. `npx skills`로 설치할 때만 필요합니다.

아이디어 하나를 끝까지 확인하면 보통 40~70번 검색합니다. 걸리는 시간은 에이전트와 선택한 지역 수에 따라 다릅니다.

## 개인정보

스킬 폴더에는 지침만 들어 있습니다. 아이디어, 증거, 리더보드는 직접 고른 워크스페이스 폴더(기본값 `./ideas-lab`)에 저장되며, 스킬 안에는 절대 저장되지 않습니다. 저장소의 `.gitignore`가 워크스페이스 파일을 막아 주므로, 실수로 아이디어를 공개할 일이 없습니다. 확인하는 동안 에이전트는 어떤 서비스에도 가입하거나, 로그인하거나, 누군가에게 연락하거나, 돈을 쓰지 않도록 지시받습니다.

<a id="limits"></a>
## 한계

- 결과는 에이전트의 검색 도구만큼만 좋습니다. 검색이 약하면 UNKNOWN 판정이 늘어나는데, 그게 정직한 결과입니다.
- 이 도구는 시장에 당신이 들어갈 자리가 남아 있는지 확인합니다. 수요를 증명하거나, 시장 규모를 추정하거나, 지불 의사를 테스트하지는 않습니다. SURVIVES는 "검증할 가치가 있다"는 뜻이지, "만들어라"라는 뜻이 아닙니다.
- 업체의 주장은 주장으로 기록합니다. 기능 페이지는 제품이 있다는 것을 보여 줄 뿐, 그 제품이 잘 동작한다는 것을 보여 주지는 않습니다.

## 저장소 구조

```text
skills/kill-or-build/
  SKILL.md                  에이전트가 따르는 절차
  scripts/kob.py            init / new / log / edit / verdict / board (표준 라이브러리만 사용)
  templates/                idea.md, check.json, report.md
  references/
    kill-check.md           검색 계층, 플래그 정의, 공략 지점 규칙
    evidence-rules.md       무엇이 증거인지, 어떻게 기록하는지
    regions/                global, us, uk-eu, mena, latam, india, sea, africa, _template, discovery
tests/test_kob.py           판정 로직 테스트
examples/                   실제 실행 사례 3개와 전체 파일
docs/INSTALL.md             에이전트별 설치 가이드
docs/USAGE.md               사용 가이드
.claude-plugin/             Claude Code 플러그인과 마켓플레이스
```

## 기여하기

**처음이신가요?** [CONTRIBUTING.md](../../CONTRIBUTING.md)를 읽고 [good first issue](https://github.com/ahmedelakkad/kill-or-build/labels/good%20first%20issue) 중 하나를 골라 보세요. 지역 팩과 번역에는 Python이 필요 없습니다.

- **지역 팩**이 가장 유용한 기여입니다. `references/regions/_template.md`를 복사해서 직접 확인한 현지 출처로 채워 주세요. 모든 URL이 열려야 합니다. 로그인이 필요하거나 일반적인 페이지 가져오기를 막는 출처는 `browser only`로 표시하세요. 그런 다음 PR을 올려 주세요.
- **판정 로직 변경**에는 `tests/test_kob.py`에 테스트가 필요합니다. 저장소 루트에서 `python3 -m unittest discover -s tests`로 테스트 스위트를 실행하세요.
- **번역:** 영어 README가 원본입니다. 번역은 `docs/readme/`에 있으며 원본보다 늦게 갱신될 수 있습니다. 수정과 새 언어 추가를 환영합니다. `tests/test_readme_translations.py`가 검사하므로 명령어, 코드 블록, 링크는 바꾸지 마세요.
- **버그 리포트**는 아이디어 폴더(`searches.csv`, `evidence.csv`, `check.json`, `verdict.json`)를 함께 보내 주시면 가장 도움이 됩니다. 개인적인 내용은 먼저 지워 주세요.

## 상태

**v0.7.0**([변경 기록](../../CHANGELOG.md))는 구매자의 언어로 하는 시장 점검, 판정, 리더보드를 제공합니다. 각 판정에는 집계된 경쟁사가 링크, 가격, 사용 실적과 함께 나옵니다. 붐비는 시장은 KILL이 아니라 CROWDED입니다. 이제 경쟁사 고객이 여전히 불만을 갖는 점을 파고들어 그 불만을 각도로 바꾸고, 가장 좋은 2개를 독립 아이디어로 점검하며, 다음 테스트와 선택 사항인 증거 기반 창업자 강점도 함께 제시합니다. 아이디어마다 이미 구매자에게 접근할 수 있는지를 포함해 당신이 무엇을 가졌는지 묻고, 그것을 전제로 한 다음 테스트에는 표시를 합니다. SURVIVES는 실력으로 얻어야 합니다: 핵심 작업을 하는 경쟁사는 당신의 추가 기능이 없어도 집계되고, 글로벌 도구도 당신의 구매자가 쓸 수 있다면 집계됩니다. 지역 팩 8개: global, 미국, 영국과 EU, MENA, 중남미, 인도, 동남아시아, 아프리카. `npx skills`로 설치하거나 Claude Code 플러그인 또는 Gemini CLI 확장 프로그램으로 설치할 수 있습니다. 다음은 수요 증거와 지불 의사를 다루는 심층 검증 단계입니다. 그다음은 실제 환경 테스트 단계로, 통과 기준은 테스트 전에 미리 적어 둡니다.

## 크레딧

kill-or-build는 아래 오픈소스 아이디어 검증 도구와 창업자용 스킬의 아이디어를 바탕으로 합니다. 이 프로젝트들이 어떻게 동작하는지 살펴본 뒤 그 아이디어를 우리만의 말로 다시 썼습니다. 텍스트나 코드는 복사하지 않았습니다. 작성자들께 감사드립니다.

| 프로젝트 | 가져온 것 | 라이선스 |
|---|---|---|
| [alinaqi/ideavalidator](https://github.com/alinaqi/ideavalidator) | 스크립트가 확인하는 이름 붙은 킬 플래그와 KILL > UNKNOWN > PIVOT 우선순위. 걸러내려면 출처가 둘 이상 필요. 아이디어는 제시된 그대로 평가하고, 더 큰 아이디어는 인접 기회로 따로 둠. 걸러낼 때마다 다시 볼 계기를 정함 | MIT |
| [Latifox/find-me-saas](https://github.com/Latifox/find-me-saas) | 빠른 확인은 아이디어를 탈락시킬 수는 있어도 통과시킬 수는 없음. 아이디어마다 폴더 하나, `pivot_of`로 연결. 파일에서 결과를 다시 계산하는 스크립트 | MIT |
| [MaxKmet/idea-validation-agents](https://github.com/MaxKmet/idea-validation-agents) | find-me-saas의 바탕이 된 원래 프로젝트 | MIT |
| [ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill) | 지배적인 솔루션, 과거 실패 사례, 규제에 대한 사전 점검. 빈틈이라고 부르기 전에 최소 3번 표현을 바꿔 검색. 숫자에 `[Estimate]`와 `[Assumption]` 라벨 붙이기 | MIT |
| [bucabay/saas-idea-hunt](https://github.com/bucabay/saas-idea-hunt) | 사람들이 말한 것이 아니라 한 일을 기록. 행마다 URL, 날짜, 짧은 인용이 있는 증거 장부 | MIT |
| [datou202307-design/trend-opportunity-radar](https://github.com/datou202307-design/trend-opportunity-radar) | 검색 실패는 빈 시장이 아님. 확신보다 커버리지가 먼저 | MIT |
| [EmanuelVogt/skills](https://github.com/EmanuelVogt/skills) | grill-my-idea에서: 붐비는 시장 규칙, tarpit 목록, 현지 언어 검색어 템플릿, 피치와 가져온 페이지를 신뢰할 수 없는 데이터로 다루기 | MIT |
| [AndyShaman/premortem](https://github.com/AndyShaman/premortem) | 잘못 걸러내는 것을 막는 역 프리모템 | MIT |
| [tomburgerch/tomahawkvc-startup-toolkit](https://github.com/tomburgerch/tomahawkvc-startup-toolkit) | 판단하기 전에 아이디어를 공격하기. 반대 의견 필수 | MIT |
| [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) | 추측보다 "찾지 못함"이 낫다. 오래된 데이터에 플래그 붙이기. evals로 스킬 테스트하기 | MIT |
| [submato/startup-failure-diagnosis-skill](https://github.com/submato/startup-failure-diagnosis-skill) | 플랫폼 번들과 AI 범용화에 관한 질문 (개념만, 파일은 재사용하지 않음) | Apache-2.0 |
| [nmsavaliya/claude-startup-validator](https://github.com/nmsavaliya/claude-startup-validator) | 직접, 간접, 인접, DIY 경쟁자 분류 | MIT |
| [wolulabs/hermes-founder-os](https://github.com/wolulabs/hermes-founder-os) | 약한 차별화 목록 ("더 저렴함", "AI 사용", "올인원"은 공략 지점이 아님) | MIT |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 빈약한 검색 결과에 대한 주의: 스니펫에만 근거한 주장은 표시하고, 회사마다 한 번만 셈 | MIT |

라이선스 메모가 포함된 같은 목록이 [NOTICE.md](../../NOTICE.md)에 있습니다.

## 라이선스

MIT. [LICENSE](../../LICENSE)를 참고하세요.
