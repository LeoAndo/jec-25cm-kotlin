# A05MiniGuide

好きなパンを3種類描き、タップするとそのパンの特徴や好きな食べ方を読める図鑑を作る任意課題です。

## 画面の構成

| 場所 | 表示と操作 |
| --- | --- |
| 一覧 | 図鑑の見出しと、3種類のパンの絵と名前を表示する |
| 行をタップ | ダイアログにそのパンの名前と紹介文を表示する。「閉じる」で一覧に戻る |

## 使用しているAPI

RecyclerViewで行を表示し、MaterialAlertDialogBuilderでパンの紹介文を開きます。

## ソースコードの構成

| ファイル | 役割 |
| --- | --- |
| MainActivity.kt | 3種類のパンのデータを用意して一覧に渡す |
| GuideEntry.kt | 画像ID・名前・紹介を一組にする |
| GuideAdapter.kt | 行の表示とクリック処理 |
| activity_main.xml・list_item.xml | 図鑑全体と1行の見た目 |

## 処理の流れ

一覧で選んだ行と同じGuideEntryを使って紹介を表示します。

## 実装のポイント

見出し「パン図鑑」は `activity_main.xml`、ダイアログのボタン「閉じる」は `GuideAdapter.kt` に書きます。パンの名前と紹介文は作者が書いた言葉で表示します。

アプリアイコンはAndroid Studioの **New → Image Asset** で作ります。**Launcher Icons (Adaptive and Legacy)** を選び、見本では前景に1枚目の絵 `entry_01.png`（TrimはNo、Resizeは75%）、背景に淡い黄色（Hex欄に `FFF1C2`）を指定しました。1枚目の絵を変えたときは、Image Assetで新しいPNGを選び、同じ名前 `ic_launcher` で作り直します。

## 主なライブラリ

AndroidX RecyclerViewとMaterial Componentsを使います。

## ビルドと実行

Android StudioでA05MiniGuideを開き、jec_25cm_kotlin_Pixel 9aを選んでRunを押します。コマンドラインではこのフォルダで `./gradlew --no-daemon assembleDebug` を実行します。
