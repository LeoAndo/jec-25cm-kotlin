# A05MiniGuide

自分で描いた3枚の絵を並べ、タップするとその絵に添えた紹介文を読める任意課題です。

## 画面の構成

| 場所 | 表示と操作 |
| --- | --- |
| 一覧 | 図鑑の見出しと、3作品の絵・名前を表示する |
| 行をタップ | ダイアログにその作品の名前と紹介を表示する。「閉じる」で一覧に戻る |

## 使用しているAPI

RecyclerViewで行を表示し、MaterialAlertDialogBuilderで作品の紹介を開きます。

## ソースコードの構成

| ファイル | 役割 |
| --- | --- |
| MainActivity.kt | 3作品を用意して一覧に渡す |
| GuideEntry.kt | 画像ID・名前・紹介を一組にする |
| GuideAdapter.kt | 行の表示とクリック処理 |
| activity_main.xml・list_item.xml | 図鑑全体と1行の見た目 |

## 処理の流れ

一覧で選んだ行と同じGuideEntryを使って紹介を表示します。

## 実装のポイント

valuesとvalues-enで見出しとボタンの表示を切り替えます。作品名・紹介は作者が書いた言葉で表示します。1枚目の絵をアプリアイコンにも使います。

## 主なライブラリ

AndroidX RecyclerViewとMaterial Componentsを使います。

## ビルドと実行

Android StudioでA05MiniGuideを開き、jec_25cm_kotlin_Pixel 9aを選んでRunを押します。コマンドラインではこのフォルダで `./gradlew --no-daemon assembleDebug` を実行します。
