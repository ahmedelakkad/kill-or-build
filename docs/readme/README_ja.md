<!-- Translated from README.md. The English README is the source of truth. -->
<div align="center">

<img src="../assets/logo.svg" alt="kill-or-build のロゴ：却下を表す赤いバツと、開発を表す緑のチェック" width="140">

# kill-or-build

**そのビジネスアイデアに時間をかける価値はありますか。作る前に確かめましょう。**

AI エージェントが現地の人のように市場を調べます。競合ごとのリンクと価格、すでに同じことをしているプラットフォーム、<br />
妨げになりうるルール、誰も応えていない隙間まで。そして AI ではなくスクリプトが判断します。進めるか、隙間に方向転換するか、さらに深掘りするか、見送るかです。

[![GitHub stars](https://img.shields.io/github/stars/ahmedelakkad/kill-or-build?style=flat-square&logo=github)](https://github.com/ahmedelakkad/kill-or-build/stargazers)
[![Tests](https://img.shields.io/github/actions/workflow/status/ahmedelakkad/kill-or-build/tests.yml?branch=main&style=flat-square&label=tests)](https://github.com/ahmedelakkad/kill-or-build/actions/workflows/tests.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white)](../../docs/INSTALL.md#before-you-start)
[![skills.sh](https://img.shields.io/badge/skills.sh-listed-6e40c9?style=flat-square)](https://skills.sh/ahmedelakkad/kill-or-build/kill-or-build)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-30a46c?style=flat-square)](../../CONTRIBUTING.md)

<sub>[English](../../README.md) · [简体中文](README_zh.md) · **日本語** · [한국어](README_ko.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [Français](README_fr.md) · [Deutsch](README_de.md) · [Русский](README_ru.md) · [Türkçe](README_tr.md) · [العربية](README_ar.md) · [Bahasa Indonesia](README_id.md) · [हिन्दी](README_hi.md)</sub>

<a href="../../docs/INSTALL.md"><img alt="はじめる" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="../../docs/USAGE.md"><img alt="使い方ガイド" src="https://img.shields.io/badge/Usage%20guide-30A46C?style=for-the-badge" height="40"></a>

<img src="../../docs/assets/demo.gif" alt="kill-or-build demo" width="820">

</div>

kill-or-build は、アイデアに本腰を入れる前に市場調査をしてくれるエージェントスキルです。エージェントは現地の買い手と同じやり方で、その人たちの言語で検索し、競合ごとにリンク、価格、使われている兆しを記録します。買い手がすでに使っているプラットフォームにその機能があるか、1 社が市場を握っていないか、ルールで阻まれないか、満たされていない隙間がどこにあるかを確かめます。そのうえで、小さな Python スクリプトがその証拠から判定を出します。だから答えが AI の気分に左右されません。すべてのアイデアが 1 つのリーダーボードに並ぶので、複数をまとめて比べられます。

新しいアイデアの見極め、アイデアのリストの比較、すでに運営しているプロダクトの競合調査、混んでいる市場での隙間探し、進出前の国のチェックに使えます。ほかの使い方は、下の「ほかの使い道」にあります。

アイデアが却下されるのは、確かな証拠があるときだけです。競合がいるだけでは決して足りません。混んでいる市場は CROWDED（お金を払う人がいるので、あなたには強みかより良いアングルが必要）となります。そのうえで、競合の顧客がいまも不満に思っていることを掘り下げ、その不満を新しいアングルに変え、有力なものをそれ自体ひとつのアイデアとして確認し、作る前に試せる安上がりなテストを 1 つ示します。混んでいる市場でも、隙間の証拠があれば PIVOT になります。

Hermes Agent、Claude Code、Codex、OpenCode、Gemini CLI、Cursor、GitHub Copilot のほか、`SKILL.md` を読み、Web を検索し、Python を実行できるエージェントならどれでも動きます。

```bash
npx skills add ahmedelakkad/kill-or-build
```

Claude Code では、プラグインとしてもインストールできます。

```text
/plugin install kill-or-build --marketplace ahmedelakkad/kill-or-build
```

あとはエージェントにこう頼むだけです。

```text
kill-or-build: 英国のフリーランス向け請求書督促サービス
```

初めての方へ。[インストールガイド](../../docs/INSTALL.md)では対応しているすべてのエージェントを説明しています。結果の読み方は[使い方ガイド](../../docs/USAGE.md)を参照してください。

---

## なぜ新しいアイデア検証ツールなのか

多くのアイデア検証ツールは、LLM にアイデアを 10 点満点で採点させます。こうした点数は甘くなりがちです。ほぼすべてが 7 点か 8 点になり、競合の状況は平均の中に埋もれてしまいます。kill-or-build は逆のやり方をとります。アイデアを却下しようとし、検索でも却下できなかった場合にだけ生き残ります。

| 一般的な検証ツール | kill-or-build |
|---|---|
| LLM が 10 点満点で採点する | 点数はありません。記録された証拠からスクリプトが判定を計算します |
| 「競合がいくつかあります」 | 同じ買い手に同じ用途で売っている、稼働中の競合を数えます。1 社につき 1 件です |
| 英語で検索する | 買い手の言語で、現地のマーケットプレイス、アプリストア、求人サイト、資金調達ニュースまで検索します |
| 検索の失敗を「競合なし」と読む | 失敗またはブロックされた検索は「不明」として扱い、空いている市場とは見なしません |
| 混んでいる市場は終わり | 混んでいれば CROWDED です。需要は証明済みで、どこに余地があるかを示します。顧客がいまも不満に思っていることを見つけ、そこから出てきたアングルを確認し、決着をつける安上がりなテストも示します。満たされていないセグメントの証拠があれば PIVOT です |
| あなたに同調する | すべての KILL に、逆プレモーテムと、その判定に対する最も強い反論が必要です |
| あなたが誰かを推測する | あなたや会社が実際に何を持っているかを尋ね、決して推測しません。実証済みの強み（顧客、仕入れ先、オーディエンス）は順位に反映しますが、判定は曲げません |

## 仕組み

```text
あなたのアイデア
   │
   ▼
1. ヒアリング  最大 5 つの簡単な質問：誰が払うか、どんな用途か、どの地域か、何を持っているか
   │
   ▼
2. 検索        グローバルの基本検索 + リージョンパックを、各地域の言語で
   │           レイヤー：競合、代替手段、回避策、プラットフォーム、
   │                     マーケットプレイス、資金調達、失敗例、規制
   ▼
3. 記録        evidence.csv  (すべての競合、価格、採用の兆候を URL 付きで)
   │           searches.csv  (すべてのクエリと取得。失敗も含む)
   ▼
4. 評価        check.json：証拠 id を引用したキルフラグ、切り口、
   │           創業者の強み、次のテスト、プレモーテム、反対意見
   │           混んでいる場合：顧客に残る不満 → アングル 3〜5 個
   │                           → 上位 2 つを独立したアイデアとして確認
   ▼
5. 計算        kob.py verdict  →  KILL / PIVOT / CROWDED / UNKNOWN / SURVIVES
   │
   ▼
6. 順位付け    kob.py board    →  LEADERBOARD.md
```

検索と読み込みはエージェントが行います。判定はスクリプトが行うので、話の持っていき方で判定を甘くすることはできません。

## 判定

| 判定 | 意味 | 次にやること |
|---|---|---|
| **KILL** | 致命的な障害が出典付きで確認された。買い手が使うプラットフォームがすでに提供している、1 社がその用途を押さえている、越えられない規制がある、または製品ではなく労働である | アーカイブし、何があれば見直すかをメモしておく |
| **PIVOT** | 混んでいる、または 1 社が押さえているが、1 つのセグメントが満たされていない証拠がある | 次のテストを実行してから、絞り込んだアイデアをチェックする |
| **CROWDED** | 実際の顧客を持つ稼働中の競合が十分にいる。買い手はすでにお金を払っているので市場はあるが、満たされていないセグメントは見つからなかった | 終わりではない。まず不満とアングルを見る：アングルにはそれぞれ独自の判定が付く。そのうえで次のテストを実行し、あなたの強みやアングルが本物か確かめる。合格したときだけ作る |
| **UNKNOWN** | 判定を左右する情報がネット上で見つからず、あなたからもまだ聞いていない。合格ではない | 尋ねられた質問に答える。自分で調べられることは、ここには残りません |
| **SURVIVES** | 検索を一通りカバーし、何も却下に至らなかった | より深い検証と買い手との対話へ進む。「GO」ではない |
| **INCOMPLETE** | 証拠ファイルが欠けているか、形式が正しくない | エージェントがファイルを直し、判定をやり直す |

エージェントが書いたすべてのファイル付きの実際の実行例を3つ、[examples](../../examples/README.md) に載せています。3つとも CROWDED で、それぞれに顧客がいまも抱えている不満と、独立したアイデアとして確認した 2 つのアングルが付いています。

### キルフラグ

| ハードフラグ | 確認される条件 |
|---|---|
| `platform_native` （却下になる） | 買い手がすでにお金を払っているプラットフォームが、これを一般提供の機能として出している。公式ページ 1 つで十分 |
| `saturated` （CROWDED になり、却下にはならない） | 同じ買い手に売っている稼働中の直接競合が 5 社以上あり、少なくとも 1 社に実際の採用実績がある。スクリプトが計算する |
| `dominant_incumbent` （却下になる） | この買い手のこの用途を、1 社がはっきり押さえている。異なるドメインの出典が 2 つ必要 |
| `done_for_you_labour` （却下になる） | 売上がソフトウェアではなく、創業者の作業時間に比例して伸びる |
| `regulatory_blocker` （却下になる） | 免許が必要、または禁止規制があり、創業者が現実的に越えられない |

ソフトフラグはリーダーボードに警告として表示されますが、却下にはなりません：`tarpit`、`precedent_failure`、`platform_dependency`、`ai_commodity`、`unreachable_buyer`。

しきい値はワークスペースごとに変更できます。[設定](../../docs/USAGE.md#configuration)を参照してください。

## 地域

グローバルの基本検索は常に実行されます。リージョンパックは、現地の言語、検索の言い回し、プラットフォーム、マーケットプレイス、入札ポータル、求人サイト、資金調達の情報源を追加します。

| パック | 対象 | 言語 |
|---|---|---|
| `global` | 常に有効 | en |
| `us` | アメリカ | en |
| `uk-eu` | 英国、ドイツ、フランス、スペイン、イタリア、オランダ、アイルランド、スウェーデン、ポーランド | en, de, fr, es |
| `mena` | 湾岸協力会議 (GCC) 諸国、エジプト、ヨルダン | en, ar |
| `latam` | ブラジル、メキシコ、アルゼンチン、コロンビア、チリ、ペルー | pt, es, en |
| `india` | インド | en, hi, hi-latn |
| `sea` | インドネシア、フィリピン、ベトナム、タイ、マレーシア | en, id, vi, th, ms, tl |
| `africa` | ナイジェリア、ケニア、南アフリカ | en, sw |

ほかの地域が必要ですか？そのまま頼んでください。たとえば「日本で調べて」や `--regions jp` です。エージェントは `references/regions/discovery.md` に沿って、その地域のパックの下書きをワークスペースに作ります。下書きは確認して再利用できます。良いパックはプルリクエストで歓迎します。

## 得られるもの

アイデアごとに、ワークスペース内に専用のフォルダーが作られます。

```text
ideas-lab/
├── config.json              地域、タイムゾーン、しきい値、創業者プロフィール
├── LEADERBOARD.md           すべてのアイデアのランキング
├── regions/                 エージェントが下書きしたリージョンパック
└── ideas/invoice-chasing-for-uk-freelancers/
    ├── idea.md              アイデア、前提、ステータス
    ├── searches.csv         すべてのクエリと取得、ステータス付き
    ├── evidence.csv         すべての競合、価格、兆候、URL と日付付き
    ├── check.json           フラグ、切り口、プレモーテム、反対意見
    └── verdict.json         計算された判定
```

チャットには短いレポートも届きます。判定と、最も強い 3 つの証拠を示します。証拠とは、リンクと価格付きで名前を挙げた競合のことです。切り口を挙げるか、切り口がない理由を説明します。そして、何があれば判定が変わるかを示します。

## ほかの使い道

判定が答える問いは 1 つだけです。このアイデアに時間をかける価値はあるか。ただし、その裏にある調査は出典付きの市場スキャンです。現地の言語で行われ、すべての競合がリンク、価格、採用の兆候とともに記録されます。そのため、新しいアイデア以外にも役立ちます。

| 用途 | エージェントへの頼み方 | 読むところ |
|---|---|---|
| すでに運営しているプロダクトの**競合マップ** | `kill-or-build: <your product> for <buyer> in <region>` | `evidence.csv`：すべての競合を URL、価格、採用状況付きで。判定は無視してよい |
| **新しい国への進出** | `... same product, check Germany and France` | 地域ごとの競合と、現地のプラットフォームがすでにその用途をカバーしているか |
| **機能を作る前に** | `kill-or-build: <feature> as a product for <buyer>` | `platform_native` フラグ：買い手が使っているプラットフォームにすでに組み込まれていないか |
| **価格調査** | 通常どおりチェックを実行する | 競合ごとの `price` 列 |
| **他人のアイデアの選別**（ピッチ、クライアントの依頼、ハッカソンの応募作） | 自分のアイデアと同じ | 判定、証拠、反対意見 |
| **市場を継続的にウォッチする** | 古くなったと表示されたら `re-check <idea>` | 新しい証拠と判定。比較できるよう、古い `evidence.csv` のコピーを残しておく |

需要、市場規模、支払い意欲は測りません。[制限事項](#limits)を参照してください。

## 必要なもの

- Web 検索ツールを持つエージェント。ページ取得ツールやブラウザーがあると便利ですが、必須ではありません。
- Python 3.8 以降。`timezone` を設定する場合は 3.9 以降。標準ライブラリだけを使うので、pip でのインストールも API キーも不要です。
- Node.js。`npx skills` でインストールする場合のみ必要です。

1 つのアイデアをフルにチェックすると、通常 40 から 70 回の検索を行います。かかる時間は、エージェントと選んだ地域の数によって変わります。

## プライバシー

スキルのフォルダーには手順書しか入っていません。アイデア、証拠、リーダーボードは、あなたが選んだワークスペースのフォルダー（デフォルトは `./ideas-lab`）に保存され、スキルの中には置かれません。リポジトリの `.gitignore` がワークスペースのファイルを除外するので、うっかりアイデアを公開してしまうことはありません。チェック中、エージェントには、何かに登録すること、ログインすること、誰かに連絡すること、お金を使うことを一切しないよう指示しています。

<a id="limits"></a>
## 制限事項

- 結果の質はエージェントの検索ツール次第です。検索が弱いと UNKNOWN の判定が増えますが、それが正直な結果です。
- 確かめるのは、市場にあなたが入る余地があるかどうかです。需要の証明、市場規模の推定、支払い意欲のテストは行いません。SURVIVES は「検証する価値がある」という意味で、「作ろう」という意味ではありません。
- ベンダーの主張は主張として記録します。機能ページはプロダクトが存在することを示すだけで、それが機能することまでは示しません。

## リポジトリ構成

```text
skills/kill-or-build/
  SKILL.md                  エージェントが従う手順
  scripts/kob.py            init / new / log / edit / verdict / board（標準ライブラリのみ）
  templates/                idea.md, check.json, report.md
  references/
    kill-check.md           クエリのレイヤー、フラグの定義、切り口のルール
    evidence-rules.md       何が証拠になるか、どう記録するか
    regions/                global, us, uk-eu, mena, latam, india, sea, africa, _template, discovery
tests/test_kob.py           判定ロジックのテスト
examples/                   実際の実行例3つとその全ファイル
docs/INSTALL.md             エージェントごとのインストールガイド
docs/USAGE.md               使い方ガイド
.claude-plugin/             Claude Code のプラグインとマーケットプレイス
```

## コントリビュート

**初めての方へ：** [CONTRIBUTING.md](../../CONTRIBUTING.md) を読んで、[good first issue](https://github.com/ahmedelakkad/kill-or-build/labels/good%20first%20issue) から 1 つ選んでください。リージョンパックと翻訳には Python は要りません。

- **リージョンパック**が最も役に立つ貢献です。`references/regions/_template.md` をコピーし、自分で確認した現地の情報源で埋めてください。すべての URL が開ける必要があります。ログインが必要な情報源や、普通の取得をブロックする情報源には `browser only` と付けてください。そのうえで PR を作成してください。
- **判定ロジックの変更**には、`tests/test_kob.py` にテストが必要です。リポジトリのルートで `python3 -m unittest discover -s tests` を実行してテストスイートを回してください。
- **翻訳：** 英語の README が原文です。翻訳は `docs/readme/` にあり、原文より古い場合があります。修正や新しい言語の追加を歓迎します。`tests/test_readme_translations.py` がチェックするので、コマンド、コードブロック、リンクは変えないでください。
- **バグ報告**は、アイデアのフォルダー（`searches.csv`、`evidence.csv`、`check.json`、`verdict.json`）を添えてもらえると最も助かります。先に個人的な情報は削除してください。

## ステータス

**v0.7.0**（[変更履歴](../../CHANGELOG.md)）では、買い手の言語での市場チェック、判定、リーダーボードを提供しています。各判定には、数えた競合がリンク、価格、利用実績つきで載ります。混んでいる市場は KILL ではなく CROWDED となります。さらに、競合の顧客がいまも不満に思っていることを掘り下げ、その不満をアングルに変え、上位 2 つを独立したアイデアとして確認したうえで、次のテストと、任意で証拠付きの創業者の強みを示します。アイデアごとに、すでに買い手に届く手段があるかどうかも含めて、あなたが何を持っているかを質問し、それを前提にした次のテストには印を付けます。SURVIVES は実力で勝ち取るものです：中核の仕事をこなす競合は、あなたの追加機能がなくても数えられ、グローバルなツールも買い手が使えるなら数えられます。地域パックは8つ：global、米国、英国とEU、MENA、中南米、インド、東南アジア、アフリカ。`npx skills` でも、Claude Code のプラグインや Gemini CLI の拡張機能としてもインストールできます。次は、需要の証拠と支払い意欲を扱う深い検証のステージです。その後に、合格基準をテスト前に書いておく実地テストのステージが続きます。

## クレジット

kill-or-build は、以下のオープンソースのアイデア検証ツールや創業者向けスキルのアイデアをもとにしています。仕組みを調べ、アイデアを自分たちの言葉で書き直しました。テキストやコードはコピーしていません。作者の皆さんに感謝します。

| プロジェクト | 取り入れたもの | ライセンス |
|---|---|---|
| [alinaqi/ideavalidator](https://github.com/alinaqi/ideavalidator) | スクリプトがチェックする名前付きのキルフラグと、KILL > UNKNOWN > PIVOT という優先順位。却下には複数の出典が必要。アイデアは示されたとおりに評価し、より大きなアイデアは隣接する機会として取っておく。却下ごとに見直しのきっかけを決める | MIT |
| [Latifox/find-me-saas](https://github.com/Latifox/find-me-saas) | 素早いチェックはアイデアを外すことはできても、通すことはできない。アイデアごとに 1 フォルダーで、`pivot_of` でつなぐ。ファイルから結果を再計算するスクリプト | MIT |
| [MaxKmet/idea-validation-agents](https://github.com/MaxKmet/idea-validation-agents) | find-me-saas のもとになったオリジナルのプロジェクト | MIT |
| [ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill) | 支配的なソリューション、過去の失敗例、規制の事前チェック。空白と判断する前に少なくとも 3 回言い換えて検索する。数値に `[Estimate]` と `[Assumption]` のラベルを付ける | MIT |
| [bucabay/saas-idea-hunt](https://github.com/bucabay/saas-idea-hunt) | 人が言ったことではなく、したことを記録する。各行に URL、日付、短い引用を持つ証拠台帳 | MIT |
| [datou202307-design/trend-opportunity-radar](https://github.com/datou202307-design/trend-opportunity-radar) | 検索の失敗は空いている市場ではない。確信より先にカバー範囲 | MIT |
| [EmanuelVogt/skills](https://github.com/EmanuelVogt/skills) | grill-my-idea から：混んでいる市場のルール、tarpit のリスト、現地語のクエリテンプレート、ピッチや取得したページを信頼できないデータとして扱うこと | MIT |
| [AndyShaman/premortem](https://github.com/AndyShaman/premortem) | 誤った却下を防ぐ逆プレモーテム | MIT |
| [tomburgerch/tomahawkvc-startup-toolkit](https://github.com/tomburgerch/tomahawkvc-startup-toolkit) | 判定の前にアイデアを攻撃する。反対意見を必須にする | MIT |
| [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) | 推測より「見つからなかった」の方がよい。古いデータにフラグを付ける。evals でスキルをテストする | MIT |
| [submato/startup-failure-diagnosis-skill](https://github.com/submato/startup-failure-diagnosis-skill) | プラットフォームへのバンドルと AI のコモディティ化という問い（概念のみで、ファイルは再利用していない） | Apache-2.0 |
| [nmsavaliya/claude-startup-validator](https://github.com/nmsavaliya/claude-startup-validator) | 直接、間接、隣接、DIY という競合の分類 | MIT |
| [wolulabs/hermes-founder-os](https://github.com/wolulabs/hermes-founder-os) | 弱い差別化のリスト（「安い」「AI を使う」「オールインワン」は切り口ではない） | MIT |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 薄い検索結果には注意する：スニペットだけに基づく主張に印を付け、各社は 1 回だけ数える | MIT |

ライセンスに関する注記付きの同じリストは [NOTICE.md](../../NOTICE.md) にあります。

## ライセンス

MIT。[LICENSE](../../LICENSE) を参照してください。
