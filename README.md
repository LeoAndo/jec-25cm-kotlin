# Kotlin演習 — 授業用教材

JEC（25CM）の「Kotlin演習」で使う教材です。**1コマ90分**、**全15コマ**の授業を想定しています。

**受講生は Java と Swift を学習済みで、Kotlinを初めて書きます。** 純KotlinのK01では、JavaやSwiftで知っている書き方と比べてKotlinの文法を学びます。Android系のA01〜A05では、Kotlinでアプリを作り、操作と画面の変化を確かめます。A05は、自分の絵でパン図鑑を作る任意課題です。予習なしで、授業内の操作・確認・ミニ練習まで進められる構成です。

単元は2系統あります。前半は IntelliJ IDEA でコンソールアプリを書く**純Kotlin系（`K01` の1単元だけ）**、後半は Android Studio でアプリを作る**Android系（`A01`〜）**です。使うIDEが単元によって変わるので、教科書とサイドバーでは、いまどちらのIDEを開くのかを必ず先に書きます。

## 教科書一覧

- [K01：HelloKotlin — Kotlinを動かしてみよう](docs/hello-kotlin/index.html)
- [完成プロジェクト（K01HelloKotlin）](docs/hello-kotlin/downloads/K01HelloKotlin.zip)
- [共通資料：授業を始めるまでの準備（教材の受け取りから使うアプリの確認まで）](docs/common/setup.html)
- [共通資料：提出課題とAPKの作り方（自分で作ったアプリを1つ選んで提出する）](docs/common/apk.html)
- [共通資料：ちがうAndroid Studioのバージョンで進めるとき](docs/common/other-versions.html)
- [共通資料：困ったとき（エラーの調べ方）](docs/common/help.html)
- [教員用：K01HelloKotlinの授業の進め方・確認項目](teacher/hello-kotlin/index.html)
- [A01：HelloAndroid — Kotlinで画面を動かそう](docs/hello-android/index.html)
- [A01の完成プロジェクト](docs/hello-android/downloads/A01HelloAndroid.zip)
- [教員用：A01HelloAndroidの授業の進め方・確認項目](teacher/hello-android/index.html)
- [A02：CalcGame — 計算ゲームを作ろう](docs/calc-game/index.html)
- [A02の完成プロジェクト](docs/calc-game/downloads/A02CalcGame.zip)
- [教員用：A02CalcGameの授業の進め方・確認項目](teacher/calc-game/index.html)
- [A03：GithubSearch — GitHubのリポジトリを検索しよう](docs/github-search/index.html)
- [A03の完成プロジェクト](docs/github-search/downloads/A03GithubSearch.zip)
- [教員用：A03GithubSearchの授業の進め方・確認項目](teacher/github-search/index.html)
- [A04：FunnyCamera — カメラにキャラクターを重ねよう](docs/funny-camera/index.html)
- [A04の完成プロジェクト](docs/funny-camera/downloads/A04FunnyCamera.zip)
- [教員用：A04FunnyCameraの授業の進め方・確認項目](teacher/funny-camera/index.html)
- [任意課題 A05：MiniGuide — 自分の絵でパン図鑑を作ろう](docs/mini-guide/index.html)
- [A05の完成プロジェクト](docs/mini-guide/downloads/A05MiniGuide.zip)
- [教員用：A05MiniGuideの進め方・確認項目](teacher/mini-guide/index.html)

**K01は、全6コマぶん（`ex01`〜`ex11`）の教科書と教員用ガイドがそろっています。** 教科書は `docs/hello-kotlin/index.html` の1冊です。Android系はA01（STEP 00〜13）とA02（STEP 00〜14）の各2コマぶんの教科書・教員用ガイド・配布登録がそろっています。A03（STEP 00〜18）の3コマぶんも登録済みです。A04（STEP 00〜14）の2コマぶんもそろい、全15コマを登録済みです。

### 開き方

教員はこのリポジトリをダウンロードした後、Finderで `docs/hello-kotlin/index.html` をダブルクリックし、ブラウザで開きます。GitHub上のHTMLファイルはソース表示になるため、ローカルで開いてください。教材の本文・操作機能は外部ライブラリを使わず、オフラインで利用できます。IntelliJ IDEAとAndroid Studioの初回準備・ビルドと、公式資料の閲覧にはインターネット接続が必要です。

ブラウザの印刷（macOS：`⌘ P`）で、教材を紙やPDFに出力できます。チェック欄は自分の進み具合を確認するためのものです。教員への提出・送信は行いません。

### 学生への配布

