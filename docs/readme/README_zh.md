<!-- Translated from README.md. The English README is the source of truth. -->
<div align="center">

<img src="../assets/logo.svg" alt="kill-or-build 标志：红色叉号代表放弃，绿色对勾代表动手做" width="140">

# kill-or-build

**你的商业想法值得你投入时间吗？动手做之前先弄清楚。**

你的 AI 智能体像当地人一样调研市场：每个竞争对手都附上链接和价格，还有已经在做这件事的平台、<br />
可能挡路的规则，以及没人服务的空白点。然后由脚本而不是 AI 做出判断：放手去做、转向空白点、再深挖一下，还是放弃。

[![GitHub stars](https://img.shields.io/github/stars/ahmedelakkad/kill-or-build?style=flat-square&logo=github)](https://github.com/ahmedelakkad/kill-or-build/stargazers)
[![Tests](https://img.shields.io/github/actions/workflow/status/ahmedelakkad/kill-or-build/tests.yml?branch=main&style=flat-square&label=tests)](https://github.com/ahmedelakkad/kill-or-build/actions/workflows/tests.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white)](../../docs/INSTALL.md#before-you-start)
[![skills.sh](https://img.shields.io/badge/skills.sh-listed-6e40c9?style=flat-square)](https://skills.sh/ahmedelakkad/kill-or-build/kill-or-build)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-30a46c?style=flat-square)](../../CONTRIBUTING.md)

<sub>[English](../../README.md) · **简体中文** · [日本語](README_ja.md) · [한국어](README_ko.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [Français](README_fr.md) · [Deutsch](README_de.md) · [Русский](README_ru.md) · [Türkçe](README_tr.md) · [العربية](README_ar.md) · [Bahasa Indonesia](README_id.md) · [हिन्दी](README_hi.md)</sub>

<a href="../../docs/INSTALL.md"><img alt="开始使用" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="../../docs/USAGE.md"><img alt="使用指南" src="https://img.shields.io/badge/Usage%20guide-30A46C?style=for-the-badge" height="40"></a>

<img src="../../docs/assets/demo.gif" alt="kill-or-build demo" width="820">

</div>

kill-or-build 是一个智能体技能（agent skill），在你投入一个想法之前先帮你做市场调研。你的智能体会像当地买家那样，用他们的语言去搜索，并为每个竞争对手记录链接、价格和有人在用的迹象。它会检查买家已经在用的平台是否已有这个功能，是否有一家公司独占市场，是否有规则挡路，以及哪里存在未被满足的空白。然后由一个小小的 Python 脚本把这些证据变成结论，所以答案不取决于 AI 的心情。每个想法都会进入同一个排行榜，你可以同时比较好几个想法。

你可以用它来审查一个新想法、比较一组想法、为你已经在运营的产品梳理竞争对手、在拥挤的市场里找空白，或者在进入一个国家之前先摸底。更多用途见下方的“其他用途”。

只有确凿的证据才会淘汰一个想法。有竞争对手永远不够：拥挤的市场会得到 CROWDED（有人为此付费，你需要一个优势或更好的角度）。接着它会深挖竞争对手的客户仍在抱怨什么，把这些痛点变成新的角度，把最有希望的几个当作独立的想法来检查，并给出一个动手开发前要做的低成本测试。如果市场拥挤但有证据表明存在空白，结论就是 PIVOT。

它支持 Hermes Agent、Claude Code、Codex、OpenCode、Gemini CLI、Cursor、GitHub Copilot，以及任何能读取 `SKILL.md`、搜索网页并运行 Python 的智能体。

```bash
npx skills add ahmedelakkad/kill-or-build
```

在 Claude Code 中，也可以作为插件安装：

```text
/plugin install kill-or-build --marketplace ahmedelakkad/kill-or-build
```

然后对你的智能体说：

```text
kill-or-build: 面向英国自由职业者的发票催款工具
```

第一次用？[安装指南](../../docs/INSTALL.md)涵盖所有支持的智能体，[使用指南](../../docs/USAGE.md)说明如何解读结果。

---

## 为什么还要再做一个想法验证工具？

大多数想法验证工具让 LLM 给你的想法打分，满分 10 分。这些分数会虚高：几乎所有想法都是 7 分或 8 分，竞争情况也被平均掉了。kill-or-build 反过来做。它会尽力淘汰这个想法，只有搜索没能淘汰它，它才算幸存。

| 常见的验证工具 | kill-or-build |
|---|---|
| LLM 给出一个 10 分制的分数 | 没有分数。脚本根据记录下来的证据算出结论 |
| “有一些竞争对手” | 统计向同一买家解决同一需求、仍在运营的竞争对手，每家公司只算一次 |
| 用英语搜索 | 用买家的语言搜索，并覆盖本地交易平台、应用商店、招聘网站和融资新闻 |
| 搜索失败被当成“没有竞争对手” | 搜索失败或被拦截记为未知，绝不当作空白市场 |
| 竞争激烈就等于没戏 | 竞争激烈的结论是 CROWDED：需求已被证明，它还会指出空间在哪里。它会找出客户仍在抱怨什么，检查由此得出的角度，并指出能一锤定音的低成本测试。有证据表明存在未被满足的细分市场，结论是 PIVOT |
| 顺着你说 | 每个 KILL 都需要一次反向事前验尸，并给出反对这个结论的最有力论据 |
| 猜测你是谁 | 会问你或你的公司实际拥有什么，从不自行假设。已被证明的优势（客户、货源、受众）会用于排名，但不会左右结论 |

## 工作原理

```text
你的想法
   │
   ▼
1. 了解情况    最多 5 个简短问题：谁付钱、解决什么需求、哪些地区、你有什么
   │
   ▼
2. 搜索        全球基线 + 地区包，使用每个地区的语言
   │           层级：竞争对手、替代方案、变通做法、平台、
   │                 交易平台、融资、失败案例、监管
   ▼
3. 记录        evidence.csv  (每个竞争对手、价格、采用信号，附 URL)
   │           searches.csv  (每次查询和抓取，包括失败的)
   ▼
4. 评判        check.json：引用证据 id 的淘汰标记、切入点、
   │           创始人优势、下一步测试、事前验尸、反方意见
   │           拥挤时：客户仍有的痛点 → 3 到 5 个角度
   │                   → 最好的 2 个作为独立想法检查
   ▼
5. 计算        kob.py verdict  →  KILL / PIVOT / CROWDED / UNKNOWN / SURVIVES
   │
   ▼
6. 排名        kob.py board    →  LEADERBOARD.md
```

智能体负责搜索和阅读。脚本负责评判，所以结论没法靠说辞抬高。

## 结论

| 结论 | 含义 | 下一步 |
|---|---|---|
| **KILL** | 一个硬性障碍已有来源证实：买家使用的某个平台已经提供它，一家公司主导了这项需求，有你过不去的规则，或者它是人力服务而不是产品 | 归档，并记下什么情况会让你重新考虑 |
| **PIVOT** | 市场拥挤或被一家主导，但有证据表明某个细分市场未被满足 | 先做下一步测试，再检查这个更窄的想法 |
| **CROWDED** | 有足够多拥有真实客户的在营竞争对手。买家已经在为此付费，说明市场存在，但没有找到未被满足的细分市场 | 并不等于没戏。先看痛点和角度：每个角度都有自己的结论。然后做下一步测试，看看你的优势或角度是否真实。通过了才动手开发 |
| **UNKNOWN** | 决定结论的某件事在网上查不到，你也还没告诉它。这不算通过 | 回答它向你提出的问题。它自己能查到的东西永远不会留在这里 |
| **SURVIVES** | 搜索覆盖完整，没有任何东西淘汰它 | 做更深入的验证，并和买家交谈。这不等于“可以开干” |
| **INCOMPLETE** | 证据文件缺失或格式有误 | 智能体修复文件后重新计算结论 |

在 [examples](../../examples/README.md) 中可以看到三次真实运行，包含智能体写下的所有文件：三个都是 CROWDED，每个都附有其客户仍有的痛点，以及两个作为独立想法检查过的角度。

### 淘汰标记

| 硬性标记 | 何时算证实 |
|---|---|
| `platform_native` （直接淘汰） | 买家已经在付费使用的某个平台把它作为正式发布的功能提供。一个官方页面就足够 |
| `saturated` （给出 CROWDED，从不淘汰） | 有 5 个或更多仍在运营的直接竞争对手向同一买家销售，且至少一个显示出真实的采用度。由脚本计算 |
| `dominant_incumbent` （直接淘汰） | 某一家明显主导了这个买家的这项需求。需要来自不同域名的 2 个来源 |
| `done_for_you_labour` （直接淘汰） | 收入随创始人投入的工时增长，而不是随软件增长 |
| `regulatory_blocker` （直接淘汰） | 需要执照或面临禁令，而创始人实际上无法跨过这道门槛 |

软性标记会以警告形式显示在排行榜上，但绝不会淘汰想法：`tarpit`、`precedent_failure`、`platform_dependency`、`ai_commodity` 和 `unreachable_buyer`。

每个工作区都可以单独修改阈值。参见[配置](../../docs/USAGE.md#configuration)。

## 地区

全球基线总会运行。地区包会加入本地语言、搜索措辞、平台、交易平台、招标门户、招聘网站和融资来源。

| 地区包 | 覆盖范围 | 语言 |
|---|---|---|
| `global` | 始终开启 | en |
| `us` | 美国 | en |
| `uk-eu` | 英国、德国、法国、西班牙、意大利、荷兰、爱尔兰、瑞典、波兰 | en, de, fr, es |
| `mena` | 海湾合作委员会国家、埃及、约旦 | en, ar |
| `latam` | 巴西、墨西哥、阿根廷、哥伦比亚、智利、秘鲁 | pt, es, en |
| `india` | 印度 | en, hi, hi-latn |
| `sea` | 印度尼西亚、菲律宾、越南、泰国、马来西亚 | en, id, vi, th, ms, tl |
| `africa` | 尼日利亚、肯尼亚、南非 | en, sw |

需要其他地区？直接说就行，比如“在日本检查一下”或 `--regions jp`。智能体会按照 `references/regions/discovery.md` 在你的工作区里为该地区起草一个地区包。你可以审阅这份草稿并重复使用。欢迎把好的地区包以 pull request 的形式提交。

## 你会得到什么

每个想法在你的工作区里都有自己的文件夹：

```text
ideas-lab/
├── config.json              你的地区、时区、阈值、创始人档案
├── LEADERBOARD.md           所有想法，已排名
├── regions/                 智能体为你起草的地区包
└── ideas/invoice-chasing-for-uk-freelancers/
    ├── idea.md              想法、假设、状态
    ├── searches.csv         每次查询和抓取，附状态
    ├── evidence.csv         每个竞争对手、价格和信号，附 URL 和日期
    ├── check.json           标记、切入点、事前验尸、反方意见
    └── verdict.json         计算出的结论
```

你还会在聊天中收到一份简短报告。它给出结论和三条最有力的证据，也就是附带链接和价格的具名竞争对手。它会指出切入点，或者说明为什么没有切入点。它还会说明什么情况会改变结论。

## 其他用途

结论只回答一个问题：这个想法值得你投入时间吗？但它背后的调研是一份有来源的市场扫描。调研用当地语言进行，每个竞争对手都记录了链接、价格和采用迹象。所以它不只适用于新想法：

| 用途 | 对智能体说 | 看什么 |
|---|---|---|
| 为你已经在运营的产品画一张**竞争对手地图** | `kill-or-build: <your product> for <buyer> in <region>` | `evidence.csv`：每个竞争对手，附 URL、价格和采用情况。忽略结论 |
| **进入新的国家** | `... same product, check Germany and France` | 每个地区的竞争对手，以及是否已有本地平台满足这项需求 |
| **在开发某个功能之前** | `kill-or-build: <feature> as a product for <buyer>` | `platform_native` 标记：你的买家使用的某个平台是否已经内置了它？ |
| **定价调研** | 照常运行检查 | 各竞争对手的 `price` 列 |
| **筛查别人的想法**（一次路演、一份客户需求、一个黑客松作品） | 和检查你自己的想法一样 | 结论、证据和反方意见 |
| **长期观察一个市场** | 等它被标记为过期后，运行 `re-check <idea>` | 新的证据和结论。保留一份旧的 `evidence.csv` 以便对比 |

它不衡量需求、市场规模或付费意愿。参见[局限](#limits)。

## 运行要求

- 一个带网页搜索工具的智能体。页面抓取工具或浏览器会有帮助，但不是必需的。
- Python 3.8 或更高版本；如果设置了 `timezone`，则需要 3.9+。只用标准库：无需 pip 安装，也无需 API 密钥。
- Node.js，仅在用 `npx skills` 安装时需要。

对一个想法的完整检查通常会运行 40 到 70 次搜索。耗时取决于你的智能体，以及你选了多少个地区。

## 隐私

技能文件夹里只有说明。你的想法、证据和排行榜保存在你选择的工作区文件夹中（默认 `./ideas-lab`），绝不会放在技能内部。仓库的 `.gitignore` 会屏蔽工作区文件，避免你意外公开自己的想法。检查过程中，智能体被要求绝不注册任何服务、登录、联系任何人或花钱。

<a id="limits"></a>
## 局限

- 它的效果取决于你的智能体的搜索工具。搜索能力弱会得到更多 UNKNOWN 结论，这才是诚实的结果。
- 它检查的是市场是否还有你的位置。它不证明需求存在，不估算市场规模，也不测试付费意愿。SURVIVES 的意思是“值得验证”，而不是“动手做吧”。
- 厂商的说法只按说法记录。功能页面能证明产品存在，但不能证明它好用。

## 仓库结构

```text
skills/kill-or-build/
  SKILL.md                  智能体遵循的流程
  scripts/kob.py            init / new / log / edit / verdict / board（仅使用标准库）
  templates/                idea.md, check.json, report.md
  references/
    kill-check.md           查询层级、标记定义、切入点规则
    evidence-rules.md       什么算证据，以及如何记录
    regions/                global, us, uk-eu, mena, latam, india, sea, africa, _template, discovery
tests/test_kob.py           结论逻辑测试
examples/                   三次真实运行及其全部文件
docs/INSTALL.md             各智能体的安装指南
docs/USAGE.md               使用指南
.claude-plugin/             Claude Code 插件和插件市场
```

## 参与贡献

**第一次来？** 先读 [CONTRIBUTING.md](../../CONTRIBUTING.md)，再挑一个 [good first issue](https://github.com/ahmedelakkad/kill-or-build/labels/good%20first%20issue)。地区包和翻译不需要会 Python。

- **地区包**是最有用的贡献。复制 `references/regions/_template.md`，填入你亲自核实过的本地来源；每个 URL 都必须能打开。需要登录或会拦截普通抓取的来源，标记为 `browser only`。然后提交 PR。
- **修改结论逻辑**需要在 `tests/test_kob.py` 中添加测试。在仓库根目录用 `python3 -m unittest discover -s tests` 运行测试套件。
- **翻译：**英文 README 是源文件。译文放在 `docs/readme/` 中，可能落后于英文版。欢迎修正和新增语言。请保持命令、代码块和链接不变，因为 `tests/test_readme_translations.py` 会检查它们。
- **Bug 报告**如果附上想法文件夹（`searches.csv`、`evidence.csv`、`check.json`、`verdict.json`）会最有帮助。请先删除任何私密内容。

## 状态

**v0.7.0**（[更新日志](../../CHANGELOG.md)）用买家的语言做市场检查，给出结论并生成排行榜。每个结论都会列出计入的竞争对手，附链接、价格和使用情况。拥挤的市场得到 CROWDED 而不是 KILL。现在它会深挖竞争对手的客户仍在抱怨什么，把这些痛点变成角度，并把最好的两个作为独立想法检查，同时附带下一步测试和一个可选的、有证据支持的创始人优势。它会针对每个想法询问你拥有什么，包括你是否已经能接触到买家，并标出任何以此为前提的下一步测试。SURVIVES 必须靠实力获得：完成核心任务的竞争对手即使缺少你的额外功能也会计入；只要你的买家能用，全球性工具也会计入。八个地区包：global、美国、英国和欧盟、中东北非、拉丁美洲、印度、东南亚和非洲。可以用 `npx skills` 安装，也可以作为 Claude Code 插件或 Gemini CLI 扩展安装。下一步是深度验证阶段，涵盖需求证据和付费意愿。之后是真实世界测试阶段，通过标准会在测试前写好。

## 致谢

kill-or-build 借鉴了以下开源想法验证工具和创始人技能中的思路。我们研究了它们的工作方式，并用自己的话重写了这些思路。没有复制任何文本或代码。感谢它们的作者。

| 项目 | 我们借鉴了什么 | 许可证 |
|---|---|---|
| [alinaqi/ideavalidator](https://github.com/alinaqi/ideavalidator) | 由脚本检查的具名淘汰标记，优先级为 KILL > UNKNOWN > PIVOT；淘汰需要不止一个来源；按想法原本的表述打分，把更大的想法作为相邻机会暂放；每次淘汰都附一个重新审视的触发条件 | MIT |
| [Latifox/find-me-saas](https://github.com/Latifox/find-me-saas) | 快速检查只能排除一个想法，不能确认它；每个想法一个文件夹，用 `pivot_of` 相互链接；一个根据文件重新计算结果的脚本 | MIT |
| [MaxKmet/idea-validation-agents](https://github.com/MaxKmet/idea-validation-agents) | find-me-saas 所基于的原始项目 | MIT |
| [ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill) | 针对主导方案、先例失败和监管的预检；至少换 3 种说法搜索之后，才能称某处为空白；数字上标注 `[Estimate]` 和 `[Assumption]` | MIT |
| [bucabay/saas-idea-hunt](https://github.com/bucabay/saas-idea-hunt) | 记录人们做了什么，而不是说了什么；一份证据台账，每行都有 URL、日期和一句简短引文 | MIT |
| [datou202307-design/trend-opportunity-radar](https://github.com/datou202307-design/trend-opportunity-radar) | 搜索失败不等于空白市场；先有覆盖面，再谈信心 | MIT |
| [EmanuelVogt/skills](https://github.com/EmanuelVogt/skills) | 来自 grill-my-idea：拥挤市场规则、tarpit 列表、当地语言查询模板，以及把路演内容和抓取的页面当作不可信数据 | MIT |
| [AndyShaman/premortem](https://github.com/AndyShaman/premortem) | 防止误杀的反向事前验尸 | MIT |
| [tomburgerch/tomahawkvc-startup-toolkit](https://github.com/tomburgerch/tomahawkvc-startup-toolkit) | 先攻击想法，再做评判；强制提出反方意见 | MIT |
| [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) | “未找到”胜过猜测；给过期数据加标记；用 evals 测试技能 | MIT |
| [submato/startup-failure-diagnosis-skill](https://github.com/submato/startup-failure-diagnosis-skill) | 平台捆绑和 AI 同质化这两个问题（仅借鉴概念，未复用任何文件） | Apache-2.0 |
| [nmsavaliya/claude-startup-validator](https://github.com/nmsavaliya/claude-startup-validator) | 直接、间接、相邻和 DIY 四类竞争对手 | MIT |
| [wolulabs/hermes-founder-os](https://github.com/wolulabs/hermes-founder-os) | 弱差异化列表（“更便宜”“用了 AI”“一体化”都不算切入点） | MIT |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 对单薄的搜索结果保持谨慎：标记仅来自摘要的说法，每家公司只算一次 | MIT |

附有许可证说明的同一份列表见 [NOTICE.md](../../NOTICE.md)。

## 许可证

MIT。参见 [LICENSE](../../LICENSE)。