教材ZIPは、これまでどおりGoogle Drive・Google Classroomで学生に配布します。教員は非公開の[教材リリース](https://github.com/LeoAndo/jec-25cm-kotlin/releases)から原本ZIPを取得し、配布済みの版と対応させます。学生にはGitHub ReleasesのURLを案内しません。ファイル名には `kotlin-student-materials-2026-09-23-a81c6585fd87.zip` のように版の日付とコミットIDの先頭12文字が入り、展開してできるフォルダも同じ名前になります。同じ日の別コミットから作った版でも名前が分かれ、同じ場所に展開しても混ざりません。

**授業で指定するときは、日付と末尾の12文字をセットで示します。** Google Classroomの投稿にもその日のZIP名を載せ、学生は開く前にフォルダ名と照合します。同じコミットから作り直したZIPは同じ名前になります。過去の公開版の検出は版タグで行い、日付だけの旧ZIP名もリリーススクリプトの入力として引き続き受け付けます。

展開後、はじめて授業を受ける学生は [共通資料：授業を始めるまでの準備](docs/common/setup.html) をブラウザで開き、上から順に準備します（同梱の `はじめに.txt` でも、単元一覧より前に案内しています）。準備が済んだら、その日の単元の教科書（第1回なら `docs/hello-kotlin/index.html`）をブラウザで開きます。完成プロジェクトは、展開済みの見本として配布物の `samples` フォルダと、各単元の `docs/<スラッグ>/downloads/` のZIPに入っています。ただし、教科書・共通資料・`はじめに.txt`・リリースノートからは案内しません（「授業用教科書の基本方針」13）。

学生用ZIPには `docs` 一式と、展開済みの完成プロジェクト（`samples`）、開き方・版情報を収録します。**日本語と9言語（英語・中国語（簡体）・台湾華語（繁体字）・韓国語・スペイン語（中南米）・アラビア語・広東語（繁体・香港）・ミャンマー語・モンゴル語）で配布します**。9言語はすべて `config/i18n.json` で `distribute: true` に設定されています（「多言語展開」）。展開してできたフォルダの中身は、言語を選ぶ入口の `index.html` と `docs` / `samples` / `はじめに.txt` / `VERSION.json` の5つです。各言語の教科書は `docs/<言語コード>/` に入り、入口と `はじめに.txt` にも各言語の案内が付きます。

`teacher` フォルダと、教員が確認に使うひな形（`Panda2KotlinEmptyViewsActivity` / `Quail4KotlinEmptyViewsActivity`）は収録しません。GitHubが自動で表示する **Source code (zip)** はリポジトリ全体のため、学生用ZIPには使いません。リポジトリはprivateで運用し、教員用ファイルとGitHub Releasesはアクセス権のある教員・作業者だけが利用します。Web版の教科書はGitHub Pagesで公開します。

授業中は教員が指定した版を使います。授業ごとの案内には、Google Drive・Google Classroomで配布するZIP名と、必要に応じて版が固定されたWeb教科書のURLを使ってください。更新版は別フォルダに展開し、学生自身のプロジェクトは上書きしません。

各単元で、学生自身が毎回IDEからプロジェクトを新規作成します（純Kotlin系は IntelliJ IDEA、Android系は Android Studio）。完成版は配布物に同梱しますが、教科書からは案内しません（「授業用教科書の基本方針」13）。作成先は `/Users/ユーザ名/Documents/Kotlin/<プロジェクト名>` です。

### 教科書をWebで読む

学生は [Web版の教科書](https://leoando.github.io/jec-25cm-kotlin/) を、スマートフォンやPCのブラウザで開けます。ログインは不要です。入口の「公開している版」には、公開日時の新しい順に最大5件を表示します。それ以前の版も、授業で案内された固定URLから開けます。版を選んだら、日本語の単元一覧からK01 → A01〜A04の順に開きます。任意課題はA05です。言語は教科書の中で切り替えます。授業では、教員がClassroomで案内する `versions/<教材の版>/docs/<単元>/index.html` の版が固定されたURLを使い、ページ上部の版表示を確認してください。PCでの演習や画像素材の利用、オフライン閲覧には、Google Drive・Google Classroomで配布する教材ZIPを使います。Web版の入口にはZIPダウンロードやGitHubの変更履歴へのリンクを設けません。

Web版は、privateリポジトリのGitHub Releasesで正式版として確定した教材ZIPとSHA-256から生成します。本文・翻訳・コード・画像はそのZIPを原本とし、Web用の入口と版表示を加えます。`main`へのpushやPRでは配信せず、手動の正式リリースに成功したあとにWeb版も更新します。

- 公開開始版は、導入時の最新正式版 `materials-2026.11.15-2eed25c9d51a` です。`config/web-publication.json` の `first_release` 以降の正式公開版を保持し、公開日時の新しい順に並べます。Draft・prereleaseと開始版より古い教材は対象外です。
- 過去版を自動削除しません。サイト全体が同設定の800 MBを超えると配信前に止めます。容量不足の場合も開始版を無断で変更せず、授業で使っているURLを確認してから対応を決めます。
- 版の入口には、日本語の単元と共通資料を表示します。入口での言語選択と入口専用JavaScriptは使いません。翻訳ページと教科書内の言語切替は維持します。以前の入口URLの `#language-ar` などは言語指定としては働かず、日本語の単元一覧が表示されます。翻訳ページへの直リンクは引き続き使えます。
- Web公開物は教科書・共通資料と、それに必要な画像・CSS・JavaScript・フォントです。教員用資料、APK、PDF、Android／Kotlinプロジェクト、プロジェクトZIPは含めません。リポジトリをprivateにしても、Pagesに配信した教科書・共通資料は誰でも閲覧できます。private化をWeb教材の閲覧制限としては扱いません。
- 対応するPCブラウザでは、メニューからこのサイトをアプリとして追加できます。追加は任意で、通常のブラウザでも同じ教材を読めます。Web版はオンライン閲覧を前提とし、アプリとして追加してもオフライン閲覧は保証しません。
- ステップのチェックは同じ端末・ブラウザ・教材の版で保存し、その版の言語間で共有します。別の版やPCとスマートフォンの間では共有・同期しません。ZIPで付けたチェックとも別になります。

入口には教科書と同じ同梱フォントを使います。Web用の表示は `scripts/web-assets/site.css`、言語選択は版の入口だけで動く `entrance.js` が担当します。本文や言語切替の処理はZIP内のものを使います。

### 15コマ計画

**この割り当ては仮です。実際のコマ数は授業の進み具合に合わせて見直します。** 1コマ90分、合計で全15コマです。

1〜6コマ目のK01では、コンソールで実行結果を確かめ、Java／SwiftとKotlinの書き方を見比べます。7〜15コマ目のAndroid単元では、アプリの実装とエミュレータでの動作確認に時間を使います。

| コマ | 単元 | 内容 | プロジェクト |
| --- | --- | --- | --- |
| 1–6 | K01 HelloKotlin | Kotlinの文法（前年度資料の §4〜§16 ＝ `ex01`〜`ex11`） | `K01HelloKotlin` |
| 7–8 | A01 HelloAndroid | KotlinでAndroidアプリを作る | `A01HelloAndroid` |
| 9–10 | A02 CalcGame | 停止・再開するタイマーと10問の計算ゲーム | `A02CalcGame` |
| 11–13 | A03 GithubSearch | 入力画面・固定データの一覧・Web API検索 | `A03GithubSearch` |
| 14–15 | A04 FunnyCamera | カメラのプレビュー・ドラッグ・合成画像の保存 | `A04FunnyCamera` |

15コマの通常授業に加え、希望する学生は任意課題 [A05 MiniGuide](docs/mini-guide/index.html) で好きなパン3種類を自分で描いて紹介する図鑑に取り組めます。通常提出は従来どおりAPK1本です。

K01の授業順は次のとおりです（2026-09-23、オーナー決定）。`exNN` は前年度資料との対応番号なので、授業順に合わせて付け替えません。

| コマ | 演習を進める順 |
| --- | --- |
| 1 | `ex01` 変数・数の型 |
| 2 | `ex02` Null安全 |
| 3 | `ex03` 関数 |
| 4 | `ex05` 条件式 → `ex06` 繰り返し → `ex04` クラス |
| 5 | `ex08` アクセサ → `ex09` data class → `ex07` 拡張関数 |
| 6 | `ex10` map → `ex11` lazy |

リストを作って読む操作を `map` より先に、クラスとプロパティをアクセサ・data classより先に置きます。前年度資料の節との対応は、下の「前年度の教材との関係」にあります。

**K01の全6コマ・11演習を、同じ教科書に掲載しています。** `docs/hello-kotlin/index.html` のSTEP 00〜35と教員用ガイドが対応し、`config/teaching-materials.json` の `packages`・`sources` には `ex01`〜`ex11` を登録しています。授業のコマ数を表す `sessions` は6のままです。

**純Kotlin系の単元は K01 の1つだけです。** K02以降は作りません。プロジェクトも `K01HelloKotlin` という1つのIntelliJ IDEAプロジェクトだけで、回を重ねるごとに `src/exNN/` のパッケージを足していきます。**単元ごとに別プロジェクトにしないのは、次の理由からです。**

- 1コマで書くコードは十数行です。毎回プロジェクトを作ると、90分のうち15〜20分がNew Projectウィザードの操作に消えます。
- 前の回に書いたコードが同じプロジェクトに並ぶので、学生がいつでも見返せます。
- 前年度の資料も、1つのプロジェクトにファイルを足していく形でした（「前年度の教材との関係」）。

**Android系（`A01`〜）は、いままでどおり単元ごとに別のAndroid Studioプロジェクトを作ります。** ウィザードでどの選択肢を選ぶかが教える対象そのものであること、そして `applicationId` が単元ごとに違い、1つのプロジェクトには同居できないためです。

**K01は6コマあり、1コマで複数の文法項目を扱う回があります。** 「1単元で導入する新概念は1つまで」（「基本方針」1、「単元の範囲の決め方」1）との関係は、下の「単元の範囲の決め方（全単元共通）」の「純Kotlin単元（K01）での新概念の数え方」にまとめています。

`config/teaching-materials.json` の `projects` には、教科書がそろったK01（6コマ）・A01（2コマ）・A02（2コマ）・A03（3コマ）・A04（2コマ）の計15コマを登録しています。登録と教科書・教員用ガイド・完成プロジェクト・配布ZIPをそろえ、`scripts/check-teaching-materials.py` で照合します。純Kotlin系（`kind` が `"kotlin-console"`）の単元は、扱う演習を **`packages`（配列）** に書きます（1つだけでも `["ex01"]` のように配列にします）。Android系（`kind` が `"android"`）の単元は、いままでどおり **`package`（文字列）** にKotlinパッケージ名を書きます。

### 提出課題

**学生は、自分で作ったAndroidアプリを1つ選び、アレンジを加えて、APKというファイルにして提出します。** 手順の詳細（コピーの取り方、アレンジの進め方、APKの作り方と見つけ方）は [共通資料：提出課題とAPKの作り方](docs/common/apk.html) にあります。ここには、この授業としての決めごとだけを書きます。

| 項目 | 決めごと |
| --- | --- |
| 選ぶ本数 | 1つ |
| 選べるもの | Android系の単元（`A01`〜）で、**学生自身が作ったプロジェクト** |
| 提出するもの | アレンジを加えたアプリのAPK（デバッグビルド） |
| 提出先 | この授業の Google Classroom（手順は [共通資料：提出課題とAPKの作り方](docs/common/apk.html) の7） |
| 締め切り | 授業で教員が案内します |

- **純Kotlin系（`K01HelloKotlin`）は対象外です。** IntelliJ IDEA で `fun main()` を実行するコンソールアプリで、Androidアプリではないため、APKにできません。選べるのはAndroid系の単元で作ったアプリだけです。
- **配布している完成プロジェクト（見本）をそのまま出しても、提出にはなりません。** 提出するのは、学生自身が授業で作ったプロジェクトに、学生自身がアレンジを加えたものです。完成プロジェクトは配布物に同梱しますが、教科書からは案内しません（「授業用教科書の基本方針」13）。
- **提出先は Google Classroom と決めて、教材にも書きます**（オーナーの判断、2026-09-25。#64）。教材の配布にも同じクラスを使っているので、学生は迷いません。**締め切りは年度や運用で変わるため教材には書かず**、授業で教員が案内します。
- 提出するのはデバッグビルドのAPKです。署名鍵の作成・リリースビルド・ストアへの公開は、この授業では扱いません。

**参照元の「Androidプログラミング1」は3つ提出ですが、この授業は1つです。** あちらはAndroidだけを扱う授業なので、学生が作るアプリの本数が多くなります。こちらはKotlinの文法から入るため、全15コマのうちAndroid系に使えるのは9コマ（`A01`〜`A04`）で、学生が授業中に作るAndroidアプリは4本です。母数が4本では、3つ選んでも「選ぶ」余地がほとんど残らず、1本あたりのアレンジも薄くなります。本数ではなくアレンジの中身を見る方針にして、1つに絞ります。

Android系には、通常授業のA01〜A04と任意課題のA05があります。提出時期は授業で案内し、その時点までに学生自身が作ったアプリから1つ選びます。

### 学生の提出APKを確認する（教員用）

提出APKの評価用コピーは、`~/Documents/jec-25cm-kotlin-verification-deliverables/student_apks` に置きます。提出先（Google Classroomなど）の原本は残してください。このフォルダはバックアップせず、再取得できるコピーと解析結果を置く場所です。APK、逆コンパイル結果、画面、ログ、個別講評、氏名・学籍番号との対応表は、Git・PR・issue・配布ZIP・外部解析サービスに含めません。

通常提出は上記の **APK1本** です。比較する教材版の `config/teaching-materials.json` で `kind: android` の単元だけを扱います。現在は `A01HelloAndroid`・`A02CalcGame`・`A03GithubSearch`・`A04FunnyCamera` と、任意で制作した `A05MiniGuide` が対象で、APKを作らない `K01HelloKotlin`（`kind: kotlin-console`）は対象外です。

新しく保管する分は、例えば次のように提出・単元・再提出を分けます。既に置いてあるAPKは移動・改名せず、その場所のまま解析できます。

```text
student_apks/
  submission-001/A01HelloAndroid/first/提出ファイル.apk
  submission-001/A01HelloAndroid/resubmission-01/提出ファイル.apk
  reviews/submission-001/A01HelloAndroid/run-001/
```

`submission-001` は管理用の仮IDです。学生との対応表が必要なら、このフォルダ内で教員だけが管理します。仮IDにしても画面やログに個人情報が残ることがあるので、匿名化済みとは扱いません。受領APKは改変せず、SHA-256で識別します。再評価も毎回新しい出力先に保存し、以前の結果を上書きしません。

AIエージェントには [提出APKの確認スキル](skills/review-student-apk/SKILL.md) を読み込ませ、例えば次のように依頼します。リポジトリ共通のファイルなので、エージェント固有のスキル登録は必須ではありません。

> `skills/review-student-apk/SKILL.md` を使い、指定したAPKを確認してください。対象はA01HelloAndroid、使用した教材は指定のリリースタグです。教材から変わった箇所、アレンジの助言、クラッシュがあれば原因と修正候補を、教員向けの根拠と学生への返却文にまとめてください。

情報収集だけを先に行う場合は、Python 3.11以上とGitが使える環境で、リポジトリ直下から次を実行します。APKのパス、教材のタグまたはコミット、出力先は対象に合わせて変えます。

```sh
python3 scripts/student-apk-review.py inspect \
  --apk "$HOME/Documents/jec-25cm-kotlin-verification-deliverables/student_apks/submission-001/A01HelloAndroid/first/提出ファイル.apk" \
  --project A01HelloAndroid \
  --baseline-ref '教材のタグまたはコミット' \
  --output "$HOME/Documents/jec-25cm-kotlin-verification-deliverables/student_apks/reviews/submission-001/A01HelloAndroid/run-001"
```

Android SDK Command-Line Toolsの `apkanalyzer` をPATHか `ANDROID_HOME` から探してManifest・リソース・DEXの証拠を集めます。見つからない場合は `--apkanalyzer /絶対パス/apkanalyzer` で指定できます。不足・失敗・タイムアウト・出力上限は結果に残します。教材版が不明の場合だけ `--baseline-ref HEAD --provisional` で暫定比較とします。比較commitを固定してその版のconfigを読み、Android以外・不明なkind・未知の単元は収集前に拒否します。出力先は新しいフォルダに限り、Gitリポジトリやworktree内も拒否します。

各出力ファイルの上限は10 MiBです。DEXの全体一覧は `dex-packages.txt` に記録します。比較版configのパッケージ名、APKのapplicationId、Manifestのアプリ・起動クラスを手がかりに、該当のパッケージで定義されたクラスの行を一覧の末尾まで確認し、`dex-app-classes.txt` に別途保存します。`evidence.json` の `commands.dex-packages.app_classes` で候補の範囲・件数・収集状態を確認できます。全体一覧が上限に達した場合も候補は保存され、全体の終了コードは一部未確認の `2` です。候補が見つからない場合は、名前を変更したAPKや難読化されたAPKも含め、アプリ側のクラスは未確認とします。

終了コード `0` は要求した静的情報の収集完了、`2` は一部未確認、`1` は引数解析後の入力・比較基準・出力先などのエラーです。CLI構文エラーも `2` ですが、この場合は収集を始めません。標準エラーと今回の `evidence.json` の有無・内容を確認してください。**収集成功は評価完了ではありません。** スクリプトが作った未評価テンプレートを、そのまま返却しません。

スキルに従って、比較版の教科書・教員用ガイド・Kotlin/XMLとAPKのリソース・DEX・動作を照合し、教員用 `report.md` と学生向け `feedback.md` を仕上げます。現教材はKotlin＋XML＋`findViewById`です。Kotlinの生成クラス・ラムダ・コルーチン・依存ライブラリの差は、そのまま学生の工夫とは扱いません。確定した変更、変更の可能性、未確認を分け、必要な場合だけソースや対象APKのビルドに対応する難読化のmappingを確認します。作者本人、制作過程、不正の有無はAPKから断定しません。

動作確認は指定AVD `jec_25cm_kotlin_Pixel 9a` と比較版の教員ガイドを使い、準備の10分上限やオーナーの作業を止めない規則は `AGENTS.md` §7に従います。A03の通信失敗・API制限とクラッシュは分けます。A04はVirtualSceneなど個人情報のない画像で、教材に沿ってプレビュー・加工・保存JPEGを確認します。本人や教室の撮影は不要です。

**文字色1か所の変更もアレンジとして扱い、変更量や機能数では評価しません。** 工夫を具体的に取り上げ、課題達成に必要な修正と任意の改善案を分けます。点数・合否の自動決定や依頼されていない送信は行わず、教員が返却文を確認してから学生へ伝えます。

### 学生のアレンジを活かす任意チャレンジ課題（教員用）

提出APKが増えた段階で、工夫の種類やつまずきを教材づくりに活かし、最終単元に任意チャレンジ課題を用意する方針です。題材は既習内容で取り組める発展を基本とし、このREADMEの「単元の範囲の決め方（全単元共通）」に従います。

傾向を整理するときは、対象の学生数・対象単元・確認できた変更・未確認の事項を区別します。同じ学生の複数APKや再提出を別人数に数えず、少数の事例を学生全体の傾向として一般化しません。教材へ反映するのは、個人が特定されない形に一般化した内容だけです。個別のAPK・画面・ログ・講評・氏名や学籍番号との対応表は、GitHubや配布教材に載せません。

**チャレンジ課題は任意提出とし、提出した学生を加点対象にします。未提出による減点は設けません。** 加点の判断は教員が行い、AIは点数を自動決定しません。通常課題の評価とは区別し、通常課題の「文字色1か所もアレンジ」「変更量・機能数では評価しない」という方針とAPK1本の提出条件は維持します。

2026年度25CMは、[A02 計算ゲームの任意チャレンジ](docs/calc-game/index.html#optional-challenge)を最終単元A04のサイドバーからも案内します。学生は連続正解の最高記録、前回との正解数の比較、間違えた問題への再挑戦から1つを選びます。提出期限・配点・採点条件はGoogle Classroomの課題「【任意チャレンジ】A02 計算ゲームに機能を1つ追加しよう」で案内します。教科書には確認先の課題名を載せます。再提出の扱いや、提出物から傾向を判断する件数は未確定です。

### 前年度の教材との関係

2025年度の「Kotlin演習」では、`2025-01_Kotlin演習_Kotlinプログラミングの基本.pdf` という配布資料を使いました。この資料は冒頭で「Kotlinを最短で習得できるように他言語（Java, Swift）と比較しながら解説したい」と宣言し、最後まで **「プログラミング」→「プログラム実行結果」→「他言語との比較」→「POINT」** という同じ型で書かれています。**今年のK01の教科書は、この型と比較方式を引き継ぎます。**

前年度の資料も、1つの `HelloKotlin` プロジェクトに節ごとのファイルを足していく形でした。今年の `K01HelloKotlin` も同じ形で、ファイルの代わりに `src/exNN/` のパッケージを足していきます。

資料の各節と `K01HelloKotlin/src/exNN/` の演習は、次のように対応しています。演習番号はこの対応表のまま保ち、授業では上の「15コマ計画」に記した順に進めます。

| 前年度資料の節 | 内容 | 対応する演習 |
| --- | --- | --- |
| 1 はじめに | Kotlinの成り立ち。Javaと比較して学ぶと宣言 | — |
| 2 Kotlinの概要 | 実行環境（JVM言語）、特徴（可読性・Javaとの相互運用・Null安全・Javaの資産） | — |
| 3 開発環境：Playground編 | まずブラウザで動かす。IDEはそのあと | — |
| 4 変数宣言、代入処理 | `val` / `var`、型推論、セミコロン不要 | `ex01` |
| 5 Null許容の変数宣言と安全な呼び出し | `?`、`?.` | `ex02` |
| 6 メソッド作成 | `fun`、`引数名: 型`、戻り値の `: 型` | `ex03` |
| 7 クラス作成 | プライマリコンストラクタ、`new` 不要、`val` / `var` とアクセサ | `ex04` |
| 7.4 バイトコードの確認方法 | Show Kotlin Bytecode → Decompile | — |
| 8 条件式（if文） | `==` で文字列を比較できる | `ex05` |
| 9 繰り返し（for文） | `for (x in list)` | `ex06` |
| 10 拡張メソッド | Swiftのextensionと同じ発想 | `ex07` |
| 11 アクセサメソッドをカスタマイズ | `get()` / `set()`、`field` | `ex08` |
| 12 data class | `equals` / `hashCode` / `toString` の自動生成 | `ex09` |
| 13 スマートキャスト | `is` のあとキャスト不要 | — |
| 14 Kotlin Standard Library | — | — |
| 15 コレクション変換操作：map関数 | `map { }` | `ex10` |
| 16 Lazyプロパティ | `by lazy` | `ex11` |
| 17 まとめ / 18 ドキュメント | — | — |

**この資料PDFはリポジトリにcommitしません。** 置き場は `~/Documents/jec-25cm-kotlin-verification-deliverables/` で、リポジトリの外です。教材を書くときの参照元としてだけ使い、学生への配布物（`docs/` と学生用ZIP）には含めません。今年の教材として学生が読むのは、HTMLの教科書だけです。

### 教員が確認に使うプロジェクト

| フォルダ | 役割 |
| --- | --- |
| `Panda2KotlinEmptyViewsActivity` | **授業の基準バージョン Android Studio Panda 2** の Kotlin / Empty Views Activity のひな形（学生には配布しません）。学生が New Project で作る出発点は、これと同じ形になります。AGP 9.1.1／Gradle 9.3.1／compileSdk 36／targetSdk 36 |
| `Quail4KotlinEmptyViewsActivity` | 上と同じ設定を、基準より新しい **Android Studio Quail 4** で作ったひな形（学生には配布しません）。基準との差分を確認するための比較用。AGP 9.4.1／Gradle 9.6.0／compileSdk 37／targetSdk 37 |
| `K01HelloKotlin` | **純Kotlin単元（K01、1〜6コマ目）の完成プロジェクト。** 純Kotlin系はこの1つだけです。Gradleを使わないIntelliJ IDEAプロジェクトで、演習ごとに `src/exNN/` のパッケージを持つ（`exNN` は前年度資料の節に対応）。**学生への配布対象**で、配布用ZIPを学生用ZIPに同梱する（教科書からは案内しない。「授業用教科書の基本方針」13） |
| `A01HelloAndroid` | 完成プロジェクト。TextViewとButton、Snackbar・Toast・Logcatでの結果の出し分けを扱う。**教科書・教員用ガイド・学生への配布登録済み** |
| `A02CalcGame` | 完成プロジェクト。Chronometerで時間を計りながら計算問題に答えるゲーム。**教科書・教員用ガイド・学生への配布登録済み** |
| `A03GithubSearch` | 完成プロジェクト。GitHubの検索APIをKtorで呼び、結果をRecyclerViewで一覧表示する。中身の説明は [`A03GithubSearch/README.md`](A03GithubSearch/README.md) にある。**教科書・教員用ガイド・学生への配布登録済み** |
| `A04FunnyCamera` | 完成プロジェクト。CameraXのプレビューにキャラクターを重ね、合成した画像を保存する。中身の説明は [`A04FunnyCamera/README.md`](A04FunnyCamera/README.md) にある。**教科書・教員用ガイド・学生への配布登録済み** |
| `A05MiniGuide` | [任意課題の教科書](docs/mini-guide/index.html)。3種類のパンの絵を一覧に並べ、タップで紹介を開く。見出し「パン図鑑」はXMLに、ボタン「閉じる」はKotlinに直接書く |

2つのひな形は、Android Studioの版が変わったときに、New Projectウィザードが生成するコードや設定がどう変わるかを見るために置いています。教材のスクリーンショットや手順が古くなっていないかは、この2つを見比べて確かめます。単元ではないので `config/teaching-materials.json` には登録せず、学生用ZIPにも入りません。

**A01の教材と同じ時期に、[ちがうAndroid Studioの版で進める共通資料](docs/common/other-versions.html)を整備しました（issue #5、オーナー決定）。Panda 3は実測せず、互換性を確認済みとしては案内しません。**

**授業の基準バージョンは Android Studio Panda 2 です。** Android系の単元の教科書は、Panda 2 の New Project ウィザードの画面と、Panda 2 が生成する設定を前提に書きます。スクリーンショットも Panda 2 で撮ります。教員の開発マシンには Quail 4 が入っていますが（下の「開発環境：教員」）、教材の基準は Panda 2 です。

**完成プロジェクト `A01HelloAndroid`〜`A04FunnyCamera` は、Panda 2 のひな形と同じ構成にそろえてあります。**そろえたのはバージョン番号だけではありません。Quail 4 のウィザードだけが作る形が3つあり、それも Panda 2 の形に戻しています。

| そろえた場所 | Quail 4 が作る形 | Panda 2 の形（現在） |
| --- | --- | --- |
| `gradle/libs.versions.toml` | agp 9.4.1／coreKtx 1.19.0／`activity-ktx` | agp 9.1.1／coreKtx 1.17.0／`activity` |
| `app/build.gradle.kts` の compileSdk | `release(37)` | `release(36) { minorApiLevel = 1 }` |
| `app/build.gradle.kts` の targetSdk | 37 | 36 |
| `app/build.gradle.kts` の `buildTypes` | `optimization { enable = false }` | `isMinifyEnabled` ＋ `proguardFiles(...)` |
| R8のkeepルール | `app/src/main/keepRules/rules.keep` | `app/proguard-rules.pro` |
| `gradle/wrapper/gradle-wrapper.properties` | Gradle 9.6.0 | Gradle 9.3.1 |
| `gradle/gradle-daemon-jvm.properties` | toolchain 25 | toolchain 21 |
| `gradle.properties` | `org.gradle.configuration-cache=true` あり | なし |

下の3つは、バージョン表を見ているだけでは気付けません。とくに `optimization { enable = false }` は AGP 9.4 で入った書き方なので、バージョンだけ下げると AGP 9.1.1 で構成エラーになります。`keepRules/rules.keep` も Quail 4 のウィザードだけが作るファイルです。

**Android系の完成プロジェクトを新しく作るときは、`Panda2KotlinEmptyViewsActivity` と上の8か所を突き合わせてください。** 教員の開発マシンには Quail 4 が入っているので、手元で New Project したものをそのまま完成プロジェクトにすると、また Quail 4 の形が混ざります。

**`Panda2KotlinEmptyViewsActivity` は、教科書の差分ブロックの検査にも使います**（「授業用教科書の基本方針」14）。設定ファイルと、生成直後の `MainActivity.kt` を直す差分ブロックは、このひな形のパッケージ名とプロジェクト名だけを置き換えたものを「直す前のファイル」として当てます。そのため A03・A04 は、表の8か所に加えて、次の2か所も「ひな形＋足した行」の形にしてあります（[#269](https://github.com/LeoAndo/jec-25cm-kotlin/issues/269)）。

- `app/build.gradle.kts` の `dependencies` の並び。Quail 4 は名前の順、Panda 2 は生成の順（`core.ktx`・`appcompat`・`material`・`activity`・`constraintlayout`）で作ります。
- `AndroidManifest.xml` の `<activity>`。Quail 4 だけが `android:windowSoftInputMode="adjustResize"` を作ります。A04 からは外しました。A03 は、教科書で説明して学生に足させる行なので残しています。

A01・A02 の同じ2か所は、教科書に載せていないファイルなので、まだ Quail 4 の形です。[#272](https://github.com/LeoAndo/jec-25cm-kotlin/issues/272) でそろえます。

教員用ガイドとSTEPごとの照合用コードは `teacher/<スラッグ>/` にまとめます（K01は `teacher/hello-kotlin`、A01は `teacher/hello-android`、A02は `teacher/calc-game`、A03は `teacher/github-search`、A04は `teacher/funny-camera`、任意課題A05は `teacher/mini-guide`）。完成版の見本は、配布物の `samples` フォルダに展開済みで入っています。教科書からは案内しません（「授業用教科書の基本方針」13）。

### 完成プロジェクトのZIPを更新する（教員用）

ZIPの再生成には、Gitと **Python 3.11以上**、および **`git clone` で取得したリポジトリ** が必要です。3.11以上が要るのは、`scripts/test_*.py` が `unittest.TestCase.enterContext`（3.11で入ったもの）を使っているためです。版は `python3 -V` で確かめられます。GitHubの「Download ZIP」で取得したフォルダにはGit管理情報がないため、再生成には使えません。教材の閲覧と、同梱済みの完成プロジェクトZIPの利用は「Download ZIP」でも可能です。

```sh
git clone https://github.com/LeoAndo/jec-25cm-kotlin.git
cd jec-25cm-kotlin
```

完成コードを変更したときは、このリポジトリ直下で次を実行し、配布用ZIPも更新します。

```sh
python3 scripts/package-project.py --project K01HelloKotlin --output docs/hello-kotlin/downloads/K01HelloKotlin.zip
python3 scripts/package-project.py --project A01HelloAndroid --output docs/hello-android/downloads/A01HelloAndroid.zip
python3 scripts/package-project.py --project A02CalcGame --output docs/calc-game/downloads/A02CalcGame.zip
python3 scripts/package-project.py --project A03GithubSearch --output docs/github-search/downloads/A03GithubSearch.zip
python3 scripts/package-project.py --project A04FunnyCamera --output docs/funny-camera/downloads/A04FunnyCamera.zip
```

学生用ZIPを作成するときは、完成プロジェクトのZIPをまとめて再生成し、HTMLのリンク確認も行います。

```sh
python3 scripts/package-student-materials.py
```

ZIPにはGitで管理しているプロジェクトのファイルを収録し、IDE設定（`.idea`）・ビルド出力（`build` / `out`）・ローカルSDK設定（`local.properties`）を除外します。既存ファイルの編集内容も反映します。ファイルを新しく追加した場合は、配布対象であることを確認して、そのファイルを `git add` してから再生成してください。

### GitHub Actionsでパッケージ化・リリースする（教員用）

**main更新時に自動準備し、学生向けの公開は手動で行います。** 学生からのフィードバックは随時mainへ反映し、授業前や修正がまとまったタイミングで公開します。

| 操作 | 自動で行う処理 | 学生向け公開 |
| --- | --- | --- |
| mainへのpush・PRマージ | テスト、完成版ZIPの再生成、教材ZIP生成、HTMLの相対リンク確認、リリースノート生成。未翻訳はSummaryに表示 | しない |
| main向けのPR | テスト、教材ZIP生成、相対リンク確認。未翻訳はSummaryに表示 | しない |
| 配布準備の翻訳PR | 配布対象の言語の差分翻訳、別AIによる照合（訳した文が50文以上のとき）、教材ZIPの確認 | しない |
| Run workflow（publishオフ） | mainの教材とリリースノートを再生成 | しない |
| Run workflow（publishオン） | mainの教材とリリースノートを再生成。配布対象の未翻訳が0文ならGitHub Releasesへ添付し、Web版を配信 | する |
| Run workflow（publishオン・allow_untranslatedオン） | 緊急公開として未翻訳だけを許可。日本語で表示される件数をリリースノートに記録 | する |

#### 初回の導入

1. `.github/workflows/student-materials.yml` を含む変更をmainへマージします。
2. GitHubの **Actions → Student materials** で実行結果を確認します。
3. `student-materials-ready-…` の成果物をダウンロードし、教材ZIPと `release-notes.md` を確認します。成果物の保存期間は30日です。GitHub Releasesの下書きはこの時点では作りません。
4. 公開したいタイミングで、以下の手動公開を実行します。

追加のSecretは不要です。リポジトリのGitHub Actionsが有効で、ワークフローの `contents: write` を許可するポリシーになっている必要があります。教材のパッケージ化にAndroid SDKは不要です。このワークフローではAndroidアプリのビルド・実機動作までは検証しません。純Kotlin系の `K01HelloKotlin` も、コンパイルはせずファイルを収録するだけです。

#### 手動公開

1. 配布準備のissueを起票し、`config/i18n.json` で `distribute: true` の言語の未翻訳を確認します。エージェントが [翻訳用skill](skills/translate-teaching-materials/SKILL.md) に従って差分だけを訳し、翻訳PRを作ります。翻訳はエージェントのセッションで行い、Actionsから翻訳APIは呼びません。
2. **配布準備の翻訳PR（`distribute: true` の言語の差分翻訳）を開いてから公開するまでは、`docs/` を触るPRをマージしません。** 訳しているあいだに日本語が変わると、公開ゲートが公開の直前に止まるためです。配布していない言語（`distribute: false`）の翻訳PRが開いていても、`docs/` を触るPRのマージは止めません（学生向けの公開がないためです。日本語が先に変わったら、翻訳PRの側が最新のmainを取り込みます）。訳した文が50文以上なら、訳したのとは別のAIが訳文を原文と照合します（ミャンマー語だけは、日本語へ訳し戻してから比べます）。50文未満なら照合せず、翻訳の担当が見直します。検査と配布ZIPの確認を済ませて翻訳PRをマージします。日本語の変更が先に入った場合は、最新のmainで差分を訳し直します。
3. **Actions → Student materials → Run workflow** を開きます。ブランチに **main** を選び、**publish** にチェックを入れます。**allow_untranslated** はオフのままにします。
4. **student_notes** に学生向けの案内を日本語で入力します。例：`K01HelloKotlin STEP 4の説明を修正。すでに完成している人はやり直し不要。`
5. **Run workflow** を押します。配布対象の言語に未翻訳があると公開前に失敗し、Summaryに言語・ページ別の件数が出ます。差分翻訳を反映してから新しく実行してください。成功すると、Releasesに教材ZIP・チェックサム・リリースノートが掲載されます。
6. 教員がReleasesから原本ZIPを取得し、Google Drive・Google Classroomで配布します。授業ではZIP名と版が固定されたWeb教科書のURLを案内します。GitHub ReleasesのURLは学生へ案内しません。ここで `docs/` を触るPRのマージを再開します。

授業を進められない不具合などの緊急修正に限り、**publish** と **allow_untranslated** の両方にチェックを入れて公開できます。未翻訳の文は日本語で表示され、公開ゲートを解除したことと未翻訳の合計・言語別・ページ別の件数がリリースノートに残ります。HTMLや対訳カタログの不正、ZIPの破損、mainの更新は解除できません。`student_notes` には学生への影響と、日本語表示が残ることを補足してください。公開後は残った差分を翻訳PRで反映し、次の通常公開に備えます。

手動実行の開始時点のmainをパッケージ化します。以前の自動実行の成果物をそのまま昇格する方式ではないため、自動準備後にmainが変わっている場合は新しい内容になります。公開直前にもmainを確認し、実行中に更新されていた場合は公開を中止します。その場合は最新のmainで新しく実行してください。main以外を選ぶと、パッケージの検証のみ行い、ノート生成・公開は行いません。

版名は `materials-日付-コミットID` です。日付はコミット日時の日本時間で、同じコミットは同じ版になります。公開済みの版は再実行しても上書きしません。添付中に失敗した場合は下書きに留まり、mainが変わっていなければ同じ実行の **Re-run failed jobs** で再開できます。mainが更新された場合は新しく実行し、不要になった下書きはGitHubから削除してください。

#### Web版の初回設定と公開

1. GitHub Proを利用するprivateリポジトリで、**Settings → Pages → Build and deployment → Source** を **GitHub Actions** にします。Pagesに配信する教材は公開されます。
2. **Settings → Environments → github-pages** の配信対象を `main` に限定します。
3. 初回またはWeb側だけを再配信するときは **Actions → Web textbooks → Run workflow** を `main` で実行します。通常の教材公開時は **Student materials** の成功後にこのworkflowを直接呼びます。
4. 成功後に [Web版の入口](https://leoando.github.io/jec-25cm-kotlin/) と版の入口・教科書を開き、版・単元一覧と教科書内の言語切替を確認します。Classroomでは版が固定されたURLを案内します。

Web版だけの再配信はRelease ZIPを作り直さず、公開済みのZIPを取得します。手動再配信と通常公開からの配信は同じconcurrency groupで直列に実行し、取得途中の古い一覧による上書きを避けます。追加のSecretは不要です。Pagesへの `pages: write` と `id-token: write`、教材の取得に `contents: read` を使います。

ローカルで公開済みZIPからWeb版を確認するときは、次を実行します。

```sh
python3 scripts/download-web-releases.py --repo LeoAndo/jec-25cm-kotlin
python3 scripts/build-web-textbooks.py --input-manifest dist/web-releases/index.json --output dist/pages
```

生成時にチェックサム・版情報・公開範囲・相対リンク・容量を検査します。生成物は `dist/pages/` に置き、Gitにはコミットしません。失敗した場合は前回の生成物を残します。リンク検査は相対パスを使うため、リポジトリ名が付くPagesのURLでも同じ構造になります。

#### リリースノートとフィードバックの扱い

- GitHubの自動生成ノートに、前回公開した教材からのPR一覧を載せます。初回は過去の変更を含みます。直接mainへコミットした変更も、折りたたみのコミット一覧で確認できます。
- PRタイトルは学生が読んで分かる日本語にします。例：`K01HelloKotlin：STEP 4の変数の説明を修正`。
- PRに `enhancement` を付けると「教材の追加」、`bug` は「誤記・不具合の修正」、それ以外は「その他の更新」に分類されます。`skip-release-notes` はPR一覧から除外しますが、コミット一覧には残ります。
- 自動生成はPRタイトルなどをまとめる機能です。修正内容をAIが解釈して学生への影響ややり直しの要否を書く機能ではないため、その案内は公開時の `student_notes` に記入します。
- フィードバックは「教材の版・単元/STEP・起きたこと」で集めます。授業を進められない不具合は修正後すぐに手動公開し、誤字や説明の補足はまとめて公開する運用がおすすめです。

#### ローカルで配布ZIPを確認する

```sh
python3 scripts/check-teaching-materials.py
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/localize-student-materials.py check
python3 scripts/package-student-materials.py
```

`dist/kotlin-student-materials-2026-09-23-a81c6585fd87.zip` のように、版の日付（HEADのコミット日時をJSTにした日付）とコミットIDの先頭12文字が入った名前で生成されます。日付・コミットIDは版タグと同じ値です。対象はGit管理された `docs` のファイルで、完成版ZIPはソースから再生成します。再生成したZIPの中身は、展開済みの見本として `samples/` にも収録します（`samples/` はリポジトリにはなく、配布ZIPの中だけにできます。`gradlew` の実行権限も引き継ぎます）。新しい教材は `git add` 後に実行してください。ローカルの編集内容も含むため、正式な配布版はGitHub Actionsから公開します。

**単元を追加するときに、配布スクリプトを直す必要はありません。** `scripts/package-student-materials.py` と `scripts/release-student-materials.py` は、完成プロジェクトのZIP生成・`はじめに.txt` の単元一覧・リリースノートの単元一覧を、すべて `config/teaching-materials.json` の `projects` から組み立てます。単元を足すときに直すのは、`config/teaching-materials.json`（`scan_roots`、指定AVD名の `required_in`、`projects`）とこのREADMEのリンク・表、そして既存の全教科書のサイドバーです（`scripts/check-teaching-materials.py` が `projects` の並びとサイドバーを照合するので、直し忘れるとCIが落ちます）。手順は [AGENTS.md](AGENTS.md) と [単元追加用skill](skills/add-teaching-unit/SKILL.md) にあります。

参考：[GitHubのリリースノート自動生成](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes)、[ワークフローの手動実行](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow)。

### 多言語展開

日本語で書いた教科書（`docs/`）を、配布前に学生の母国語へ展開します。対象は、日本語のほかに次の9言語です。台湾華語・スペイン語・アラビア語・モンゴル語は、2026-09の学生アンケート（母国語の確認）で加えました。

**初版は、日本語・英語・中国語（簡体）の3言語で配布しました**（2026-09-25 オーナー決定）。2026-09-28の授業開始に間に合わせるためです。ほかの7言語は、後期の授業が始まってから、1言語ずつ段階的に訳して配布対象に加えました（[#116](https://github.com/LeoAndo/jec-25cm-kotlin/issues/116)）。

**いまは全9言語（英語・中国語（簡体）・台湾華語（繁体字）・韓国語・スペイン語（中南米）・アラビア語・広東語（繁体・香港）・ミャンマー語・モンゴル語）が `config/i18n.json` の `distribute: true` です**（英語は2026-09-25、#56。照合の記録は `i18n/en/glossary.md`。中国語（簡体）は2026-09-25、#126。台湾華語（繁体字）は2026-09-30、#142。韓国語は2026-09-30、#150。スペイン語（中南米）は2026-09-30、#166。アラビア語は2026-09-30、#174。広東語（繁体・香港）は2026-09-30、#134。ミャンマー語は2026-09-30、#158。モンゴル語は2026-09-30、#182。照合の記録はそれぞれのPRのコメント）。いずれも全ページの翻訳と、別のAIによる照合が済んでいます。未翻訳のある言語を配布対象にすると、公開ゲートで止まります。**照合は、学生の手に渡る前のこの1回を中心に行いました**（2026-09-25 オーナー決定、#100）。くわしくは [AGENTS.md](AGENTS.md) §12 と [翻訳用skill](skills/translate-teaching-materials/SKILL.md) の「別のモデルによる照合」にあります。配布対象にした言語は、ZIPを作るときに `docs/<言語>/` へ生成されます。

| 言語 | コード | `distribute` | 書き方 |
| --- | --- | --- | --- |
| 英語 | `en` | `true` | |
| 中国語 | `zh-Hans` | `true` | 簡体字 |
| 韓国語 | `ko` | `true` | |
| ミャンマー語 | `my` | `true` | Unicode |
| 広東語 | `zh-Hant-HK` | `true` | 繁体字の書き言葉に、香港の語彙を使う |
| 台湾華語 | `zh-Hant-TW` | `true` | 繁体字に、台湾の語彙を使う |
| スペイン語 | `es` | `true` | 中南米の言い方 |
| アラビア語 | `ar` | `true` | 右から左に書く（`dir: "rtl"`） |
| モンゴル語 | `mn` | `true` | キリル文字（モンゴル国の表記）。横書き |

モンゴル語は、学生本人に読む文字を確かめて、モンゴル国のキリル文字（`mn`）で加えました（[#92](https://github.com/LeoAndo/jec-25cm-kotlin/issues/92)）。伝統的モンゴル文字（縦書き）には対応しません。同じ学生が受けているハイブリッドアプリ開発技法でも同じ扱いです（[jec-25cm-hybrid-app #40](https://github.com/LeoAndo/jec-25cm-hybrid-app/issues/40)）。アンケートで挙がらなかった言語も、未回答の学生がいるので外しません。

- **日常のPRでは翻訳しません。** 教材は今までどおり日本語だけを直します。翻訳は、学生への配布前にまとめて翻訳PRで行います。
- **コミットするのは、翻訳済みのHTMLではなく対訳カタログです。** `i18n/<言語>/<ページ>.json` に、原文と訳文の対を文単位で置きます。各言語のHTMLは、カタログから作ります（リポジトリにはコミットしません）。コード・リンク・STEPの番号は日本語版からそのまま引き継ぐので、どの言語でも同じ位置に同じものが出ます。
- **日本語の文を直すと、その文は自動で未翻訳に戻ります。** 未翻訳の文は日本語のまま表示されます。古い訳が学生に届くことはありません。
- `<pre>` のコード、`<code>` の中身、IntelliJ IDEAやAndroid Studioの画面に出る言葉、学生が打ち込む日本語は訳しません。授業は日本語で進むので、翻訳は読んで理解するための補助という位置づけです。
- **翻訳の対象にならない文字の全角の記号は、漢字を使わない言語のページではASCIIの記号にして出します**（[#89](https://github.com/LeoAndo/jec-25cm-kotlin/issues/89)）。かな・漢字を含まない「（Android 12）」「STOP・RESET」「K01：HelloKotlin」のような文字は翻訳の単位にならず、どの言語でも日本語版のまま出るので、ページを作るときに `(Android 12)`・`STOP · RESET`・`K01: HelloKotlin` に置き換えます（範囲の `〜` は en dash `–`）。日本語のページと、漢字を使う言語（中国語・広東語・台湾華語）のページは変わりません。訳文の中の全角の記号は、日本語を残す文を除いて `check` が落とします。
- **アラビア語は右から左に書きます**（[#78](https://github.com/LeoAndo/jec-25cm-kotlin/issues/78)）。`config/i18n.json` で `"dir": "rtl"` にした言語は、翻訳ページの `<html>` に `dir="rtl"` が付き、未翻訳の日本語には `dir="ltr"` が付きます。コード・キー・英字の画面の名前は、右から左のページでも左から右のまま出ます。翻訳の単位を含まない「変更前 → 変更後」の並び（A02 の `<code>9</code> → <code>4</code>` など）も、ページを作るときに `<span dir="ltr">` で包み、左から右に並べます（[#195](https://github.com/LeoAndo/jec-25cm-kotlin/issues/195)）。左から右の言語のページの本文のHTMLは変わりません（言語の切り替えと、言語を選ぶ入口のリンクには、どの言語にも `dir` が付きます。見た目は変わりません）。そのため、教科書のCSS（`docs/assets/textbook.css`）には左右を決め打ちした指定（`border-left`・`padding-left`・`text-align: left` など）を書かず、論理プロパティ（`border-inline-start`・`padding-inline-start`・`text-align: start` など）で書きます。

配布対象の言語があるZIPには、入口の `index.html` と `はじめに.txt` に各言語の案内を入れます。教科書の冒頭にある言語リンクで同じページ・STEPへ移動できます。翻訳ページには「AIによる翻訳／日本語版が正／疑問は先生へ」の注記と日本語版へのリンクが付きます。コード・CSS・JS・完成版ZIPは日本語版と共有します。未翻訳の文は日本語のまま、`lang="ja"` を付けて表示します。

言語の一覧は `config/i18n.json`、翻訳の手順とルールは [skills/translate-teaching-materials/SKILL.md](skills/translate-teaching-materials/SKILL.md)、言語ごとの用語集は `i18n/<言語>/glossary.md` にあります。翻訳そのものはエージェントが行い、スクリプトは入口と出口をそろえます。

```sh
python3 scripts/localize-student-materials.py sync --lang en     # 未翻訳の文を dist/i18n-work/ に書き出す
python3 scripts/localize-student-materials.py merge --lang en    # 訳した結果を検査して、対訳カタログへ入れる
python3 scripts/localize-student-materials.py check              # 対訳カタログを検査する（CIでも実行）
python3 scripts/localize-student-materials.py status             # 言語×ページごとに、訳した数を出す
python3 scripts/localize-student-materials.py build --lang en    # dist/i18n-preview/docs/en/ に確認用のページを作る
```

CIは、対訳カタログが壊れていないことを確かめ、未翻訳の文の数を Summary に出します。通常のPRとmainへのpushは未翻訳があっても失敗にはしません。`publish` のときだけ、配布対象の言語に未翻訳があれば公開を止めます（緊急公開の手順は上の「手動公開」を参照）。教科書のHTMLは、開始タグと終了タグを必ず対応させてください（`<p>` や `<li>` の閉じ忘れがあると、文を取り出せず、`check` が失敗します）。

---

# 開発環境：教員
```
IntelliJ IDEA 2026.3 EAP
Build #IU-263.5153.40, built on September 18, 2026
Source revision: 6b844c266e728
ライセンス対象: IntelliJ IDEA EAP user: 玲生 安藤
有効期限: October 18, 2026
Runtime version: 25.0.4.1+1-b583.48 aarch64
VM: OpenJDK 64-Bit Server VM by JetBrains s.r.o.
Toolkit: sun.lwawt.macosx.LWCToolkit
macOS 26.6.2
例外報告ツール ID: 2025-05-08_efc3ed8e-f1a7-49f4-9e79-a0d3d3315e3a
JetBrains Daemon version: 0.9.8679
JCEF バージョン: 150.0.14-263-b11
StudioFlags with current overrides:
  LazyStudioFlagSettings(StudioFlagSettings(data.size=0)):
  PropertyOverrides(cache.size=488):
  MendelOverrides(MendelFlagsProvider count=0):
  ServerFlagOverrides(No server flags are enabled.):
  AgpReleaseBranchProvider(releasedWithAgp=false):
    gradle.ide.use.alongside.agp=false
  AgpTestSuitesProvider(journeysWithGeminiEnabled=false):
GC: G1 Young Generation, G1 Concurrent GC, G1 Old Generation
Memory: 2048MiB
Cores: 14
Metal Rendering is ON
User VM options:
  -Dide.managed.by.toolbox=/Applications/JetBrains Toolbox.app/Contents/MacOS/jetbrains-toolbox
  -Dtoolbox.notification.token=bd06b49a-6ebc-401b-a45f-582682604c26
  -Dtoolbox.notification.portFile=/Users/ando/Library/Caches/JetBrains/Toolbox/ports/4d739ac2-1256-4161-a735-26014c4f35cd.port
Registry:
  ide.experimental.ui=true
  trace.state.event.service.url=https://api.jetbrains.cloud/trace-status
  chat.run.target.promo.enabled=true
Non-Bundled Plugins:
  com.intellij.nativeDebug (263.5153.37-mac-arm64)
  Subversion (263.5153.48)
  idea.plugin.protoeditor (263.5153.33)
  com.anthropic.code.plugin (0.1.14-beta)
  com.intellij.tasks (263.5153.33)
  com.codeium.intellij (2.12.27)
  intellij.jupyter (263.5153.33)
  com.intellij.jsp (263.5153.33)
  Dart (509.0.0)
  PerforceDirectPlugin (263.5153.37)
  com.intellij.ml.llm (263.5153.40)
  com.jetbrains.kmm (263.5153.40-IJ)
  com.intellij.velocity (263.5153.33)
  com.intellij.tasks.timeTracking (263.5153.33)
  org.jetbrains.android (263.5153.40-mac-arm64)
  com.android.tools.design (263.5153.40)
  org.jetbrains.kotlin-toolchain (263.5153.40)
  com.intellij.notebooks.core (263.5153.33)
  com.github.copilot (1.18.0-261-macos-arm64)
  androidx.compose.plugins.idea (263.5153.40)
  io.flutter (96.0.0)
Kotlin: 263.5153.40-IJ
```
```
Android Studio Quail 4 | 2026.1.4 Patch 1
Build #AI-261.26222.65.2614.16379836, built on September 18, 2026
Runtime version: 25.0.3+-15898627-b508.16 aarch64null
VM: OpenJDK 64-Bit Server VM by JetBrains s.r.o.
Toolkit: sun.lwawt.macosx.LWCToolkit
macOS 26.6.2
Exception reporter ID: 270125222c3b097-4f29-4703-b739-482326ad65e1
StudioFlags with current overrides:
  LazyStudioFlagSettings(StudioFlagSettings(data.size=3)):
  PropertyOverrides(cache.size=477):
    flags.configuration.level=COMPLETE
  MendelOverrides(MendelFlagsProvider count=0):
  ServerFlagOverrides(No server flags are enabled.):
  AgpReleaseBranchProvider(releasedWithAgp=true):
    gradle.ide.use.alongside.agp=true
  AgpTestSuitesProvider(journeysWithGeminiEnabled=false):
Disabled bundled plugins: com.google.tools.ij.aiplugin
GC: G1 Young Generation, G1 Concurrent GC, G1 Old Generation
Memory: 2048M
Cores: 14
Metal Rendering is ON
Registry:
  ide.experimental.ui=true
Non-Bundled Plugins:
  org.jetbrains.completion.full.line (261.26222.129)
  com.intellij.marketplace (261.26222.65)
  Dart (509.0.0)
  com.codeium.intellij (2.12.27)
  com.anthropic.code.plugin (0.1.14-beta)
  org.jetbrains.junie (261.2144.120)
  com.github.copilot (1.18.0-261-macos-arm64)
  com.jetbrains.kmm (261.26222.147-AS)
  com.intellij.ml.llm (261.26222.129)
  Docker (261.26222.24)
  amazon.q (4.8.261)
  codiumai.codiumai (2.2.8)
  io.flutter (96.0.0)
```

# 開発環境：学生

- 学生の端末は **macOS** を前提にします。Windowsは対象外です。
- 前半の純Kotlin系（K01）は **IntelliJ IDEA**、後半のAndroid系（A01〜）は **Android Studio** を使います。**学校から貸し出しているMacには、どちらもインストール済みです。** 学生が自分で入れる作業はありません。準備の手順は [共通資料：授業を始めるまでの準備](docs/common/setup.html) にあります。
- Android系の単元では、エミュレータ `jec_25cm_kotlin_Pixel 9a` を使います。教科書に載せるスクリーンショットも、このエミュレータで撮ります。


### 教科書のデザインをFigmaから反映する（教員用）

**教科書の見た目（書体・文字サイズ・色・余白・配置）はFigmaを正とします。** 教材の文章・学習の順序・掲載コード・Kotlin・Androidプロジェクトは、このリポジトリを正とします。デザインの変更は、Figmaで決めた内容をHTML/CSSへ反映するPRにします。Figmaとコードの自動同期は未実装で、Figmaを編集しただけでは教科書や配布ZIPは更新されません。

現在の参照先は [K01 HelloKotlin 教科書｜PC版](https://www.figma.com/design/H7wKSKRPfDzvorCN16Gluu?node-id=2-2) のページ「K01 教科書・PC」、フレーム `2:2`（幅1440px）です。**K01を共通デザインの基準とし、全単元のFigmaページを先に作る必要はありません。** 初回はHTMLから作る叩き台で、以後はFigmaで設計を編集します。共通の色・書体・余白は共有CSSを通じてK01とAndroid系の各単元へ反映し、K01にない固有のレイアウトを新しく設計するときに、その部分をFigmaへ追加します。取り込み時の改行や分割済みテキストレイヤーは、教材の文章変更としてそのまま戻しません。初回は文章単位のリッチテキストへ整理し、書体・太さ・色・リンクを保持しています。段落内のコード・キーボード表記の背景枠は省略し、編集と折り返しを優先しています。HTMLの既存の背景枠は維持します。

| 用途 | 共通フォント |
| --- | --- |
| 日本語本文・見出し | Noto Sans JP |
| コード・キーボード表記・STEP番号・ファイル名・アイコン・パス | Roboto Mono。日本語はNoto Sans JPへフォールバック |

2026-11-15時点のFigma MCPではNoto Sans Monoを利用できなかったため、コードの等幅表示とFigma・HTMLの書体統一を優先し、オーナーの選択でRoboto Monoを採用しています。

フォントとライセンスは `docs/assets/fonts/` に同梱し、共有CSSの `docs/assets/textbook.css` から相対パスで読み込みます。学生用ZIPでもCDNや端末へのフォントインストールは不要です。中国語（簡体字・香港繁体字・台湾繁体字）・韓国語・アラビア語・ミャンマー語・モンゴル語には既存の言語別書体を保ち、翻訳ページ内の日本語にはNoto Sans JPを使います。

デザインの決定・編集とコードへの反映はLeo Ando一人で行います。反映には [教科書のデザイン反映スキル](skills/reflect-textbook-design/SKILL.md) を使います。エージェント固有の登録は必須ではなく、依頼でこのファイルを指定できます。

> `skills/reflect-textbook-design/SKILL.md` を使い、K01のFigmaで変更した色とフォントを教科書全体へ反映してください。対象は共通のデザイン設定です。教材の文章・掲載コード・学習順序は維持し、配布ZIPの確認とPR作成まで進めてください。Figmaの参照先は、このREADMEにあるK01のフレームです。

**設計値を忠実に反映し、画像全体のピクセル完全一致は完了条件にしません。** 色・フォント・太さ・文字サイズ・行高・余白など、意図した値は小数も保持します。例えば `16.2px` や `1.5px` を一律に整数へ丸めません。`29.600000381469727` のような値は、元の指定値や計算関係から表現誤差と確認できる場合に `29.6` へ整理します。

同じ条件で指定値・配置・折り返しを確認し、文字切れ・重なり・想定外フォント・操作不能を解消します。文字描画の差を消すためだけの手動改行や固定高・微小な座標補正は行いません。Figmaの見た目に問題がある場合はデザインの変更を決め、Figmaとコードをそろえます。

反映は次の流れで繰り返します。詳細な取得・実装・検証手順は上記のスキルにまとめています。

1. **Figmaで今回の変更を決める。** 共通の色は「教科書｜色」、書体・太さは「教科書｜書体」、文字サイズ・行高などは用途別テキストスタイルを編集します。特定のレイヤーだけを変えた場合は、その対象も指定します。
2. **スキルで反映を依頼する。** `AGENTS.md` に従い、反映用のissue・専用worktree・セッションで進めます。共有CSSを触る場合は `area:shared` の他PRと直列にします。同じ未完了issueの再開では既存PRを使います。
3. **最新Figmaと最新mainを比較し、既存HTML/CSSへ反映する。** ノードURL、版名または取得日時、対象の値と範囲を記録します。用途別の変数とCSSを対応付け、目次・進捗・折りたたみ・リンク・読み上げの構造を保ちます。Figma取得後の追加編集は、今回に含めるか次回へ送るかを区別します。
4. **検査・表示確認を行い、PRを作る。** 教材整合性検査・スクリプトテスト・翻訳構造検査・学生用ZIP生成を実行します。K01は幅1440px・ズーム100%で、フォントと画像の読み込み後に変更箇所を比較します。PC画面分割でも本文が欠けず、長いコードや表が枠内でスクロールできることを確認します。Kotlin/Java/Swift比較、差分の追加・削除・既存行を確認します。共有規則の変更は代表ページで確認し、異なる構造・共通資料・教員用ガイド・言語別指定・印刷は影響に応じて追加します。フォント変更では、ライセンスの同梱とZIP展開後のオフライン表示も確認します。PRに参照したFigma、実装コミット、確認したページ・表示条件、検査結果と未確認事項を残します。
5. **マージ後、通常の教材リリース手順で公開する。** mainへの反映と学生向けZIPの公開は別工程です。次回も最新Figmaと最新mainの差分を調べ、変更範囲だけを反映します。

## アンケート：普段授業で使っているパソコン

「普段授業で利用しているパソコンの Android Studio・Xcode・MacBook のバージョン」を聞き、**26件の回答**を得ました（重複回答は最新を採用して匿名化）。クラスのほぼ全員（n=26）の環境が判明しました。下の表は回答のままで、教員による読み取りは次の節に分けて書きます。

| 回答番号 | 回答日 | Android Studio | Xcode | macOS |
| --- | --- | --- | --- | --- |
| 回答1 | 2026-09-16 | `2026.1` | 27.0 | macOS 27 Golden Gate バージョン27.0 |
| 回答2 | 2026-09-17 | `panda2` | 26.4 | tahoe ver.26.4.1 |
| 回答3 | 2026-09-18 | `Android Studio Panda 3 \| 2025.3.3` | Xcode Version 26.4 | macOS Tahoe 26.5.2 |
| 回答4 | 2026-09-21 | `Android Studio Panda 2 \| 2025.3.2` | Xcode Version 26.4 (17E192) | macOS Tahoe 26.4.1 |
| 回答5 | 2026-09-21 | `Android Studio Panda 2 \| 2025.3` | Xcode Version 26.5 | macOS Tahoe バージョン 26.5.1 |
| 回答6 | 2026-09-24 | `Quail 4 (2026.1.4 Patch 1)` | Version 26.4 (17E192) | 26.5.2 (25F84) |
| 回答7 | 2026-09-24 | `Android Studio Panda 3 \| 2025.3.3` | 26.4.1 | 26.5.2 |
| 回答8 | 2026-09-24 | `Android Studio Panda 3 \| 2025.3.3` | Xcode Version 26.4 (17E192) | macOS Tahoe 26.4.1（25E253） |
| 回答9 | 2026-09-24 | `Android Studio Quail 3 \| 2026.1.3` | Xcode Version 26.6 (17F113) | macOS Tahoe バージョン26.5.2 |
| 回答10 | 2026-09-28 | `2025.3.2` | 26.4 | 26.4.1 |
| 回答11 | 2026-09-29 | `Android Studio Meerkat \| 2024.3.1` | Xcode Version 16.4 (16F6) | バージョン15.3.2（24D81） |
| 回答12 | 2026-09-29 | `Android Studio Panda 2 \| 2025.3.2` | Xcode Version 16.4（16F6） | macOS Sequoia バージョン15.3.2（24D81） |
| 回答13 | 2026-09-29 | `Android Studio Panda 3 \| 2025.3.3` | Xcode 26.4 Build version 17E192 | 26.4.1 |
| 回答14 | 2026-09-29 | `panda 3` | 26.4 | 26.6.2 |
| 回答15 | 2026-09-29 | `Android Studio Panda 3 \| 2025.3.3` | Version 26.4 (17E192) | バージョン26.5.1（25F80） |
| 回答16 | 2026-09-29 | `Android Studio Panda 2 \| 2025.3.2 Build #AI-253.30387.90...` | 26.3 | 26.3.1 |
| 回答17 | 2026-09-29 | `panda4` | 26.4 | 26.5.1（25F80） |
| 回答18 | 2026-09-29 | `Android Studio Panda 2 \| 2025.3.2` | Version 26.4 (17E192) | Tahoe26.4.1 |
| 回答19 | 2026-09-29 | `Android Studio Panda 3 \| 2025.3.3 Build #AI-253.31033.145...` | 26.4 | 26.5.2 |
| 回答20 | 2026-09-29 | `Android Studio Panda 3 \| 2025.3.3` | XCode Version 26.4 (17E192) | MacOS 26.5 |
| 回答21 | 2026-09-29 | `Android Studio Panda 3 \| 2025.3.3` | Version 26.2 (17C52) | バージョン26.2（25C56） |
| 回答22 | 2026-09-29 | `Android Studio Panda 3 \| 2025.3.3` | Xcode 26.3 | Tahoe 26.4.1 |
| 回答23 | 2026-09-29 | `Android Studio Panda 4 2025.3.4` | Xcode Version 26.4.1 17E202 | macOS 26.6.2 |
| 回答24 | 2026-09-29 | `Android Studio Panda 3 \| 2025.3.3` | Xcode Version 26.4.1 (17E202) | macOS Tahoe バージョン 26.4.1 |
| 回答25 | 2026-09-29 | `panda 2` | 16.3 | 26.4.1 |
| 回答26 | 2026-09-29 | `Android Studio Panda 2` | 26.6 | 26.4.1 |

Xcode と macOS の欄も聞いていますが、この授業では使いません（Kotlinの前半は IntelliJ IDEA、後半は Android Studio とエミュレータ）。ほかの科目（ハイブリッドアプリ開発技法など）と共通のアンケートです。

### 回答の読み取り

- **2026-09-16 の `2026.1`（回答1）は、Android Studio Quail 4 です。** 製品名が書かれていなかったため本人に聞き直し、**2026-09-23 に確定**しました。推測ではありません。
- **回答6の `Quail 4 (2026.1.4 Patch 1)`** も Quail 4、**回答9の `Android Studio Quail 3 \| 2026.1.3`** は Quail 3 です。Quail系は計3名います。
- **`panda2`、`2025.3.2`、`2025.3`、`Android Studio Panda 2`** は、すべて教員環境・教材の基準である **Panda 2（2025.3.2）** です（計9名）。
- **`Android Studio Panda 3 \| 2025.3.3`、`panda 3`** は、Panda 2 の1パッチ先である **Panda 3（2025.3.3）** です（計11名）。クラス単独最多（42.3%）です。
- **`panda4`、`Android Studio Panda 4 2025.3.4`** は、さらに次のパッチである **Panda 4（2025.3.4）** です（計2名）。
- **`Android Studio Meerkat \| 2024.3.1`** は、Panda より1世代前の **Meerkat（2024.3.1）** です（計1名。macOS 15 Sequoia環境）。

### 教員環境・教材の基準とのバージョン差

**回答した26人のうち16人（61.5%）が、教材の基準（Android Studio Panda 2）より新しい版を使っています。**

| バージョン | 基準との差 | 人数 | 割合 | 該当する回答 |
| --- | --- | --- | --- | --- |
| Quail 4（2026.1.4） | **2世代先（次世代メジャー版）** | 2名 | 7.7% | 回答1, 6 |
| Quail 3（2026.1.3） | **2世代先（次世代メジャー版）** | 1名 | 3.8% | 回答9 |
| Panda 4（2025.3.4） | 2パッチ先 | 2名 | 7.7% | 回答17, 23 |
| Panda 3（2025.3.3） | 1パッチ先（**単独最多**） | 11名 | 42.3% | 回答3, 7, 8, 13, 14, 15, 19, 20, 21, 22, 24 |
| **Panda 2（2025.3.2）** | **一致（教材の基準）** | **9名** | **34.6%** | 回答2, 4, 5, 10, 12, 16, 18, 25, 26 |
| Meerkat（2024.3.1） | 1世代前（旧世代版） | 1名 | 3.8% | 回答11 |

**母数（n=26）が確定し、学生の約6割が基準より新しい版を使っていることが判明しました。**

- **Quail系（Quail 3/4）が3名（11.5%）存在します。** Quail 4 で進めると、教科書と食い違うところが実測で分かっています。リポジトリにある2つのひな形（`Panda2KotlinEmptyViewsActivity` / `Quail4KotlinEmptyViewsActivity`）を突き合わせた結果、`buildTypes` の書き方（`isMinifyEnabled` ＋ `proguardFiles` ↔ `optimization { enable = false }`）と、R8のkeepルールの置き場（`app/proguard-rules.pro` ↔ `app/src/main/keepRules/rules.keep`）が違います。どちらも New Project ウィザードが生成する形そのものなので、学生が自分で作ったプロジェクトと教科書のコードを並べて見比べられなくなります。詳細は「教員が確認に使うプロジェクト」の表にあります。
- **Panda 3（2025.3.3）が11名（42.3%）でクラス単独最多です。** Panda 3 はパッチ1つぶんの差であり、Panda 2 の手順を出発点として進められる見込みですが、実測確認はしていません。STEP 01で設定を置き換える前に先生に見せる案内を維持します。Panda系全体（Panda 2/3/4）では22名（84.6%）となります。
- **Meerkat（2024.3.1）が1名（3.8%）います。** 前世代のIDEのため、最新のAGPやKotlinプラグインの互換性、プロジェクト新規作成時のウィザード設定などで予期せぬ挙動が生じる可能性があります。止まった場合は無理に設定を変更せず、教員へ相談してもらいます。
- A01の教科書とあわせて、[共通資料：ちがうAndroid Studioのバージョンで進めるとき](docs/common/other-versions.html)を用意しました。Quail 4ではA01 STEP 01のPanda 2用カタログへ置き換えず、生成設定を保って進めます。設定の実測表、相談する条件、Panda 3が未実測であることをまとめています。

# 基本方針

学生から見たときに、この授業が何をどう扱うかの方針です。コードの書き方そのものは、下の「完成コードの書き方（全単元共通）」にまとめています。

1. **1コマで新しく覚えることは1つだけにする。** 1単元で導入する新概念は1つまでです。覚えることが増えるほど、コードを追えなくなる学生が出ます。ここでいう「新概念」は、**JavaにもSwiftにもないもの**を指します（下の「単元の範囲の決め方」）。書き方だけが違うものは、新概念に数えません。
2. **やったことの結果が、必ず目に見える形にする。** 純Kotlin系ならコンソールの出力、Android系なら画面の変化として確かめられるところまでを1単元にします。各STEPは、学生が自分の画面で操作し、結果を確認して終えられる形にします。
3. **Viewの取得は `findViewById` にそろえる。** ViewBindingもComposeも使いません。どの単元のコードも同じ形で読めるようにするためです。命名は `txtXxx` / `edtXxx` / `btnXxx` / `imgXxx` / `recyclerView` です。
4. **警告は隠さず、原因そのものを消す。** `@SuppressLint` は使いません。学生が同じ警告に出会ったとき、消し方ではなく直し方を覚えてほしいからです。
5. **伝えたいことは画面に出す。** 結果やエラーは `Snackbar`（または `Toast`）で見せます。`Log.d` だけで済ませません。Logcatは、学生が中身を確かめるための補助として扱う単元でだけ使います。
6. **完成プロジェクトにUnit Testは書きません。** テストしやすくするためのリファクタリングもしません。授業で扱わないコードが増えると、読む量だけが増えるためです（教材を検査する `scripts/test_*.py` はCIで動くので、通る状態を保ちます）。
7. **ライブラリは必要なときだけ足します。** バージョンは `gradle/libs.versions.toml` で管理します。
8. **コメントは日本語で書きます。** 学生が読んで意味が分かることを優先し、英語のコメントにはしません。
9. **次は扱いません。** タブレット・フォルダブル端末への対応、ダークテーマ対応、画面回転時のデータ保持と横画面レイアウト。考え方が必要になった単元で、その都度ふれます。
10. 完成プロジェクトの `README.md` は、[`A03GithubSearch/README.md`](A03GithubSearch/README.md) の形にそろえます（画面の構成の表 → 使用しているAPI → ソースコードの構成の表 → 処理の流れ → 実装のポイント → 主なライブラリ → ビルドと実行）。

# 授業用教科書の基本方針

Java／Swiftなど他の言語との比較は、純KotlinのK01で扱います。Android系の全単元（任意課題A05を含む）とAndroid向けの共通資料では、アプリを作る手順と、その結果を確かめる方法を扱います。

1. 各単元で、学生自身が毎回IDEからプロジェクトを新規作成し、修正箇所を確認しながらハンズオン形式で進めます。純Kotlin系は `K01HelloKotlin` プロジェクトの中に演習ごとのパッケージ（`src/exNN/`）を作り、Android系は単元ごとにAndroid Studioプロジェクトを作ります。完成版は学生用ZIPに同梱しますが、教科書からは案内しません（13）。
2. **K01の各STEPに、JavaかSwift（または両方）との比較を必ず置きます。** 受講生はJavaとSwiftを書けるので、いちばん短い説明は「あなたが知っているあの書き方が、Kotlinではこうなる」です。比較は、Kotlinを先頭にした横並びの比較ブロック（`<div class="compare">`）で見せます。比較する相手がないKotlin独自の機能（`by lazy` など）は、比較を省かずに「Java／Swiftでは同じことをどう書くか、あるいは書けないか」を示します。
3. **概念そのものの説明はしません。** 変数とは何か、繰り返しとは何かは書きません。K01ではKotlinでの書き方と、Java／Swiftとの違い、その理由を説明します。Android単元では、今書くKotlinやXMLが画面や動きのどこに関わるかを説明します。
4. **用語に読みがなは振りません。** K01では、Kotlin固有の用語（プライマリコンストラクタ、スマートキャスト、拡張関数、委譲プロパティなど）に、**Java／Swiftでの対応物**を添えます（例：拡張関数はSwiftのextensionと同じ発想、`by lazy` はSwiftの `lazy var` に近い）。
5. 教科書はGoogle Codelabなどを参考にした、STEPを前から順にたどる構成にします。K01の各STEPは、前年度資料と同じ **「書いてみる」→「実行結果」→「Java／Swiftではどう書くか」→「POINT」** の順で組み立てます。
6. 教科書はHTML形式とします。1単元＝1ファイル（`docs/<スラッグ>/index.html`）です。
7. 複数の単元で共有する説明が出てきたら、そのつど共通資料として別のHTMLファイルに切り出します。具体例：授業を始めるまでの準備、エミュレータの設定手順。
8. 教科書に載せるスクリーンショットは、教員の開発マシンにあるエミュレータ `jec_25cm_kotlin_Pixel 9a` で撮ります。
9. **大半の学生は予習も復習もしないという前提で書きます。** 学生が教科書を読むのは授業中が最初で、そのとき読むのはその単元を前から順にだけです。過去の単元を読み返していないのと同じように、先の単元もまだ読んでいません。判断基準は「予習も復習もしない学生が、その単元を前から順に読んで躓かないか」です。「家で読んでおいてください」のように、予習してきたことを当てにした導入は採りません。
10. **手順やコードをその単元に書かずに、ほかの単元へ送ってはいけません。** 過去の単元へ送る場合も、先の単元へ送る場合も同じ扱いです。先の単元はまだ読んでいないので、学生にとって手がかりになりません。ほかの単元を挙げてよいのは「これは初めてではない」と伝えるときだけで、そう書いたら直後に手順とコードをすべて書きます。学生に指示すること（チェックを入れない、ここには書かない、など）の理由も、その単元の中に書きます。同じ単元の中で別のSTEPを指す参照は対象外です。サイドバーの単元一覧と共通資料へのリンクは本文ではなく導線なので、これも対象外です。
11. **Android系の単元の教科書は、学生が「アレンジできる場所」が分かる形で終わります。** 最後まで進めた学生が、**どこを変えると、画面や動きの何が変わるか**を、その単元のコードの中で見つけられるようにします（文字・色・数値・問題数のように、その単元で扱った範囲で変えられるもの）。提出課題は、学生自身が作ったアプリを1つ選んでアレンジし、APKにして出す形なので（「提出課題」）、単元の終わりが、そのときの手がかりになります。例は挙げますが、正解は決めません。ここで新しい概念やAPIを足すことはしません（「単元の範囲の決め方」）。
12. **プログラムコードのコピーボタンは設置しません。** コピーボタンがあると、コードの意味や構文を理解せずに貼り付けるだけで進めてしまい、学生が一度もプログラムを書かずに終わってしまうためです。学生自身が教科書を見ながらエディタに手入力してプログラミングし、文法やエラーに向き合う構成とします。
13. **教科書から完成プロジェクトへは案内しません。** 完成プロジェクトは学生用ZIPに同梱します（`samples/` と `docs/<スラッグ>/downloads/` のZIP）が、教科書（`docs/` の各単元と共通資料）、`はじめに.txt`、リリースノートには、開き方・置き場所・ZIPへのリンクを書かず、「完成プロジェクト」「`samples`」という語も出しません。案内があると、学生は自分で書かずに見本を開いて写してしまい、エラーに向き合わないまま単元を終えるためです（オーナーの判断、2026-10-06。#264）。取り違え防止の注意（「`samples` の中は選ばない」など）も、存在を知らせることになるので書きません。代わりに「`書類 → Kotlin` のすぐ下にある自分のプロジェクト」のように、自分のプロジェクトの側から確かめる書き方にします。困ったときの最後の手段は、STEP番号と画面を先生に見せることとします。「完成版の全文」「完成版を起動したときの画面」のように、教科書に載せた最終的なコードや画面を指す「完成版」は、この対象ではありません。`scripts/check-teaching-materials.py` が、`docs/` のHTMLの本文に「完成プロジェクト」「samples」があるか、完成プロジェクトZIPへのリンクがあると落とします。リリースノートの自動生成部分（PRタイトルとコミットの件名）からも、この2語を含む行を除きます（`scripts/release-student-materials.py`）。教員用ガイド（`teacher/`）とこのREADMEは学生向けの教材ではないので、完成プロジェクトに触れてかまいません。
14. **すでにあるファイルを直すSTEPでは、全文ではなく、直す場所だけを載せます。「全文置換」とは指示しません。** 足す行（緑の太字）・消す行（赤い取り消し線）・すでにある行（薄い字。学生は入力せず、場所を探す目印にする）を1つの枠にまとめた**差分ブロック**（`<pre class="diff">`。足す行は `<ins>`、消す行は `<del>`）で示し、あいだの変えない行は `⋮` で省きます。全文を載せて「全文置換」と指示すると、学生は自分のファイルと教科書を1行ずつ見比べて、違う行を探すことになります。コピーボタンも置いていないので（12）、どこを直せばよいのかが分からなくなります（学生のフィードバックを受けたオーナーの判断、2026-11-10。[#269](https://github.com/LeoAndo/jec-25cm-kotlin/issues/269)）。色だけに頼らないよう、太字・取り消し線・行頭の線でも区別し、枠の見出しには凡例（足す行・消す行・すでにある行）を出します。差分ブロックを初めて使うSTEPには、読み方の説明を置きます（単元ごとに1回。本文からほかの単元へは送りません）。例外は次の3つです（K01 には、Kotlin Playground の例外がもう1つあります。下の「純Kotlin系（K01）の教科書も、同じ方針です」）。
    - **新しく作るファイル**は、全部が新しい行なので全文を載せます。「全文置換」ではなく、「新しいファイルなので、中身を次の全文にする」と書きます。
    - **レイアウトXML**（`activity_main.xml`・`list_item.xml`）は、作った直後の中身を使わないので、全文を入れ替えます。入れ替える理由をその場に書きます。
    - **照合用の全文**は、コマの区切りなどで自分のファイルと見比べるためのもので、置き換えの指示ではありません。差分ブロックのすぐ下に、折りたたみ（`<details class="fulltext">`）で置きます。A01・A02の「完成コードと照合する」のSTEPのように、照合そのものが目的のSTEPでは、折りたたまずに載せます。

    作成日でずれる版の数字をそろえる `gradle/libs.versions.toml` も、全文は置き換えさせません。`[versions]` の行を見比べ、数字が違う行だけを書き換えさせます。

    **差分ブロックは、当てた結果を検査します。** `config/teaching-materials.json` の `diffs` に、枠の `id`・直す前のファイル・直したあとのファイルを登録します。`scripts/check-teaching-materials.py` が、直す前のファイルに枠を上から順に当てると直したあとのファイルと1文字も違わないこと、すでにある行の並びで当てる場所が1つに決まることを確かめます。登録のない差分ブロックがあっても落とします。直す前のファイルは、前のSTEPの段階コード（`teacher/<スラッグ>/code/`）か、ウィザードが作った直後の形です。後者は、`Panda2KotlinEmptyViewsActivity` の同じ場所のファイルを読み、パッケージ名とプロジェクト名だけをその単元のものに置き換えて作ります（`config` の `wizard_template`）。そのため、Android系の完成プロジェクトの設定ファイル（`libs.versions.toml`・`build.gradle.kts`・`AndroidManifest.xml`）は、「ひな形＋足した行」の形に保ちます。並びを変えたり、使っていない行を消したりすると、学生が打つ必要のない行が差分に出ます。枠のHTMLは手で書かず、登録してから `python3 scripts/check-teaching-materials.py --print-diff docs/<スラッグ>/index.html <id>` で作ります。

    **純Kotlin系（K01）の教科書も、同じ方針です**（[#271](https://github.com/LeoAndo/jec-25cm-kotlin/issues/271)）。前のSTEPで学生が書いたコードがあるファイルを直すSTEPは、差分ブロックにしてあります。Android系と違うのは、次の4つです。

    - **直す前のファイルは、段階コード** `teacher/hello-kotlin/code/stepNN-ファイル名.kt` です。`stepNN` は、教科書の STEP NN を終えたときの形という意味です（`01-main.kt`〜`11-main.kt` の番号は演習番号で、こちらは完成コードの複製です）。`step33-main.kt` だけは別で、STEP 33⑤ で2行を一時的に足しているあいだの形です（この枠だけは、完成コードが「直す前」、`step33-main.kt` が「直したあと」になります）。K01 にはウィザードのひな形がないので、`before_template` は使いません。検査を「同じ教科書の、前のSTEPの枠を直す前のファイルとして読む」形に広げる案もありましたが、Android系と同じく、途中の形をファイルで持つほうを選びました。検査スクリプトを変えずに済み、段階コードを同梱の Kotlin コンパイラで実行して、教科書の実行結果を確かめられるためです。
    - **作った直後の `main.kt`・`Foo.kt` は、「新しく作るファイル」として全文を載せます。** 作った直後のファイルには、IntelliJ IDEA が入れた行があります（教科書の STEP 02⑥ の画面写真では、`package ex01` と空の `fun main()`）。学生が書く行はすべて新しい行です。IntelliJ IDEA が入れる中身はリポジトリにひな形がなく、検査で確かめられないので、差分ブロックの「直す前」にはしません。教科書には「新しいファイルなので、中身を次の全文にします」と書き、IntelliJ IDEA が入れた行は消さずに使うことを添えます。
    - **Kotlin Playground（STEP 01）は、最初から入っている見本を消してから、全文を入力させます。** 見本はPlaygroundの側で変わることがあり、直す前の形をこちらで決められないためです。理由はその場に書きます。
    - **変えない行を `⋮` で省かず、ファイル全体を1つの枠に載せます。** どのファイルも十数行で、全体が1つの枠に入るためです。枠を作るときは、`--print-diff` に `--context 30` のように大きな数を付けます。STEP 33⑤ の一時的な実演だけは、`--context 2` で `main` の部分を載せています。差分ブロックを初めて使う STEP 03 の説明も、「直す場所だけを載せます」ではなく「直す行に色を付けた枠で示します」と書いています。

    一時的な実演のうち、変える1行を文で指して、変えたあとの形だけを枠に載せたもの（K01 の STEP 22④・32④）と、足す行だけの枠に場所の説明を添えたもの（K01 の STEP 27⑤・34②）は、全文を載せて置き換えさせる指示ではないので、差分ブロックにしていません。STEPごとの載せ方と理由は、K01の教員用ガイド（`teacher/hello-kotlin/index.html`）の「この単元の教材方針」にあります。
15. **ファイルを保存する操作は案内しません。** IntelliJ IDEA も Android Studio も、編集した内容を自動でファイルに保存します。`File → Save All` を押させる手順や、「〜が保存されている」という確認欄は書きません（オーナーの指摘、2026-11-10。[#273](https://github.com/LeoAndo/jec-25cm-kotlin/issues/273)）。手で保存する前提で書くと、要らない操作が増え、確認欄にも、学生が画面で確かめられない項目が入ります。確認欄には、Projectツールウィンドウに並ぶファイルや、Runしたときの表示のように、画面で確かめられることを書きます。代わりに、各単元で1回、最初のコマの終わりに「書いた内容は自動で保存される」ことを書きます（本文からほかの単元へ送らないので、単元ごとに書きます）。アプリの機能としての保存（A04 の画像の保存など）は、この対象ではありません。

# 単元の範囲の決め方（全単元共通）

演習と教科書を作るとき、範囲が広がりすぎていないかを次の3点で判断します。

1. **1単元で導入する新概念は1つまで。** 「新概念」は、それまでの単元に1度も出ていない考え方やAPIのうち、**JavaにもSwiftにもない**ものを指します。実在するかは `git grep` で確認します。2つ以上必要に見えるときは、単元を分けるか、片方を後の単元へ回します。
   - 受講生はJavaとSwiftを学習済みなので、`if` や `for` のように**書き方だけが違うもの**は新概念に数えません。K01が1コマで関数・条件式・繰り返しを、別の1コマで `data class`・スマートキャスト・拡張関数をまとめて扱えるのは、このためです。新概念に数えるのは、委譲プロパティ（`by lazy` の `by`）のように、**JavaにもSwiftにも対応物がなく、知っている言語の知識では説明が付かないもの**です。数え方は下の「純Kotlin単元（K01）での新概念の数え方」にまとめています。
2. **その概念の効果を、学生が目で確かめられる形にする。** 純Kotlin系ならコンソールの出力、Android系なら画面上の変化です。どちらにも出てこない概念は、その単元では導入しません。「実務ではこう書く」は理由にしません。
3. **網羅を目的にしない。** 型のバリエーション、APIの全メソッド、同じ操作の複数パターンを並べても、理解は増えず読む量だけが増えます。代表的な1つに絞り、残りは発展課題か後の単元へ回します。

ただし**公式ドキュメントが「こう書け」と指定している形は削りません**。削ってよいのは、公式が推奨する形のうち「その単元では効果が見えない部分」だけで、それは後の単元へ回します。バグになる指定は、単元に関係なく最初から入れます。

判断に迷ったときは、その概念が**後続の単元で必要になるか**で決めます。次の単元で使うなら残します。使わないなら、発展課題か「解説」の読み物にします。

## 純Kotlin単元（K01）での新概念の数え方

**「新概念」は、JavaにもSwiftにもない考え方を指します。書き方だけが違うものは数えません。** 受講生はJavaとSwiftを書けるので、どちらかに対応物がある項目は「あの書き方が、Kotlinではこうなる」と見せれば伝わります。1コマに入るのは、覚えることの数ではなく、比較で片付かないものの数です。**純Kotlin単元のK01が6コマで `ex01`〜`ex11` の文法項目をまとめて扱えるのは、このためです**（「15コマ計画」）。

各項目のJava／Swiftでの対応物は次のとおりです。`演習` は前年度資料の節に対応します（対応表は上の「前年度の教材との関係」）。教科書では、この対応物を比較ブロックで見せます（「授業用教科書の基本方針」2・4）。

| 演習 | Kotlinで扱う項目 | Javaでの対応物 | Swiftでの対応物 |
| --- | --- | --- | --- |
| `ex01` | `val` / `var`、型推論 | `final` 付きの変数／通常の変数、`var`（Java 10以降） | `let` / `var`、型推論 |
| `ex01` | セミコロン不要 | 文末に `;` が必要 | 同じく不要 |
| `ex02` | Null許容型 `?`、安全呼び出し `?.` | **対応物なし**（`Optional` は型システムの外側の約束） | オプショナル `String?`、オプショナルチェイン `?.` |
| `ex03` `ex05` `ex06` | 関数 `fun`、条件式 `if`、繰り返し `for (x in list)` | メソッド、`if`、拡張for文 | `func`、`if`、`for x in list` |
| `ex04` | クラス、プライマリコンストラクタ | コンストラクタ（クラス本体の中に書く） | イニシャライザ、structのメンバーワイズイニシャライザ |
| `ex08` | プロパティとアクセサ（`get()` / `set()` / `field`） | getter / setterを自分で書く | computed property、`willSet` / `didSet` |
| `ex09` | `data class` | `record`（Java 16以降） | `struct`（`Equatable` などの自動合成） |
| （演習なし） | スマートキャスト | `instanceof` のパターンマッチ（Java 16以降） | `if let`、`as?` |
| `ex07` | 拡張関数 | **対応物なし** | `extension` |
| `ex10` | `map` などのコレクション操作 | Stream APIの `map` | `map` |
| `ex11` | `by lazy`（委譲プロパティ） | **対応物なし** | **対応物なし**（`lazy var` は結果が似るだけで、委譲の仕組みはない） |

- **両方が「対応物なし」なのは `by lazy`（委譲プロパティ）だけです。** K01の6コマ全体でこの数え方に引っかかる新概念は、`ex11` のこの1つです。だから `data class`・スマートキャスト・拡張関数の3つを1コマで扱っても「1単元1新概念」に反しません。3つとも、受講生が知っている書き方の言い換えとして説明できます。
- **片方だけ「対応物なし」の項目は、正直にそう書きます。** Null許容型（`ex02`）と拡張関数（`ex07`）はJavaにありません。Javaだけを知っている人には新概念ですが、この授業の受講生はSwiftで同じ考え方を使っています。教科書では、Javaとの比較で「Javaではこうは書けない」を見せ、Swiftとの比較で「知っているあれと同じ」を見せます。
- **「対応物なし」の項目は、比較を省きません。** 相手がないときは、Java／Swiftでは同じことをどう書くか、あるいは書けないかを示します（「授業用教科書の基本方針」2）。ここが本当の新概念なので、時間はここに使います。
- **Android系（A01〜）には、従来どおり「1単元1新概念」をそのまま適用します。** この数え方が効くのは、KotlinとJava／Swiftが同じことを別の書き方でするからです。Androidの仕組み（Activityのライフサイクル、レイアウトのXML、実行時の権限、CameraXなど）は、Kotlinの文法ではなくプラットフォームの決まりごとで、言語の差分では説明できません。数え方を緩める理由がないので、緩めません。

# 完成コードの書き方（全単元共通）

完成プロジェクトのコードは、単元をまたいで同じ書き方にそろえます。教科書に掲載するコードと `teacher/<スラッグ>/code` の照合コードも同じ形にします。

1. **Viewの取得は `findViewById` を使う。ViewBindingもComposeも使わない。** `val txtXxx = findViewById<TextView>(R.id.txt_xxx)` の形で、`onCreate` の冒頭（インセットのリスナ設定の直後）にまとめます。命名は `txtXxx` / `edtXxx` / `btnXxx` / `imgXxx` / `recyclerView` です。`onCreate` 以外からも使うViewはフィールドにし、同じidに対して `findViewById` を2回呼びません。
2. **`@SuppressLint` で警告を隠さない。** 警告の原因そのものを消します。`A04FunnyCamera` では `setOnTouchListener` をやめ、`AppCompatImageView` を継承して `onTouchEvent()` と `performClick()` をオーバーライドしています。
3. **ユーザーに伝えることは `Snackbar`（または `Toast`）で画面に出す。`Log.d` で済ませない。** Logcatは、学生が中身を確かめるための補助として扱う単元でだけ使います。
4. **1単元で導入する新概念は1つまで。** 画面（またはコンソールの出力）で効果が見える形にします。
5. **完成プロジェクトにUnit Testは書かない。** テストしやすくするためのリファクタリングもしません。教材を検査する `scripts/test_*.py` はCIで動くので、通る状態を保ちます。
6. 完成プロジェクトの `README.md` は、[`A03GithubSearch/README.md`](A03GithubSearch/README.md) の形にそろえます（画面の構成の表 → 使用しているAPI → ソースコードの構成の表 → 処理の流れ → 実装のポイント → 主なライブラリ → ビルドと実行）。
7. **ライブラリは必要なときだけ足す。** バージョンは `gradle/libs.versions.toml` で管理します。
8. 純Kotlin系の完成コードは `K01HelloKotlin/src/exNN/` に置き、ファイルの先頭に `package exNN` を書きます。`fun main()` を持たせて、IntelliJ IDEAの実行ボタンで動かせる形にします。**`exNN` の番号は、前年度資料の節に対応させます**（対応表は上の「前年度の教材との関係」）。新しい番号を勝手に振らず、その節の演習として置きます。1つの単元が複数の `exNN` を扱うこともあります。
9. コメントは、学生が読んで意味が分かる日本語で書きます。英語のコメントにはしません。
10. **ここに書いた書き方を保ちます。** レビューで「初学者向けにかみ砕くべき」と指摘されても、既定の対応は「教科書で説明する」です。採用するのは、動作を変えない小さな明確化だけにします。説明を補うときは、K01では既習言語との比較を、Android単元ではそのコードを実行したときの動作を示します。
