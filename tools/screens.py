#!/usr/bin/env python3
"""実際の画面の画像(スクリーンショット)に赤枠・番号を付けて assets/img/screens/<名前>.webp に書き出す。

使い方: python3 tools/screens.py <撮った画像のフォルダ> [名前 ...]
  - 撮った画像(<名前>.jpg / .png)はリポジトリに入れない(アカウントのアイコンなどが写っているため)。
  - SHOTS に「切り取る範囲・隠す範囲・赤枠と説明」を書く。座標は撮った画像のピクセル。
  - 隠す範囲(mask)は、すぐ左のピクセルの色でぬりつぶす(アカウントのアイコン・履歴など)。
くわしい手順は docs/writing.md の「実際の画面の画像を入れる」。
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "screens")
FONT = "/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf"
RED = (220, 38, 38)
AVATAR = (748, 6, 794, 58)  # Google 系の画面の右上のアカウントのアイコン

# 名前: crop=(x0,y0,x1,y1), mask=[(x0,y0,x1,y1)], marks=[(x0,y0,x1,y1,"説明"[, (札のx,札のy)])]
SHOTS = {
    "stat-jp-unemployment-2026-10": dict(crop=(0, 225, 1000, 530), mask=[],
        marks=[(14, 368, 976, 524, "失業率2.4%・働く人は35万人増", (560, 316))]),
    "bls-empsit-nov2026": dict(crop=(0, 490, 830, 800), mask=[],
        marks=[(8, 546, 806, 598, "11月:失業率4.0%・雇用はほぼ横ばい", (420, 519)), (8, 752, 806, 800, "1年前は4.5%", (600, 722))]),
    "challenger-ai-cuts-nov2026": dict(crop=(0, 0, 1060, 310), mask=[],
        marks=[(6, 128, 1054, 306, "AIが理由:11月 20,992人・今年 142,393人", (470, 3))]),
    "status-history-2025-2026": dict(crop=(0, 0, 800, 560), mask=[],
        marks=[(8, 14, 792, 318, "2026年(12月の2件は画面の上)", (470, 322)), (8, 396, 792, 550, "2025年:1年で4件", (520, 352))]),
    "soumu-genai-jp": dict(crop=(262, 170, 800, 470), mask=[],
        marks=[(505, 290, 570, 405, "2025年度 58.8%", (592, 300)), (405, 350, 470, 405, "2024年度 26.7%", (592, 350))]),
    "mc-image-size-check": dict(crop=(0, 0, 796, 156), mask=[],
        marks=[(12, 40, 405, 84, "500未満は差し替え", (580, 48)), (12, 86, 425, 112, "ぎりぎり合格", (580, 90))]),
    "gemini-agent-workspace-ja": dict(crop=(0, 20, 800, 1000), mask=[],
        marks=[(12, 150, 300, 200, "2026年12月10日(日本語の抄訳)", (320, 155)), (36, 805, 790, 998, "minis と Workspace への搭載", (300, 330))]),
    "gemini-minis-ja": dict(crop=(0, 0, 800, 714), mask=[],
        marks=[(36, 145, 790, 272, "パーソナル minis:自分の代わり", (490, 6)), (36, 282, 790, 462, "チーム minis:専用のメール・ドライブ", (505, 679)), (12, 560, 790, 622, "大事な操作の前に人の承認", (250, 679))]),
    "claude-widgets-announce": dict(crop=(270, 420, 960, 850), mask=[],
        marks=[(848, 545, 952, 615, "2026年12月14日", (720, 630)), (276, 618, 716, 785, "Pro・Max・Ultra でベータ", (290, 800))]),
    "claude-widgets-help-ja": dict(crop=(0, 860, 1000, 1370), mask=[],
        marks=[(2, 1092, 998, 1120, "Pro・Max・Ultra でベータ", (420, 993)), (40, 1240, 998, 1300, "iOS 26.4 以降と最新アプリ", (500, 1305))]),
    "skydive-top": dict(crop=(150, 100, 650, 480), mask=[],
        marks=[(330, 118, 470, 140, "2026年12月14日の発表", (480, 118)), (210, 406, 590, 464, "話す・打つで操作を頼む", (250, 420))]),
    "skydive-availability": dict(crop=(200, 60, 600, 330), mask=[],
        marks=[(212, 210, 590, 318, "Mac版の Pro(欧州などを除く)・Business Premium", (300, 170))]),
    "anthropic-employment": dict(crop=(20, 70, 660, 630), mask=[],
        marks=[(38, 80, 110, 98, "2026年10月16日", (120, 80)), (176, 350, 640, 432, "AIの作業時間が人の6倍に", (360, 318)), (176, 524, 640, 622, "人の目が足りなくなった", (420, 498))]),
    "claude-marketing-blog": dict(crop=(200, 140, 800, 640), mask=[],
        marks=[(222, 340, 580, 640, "広告づくり30分→30秒", (590, 340))]),
    "github-pr-list": dict(crop=(0, 40, 800, 640), mask=[(744, 250, 790, 640)],
        marks=[(88, 218, 172, 244, "マージ済み 94件", (180, 218)), (16, 252, 740, 300, "AIが作った変更を1本ずつ出してから反映", (250, 304))]),
    "github-news-md": dict(crop=(0, 125, 800, 640), mask=[(14, 175, 786, 205)],
        marks=[(30, 280, 480, 322, "ニュース係の手順書", (500, 290)), (36, 370, 780, 430, "自動の見回り+毎日1回AIが記事に", (420, 436))]),
    "github-news-watch": dict(crop=(0, 40, 800, 640), mask=[],
        marks=[(270, 152, 372, 184, "86回実行", (390, 108)), (300, 214, 436, 232, "決まった時間に自動", (450, 214))]),
    "claude-scheduled-help": dict(crop=(230, 60, 800, 500), mask=[],
        marks=[(254, 98, 790, 170, "定期タスクの説明", (590, 180)), (254, 376, 790, 416, "有料プランで使える", (560, 336))]),
    "openai-workspace-agents": dict(crop=(0, 110, 800, 610), mask=[],
        marks=[(96, 118, 704, 250, "2026年4月22日の発表", (520, 260)), (232, 400, 572, 498, "Business・Enterprise・Edu", (380, 506))]),
    "anthropic-vend2": dict(crop=(140, 100, 660, 640), mask=[],
        marks=[(156, 292, 644, 474, "2回目:新しいモデル+道具+同僚AI", (300, 250)), (156, 490, 644, 590, "商売は上達、でも頼まれると断れない", (250, 596))]),
    "openai-astra-pricing": dict(crop=(200, 320, 590, 600), mask=[],
        marks=[(205, 375, 580, 445, "有料プランで提供", (372, 330)), (205, 445, 580, 510, "API料金は前と同じ", (380, 515))]),
    "google-ucp-youtube-ads": dict(crop=(0, 105, 800, 262), mask=[],
        marks=[(34, 155, 770, 215, "米国で一般提供。スマホとテレビで Google Pay 購入", (300, 222))]),
    "pomelli-top": dict(crop=(0, 0, 800, 640), mask=[],
        marks=[(335, 512, 465, 548, "ここから始める(Google のログインが必要)", (230, 575))]),
    "gbp-autocall-purpose": dict(crop=(50, 40, 500, 600), mask=[],
        marks=[(68, 175, 458, 292, "予約の代行", (330, 140)), (68, 336, 458, 484, "価格・在庫の確認", (330, 300)), (80, 488, 458, 562, "Merchant Center にあれば電話しない", (150, 566))]),
    "gbp-autocall-limits": dict(crop=(50, 155, 500, 560), mask=[],
        marks=[(58, 226, 460, 320, "一部の地域・言語だけ", (250, 158)), (58, 330, 460, 422, "深夜・早朝はかけない/同じことで何度もかけない", (58, 426))]),
    "gbp-autocall-optout": dict(crop=(50, 40, 470, 580), mask=[],
        marks=[(92, 364, 448, 400, "詳細設定を開く", (300, 234)), (92, 405, 448, 508, "ここでオン・オフ", (310, 452))]),
    "google-let-call-blog": dict(crop=(20, 60, 780, 460), mask=[],
        marks=[(36, 262, 770, 300, "米国で始めた機能", (420, 215)), (52, 397, 770, 436, "結果はSMSかメールで届く", (440, 436))]),
    "gsc-crawled-not-indexed-list": dict(crop=(380, 70, 1360, 715), mask=[],
        marks=[(441, 418, 1353, 560, "WordPressが自動で作るURL(フィード・JSなど)", (880, 372)),
               (441, 562, 1353, 608, "地域ページ366本のうち、ここに入ったのは1本", (560, 612))]),
    "gsc-performance-hinan": dict(crop=(378, 140, 1416, 670), mask=[],
        marks=[(1042, 143, 1290, 179, "ページで絞り込み(/hinan/)", (760, 190)),
               (378, 249, 1098, 358, "3か月の合計(公開は11月中ごろ)", (420, 370)),
               (1096, 450, 1384, 640, "公開後から表示", (1150, 410))]),
    "pet-hinan-city-rule": dict(crop=(330, 60, 1110, 778), mask=[],
        marks=[(348, 382, 1092, 432, "公開データ(国土地理院)を加工した部分", (360, 440)),
               (340, 510, 1100, 776, "市ごとの決まり(出どころのリンクつき)", (520, 640))]),
    "gemini-jp-no-agent": dict(crop=(0, 0, 1200, 500), mask=[(0, 295, 288, 460), (1000, 365, 1140, 412)],
        marks=[(6, 60, 282, 252, "左のメニューに「Agent」はまだない", (300, 70)), (800, 433, 920, 474, "前からある Task", (940, 436))]),
    "gemini-agent-announce": dict(crop=(270, 90, 1170, 560), mask=[],
        marks=[(398, 340, 1140, 452, "まず米国・カナダ・豪州・韓国。Live の新機能は世界で", (300, 470))]),
    "gsc-ai-report-aio": dict(crop=(378, 80, 1420, 700), mask=[(1236, 52, 1436, 132)],
        marks=[(596, 84, 774, 112, "生成AI機能のレポート", (790, 84)), (1040, 143, 1276, 179, "aio だけに絞りこみ", (1040, 186)), (378, 249, 918, 358, "AIの答えでのクリック・表示・CTR", (930, 260))]),
    "gsc-ai-report-pages": dict(crop=(378, 240, 1416, 778), mask=[],
        marks=[(382, 404, 1412, 496, "AIの答えからクリックがあったページ", (700, 350)), (382, 502, 1412, 548, "AIで16回表示・クリック0", (700, 552))]),
    "gsc-api-ai-request": dict(crop=(293, 150, 985, 460), mask=[],
        marks=[(342, 352, 566, 377, "scope を generativeAi に", (590, 340)), (342, 293, 580, 334, "期間", (600, 296))]),
    "g-aio-overview": dict(crop=(0, 0, 800, 600), mask=[(748, 18, 792, 64)],
        marks=[(62, 132, 592, 244, "AIによる概要"), (94, 245, 193, 265, "引用元", (200, 246))]),
    "g-aio-sources": dict(crop=(55, 125, 600, 510), mask=[],
        marks=[(88, 268, 376, 500, "引用元のサイト"), (94, 245, 193, 265, "ここを押す", (200, 246))]),
    "g-aio-own": dict(crop=(55, 185, 600, 640), mask=[],
        marks=[(62, 222, 595, 425, "AIによる概要(当サイトの説明)"), (62, 528, 595, 632, "ふつうの検索結果")]),
    "g-organic-own": dict(crop=(55, 285, 800, 395), mask=[],
        marks=[(62, 290, 250, 324, "サイト名・URL", (258, 294)), (62, 323, 548, 350, "タイトル", (556, 324)), (62, 350, 598, 388, "説明文", (606, 356))]),
    "g-search-ads": dict(crop=(0, 0, 800, 560), mask=[(748, 18, 792, 64)],
        marks=[(62, 143, 188, 174, "広告の印"), (62, 200, 598, 316, "検索広告")]),
    "g-ai-mode": dict(crop=(0, 0, 800, 525), mask=[(748, 18, 792, 62), (618, 22, 668, 58)],
        marks=[(60, 26, 122, 54, "AIモード"), (308, 93, 592, 132, "質問"), (374, 189, 461, 208, "引用元", (468, 189))]),
    "g-ai-mode-booking": dict(crop=(215, 0, 790, 525), mask=[],
        marks=[(228, 146, 462, 230, "お店の情報", (470, 150)), (228, 350, 732, 438, "予約できる時間", (482, 352))]),
    "g-local": dict(crop=(0, 110, 800, 630), mask=[],
        marks=[(74, 244, 422, 552, "お店の一覧"), (426, 250, 792, 626, "地図")]),
    "g-shopping": dict(crop=(0, 170, 800, 640), mask=[],
        marks=[(62, 180, 238, 210, "ショッピング広告"), (62, 549, 172, 574, "AIによる概要")]),
    "gsc-performance": dict(crop=(0, 62, 800, 640), mask=[],
        marks=[(18, 192, 596, 281, "4つの数字"), (549, 107, 737, 137, "aio だけに絞りこみ"), (40, 570, 760, 624, "生成AI機能のレポート")]),
    "gsc-ai-report": dict(crop=(0, 0, 800, 545), mask=[AVATAR],
        marks=[(18, 58, 196, 90, "生成AI機能のレポート"), (18, 192, 452, 281, "AIでの表示回数")]),
    "gsc-index": dict(crop=(0, 55, 800, 525), mask=[],
        marks=[(34, 95, 326, 190, "登録済み・未登録の数", (340, 100))]),
    "gsc-index-reasons": dict(crop=(30, 150, 770, 610), mask=[],
        marks=[(38, 284, 762, 323, "canonical", (252, 288)), (38, 444, 762, 482, "検出", (232, 447)), (38, 483, 762, 521, "クロール済み", (232, 486))]),
    "gsc-sitemaps": dict(crop=(0, 55, 800, 640), mask=[],
        marks=[(52, 168, 748, 202, "サイトマップのURLを入れて送信", (290, 128)), (38, 410, 762, 486, "成功しました", (300, 448))]),
    "gsc-inspect": dict(crop=(0, 0, 800, 545), mask=[AVATAR],
        marks=[(16, 63, 266, 90, "調べたURL"), (48, 182, 562, 250, "登録の状態"), (576, 278, 752, 304, "登録をリクエスト")]),
    "gsc-inspect-canonical": dict(crop=(35, 100, 770, 470), mask=[],
        marks=[(80, 250, 460, 274, "スマートフォン用Googlebot", (468, 247)), (80, 397, 562, 462, "正規URL(canonical)", (570, 400))]),
    "ga4-channels": dict(crop=(0, 0, 800, 560), mask=[AVATAR],
        marks=[(398, 64, 556, 90, "期間"), (100, 482, 760, 549, "どこから来たか(チャネル)")]),
    "site-robots": dict(crop=(0, 0, 520, 548), mask=[],
        marks=[(4, 66, 180, 100, "OpenAIのクローラーを許可", (188, 66)), (4, 522, 320, 545, "サイトマップの場所", (328, 518))]),
    "site-llms": dict(crop=(0, 0, 800, 240), mask=[],
        marks=[(4, 8, 130, 30, "サイト名", (138, 4)), (4, 82, 798, 150, "ページの一覧と説明", (300, 62))]),
    "site-sitemap": dict(crop=(0, 70, 560, 380), mask=[],
        marks=[(20, 94, 300, 148, "1ページ分(URLと更新日)", (308, 100))]),
    "checker-input": dict(crop=(0, 50, 800, 420), mask=[],
        marks=[(76, 304, 724, 360, "URLを入れて「診断する」")]),
    "checker-result": dict(crop=(60, 140, 740, 640), mask=[],
        marks=[(80, 175, 206, 302, "点数"), (78, 344, 726, 456, "点数の内訳")]),
    "checker-items": dict(crop=(60, 50, 740, 640), mask=[],
        marks=[(62, 150, 738, 324, "AIクローラーへの公開"), (64, 371, 738, 508, "注意と直し方", (300, 340))]),
    "richresults": dict(crop=(0, 0, 800, 615), mask=[(748, 6, 794, 46)],
        marks=[(50, 204, 462, 252, "有効なアイテム"), (36, 506, 765, 613, "見つかった構造化データ")]),
    "richresults-html": dict(crop=(480, 150, 800, 640), mask=[],
        marks=[(482, 198, 592, 244, "Googleが受け取ったHTML")]),
    "status-dashboard": dict(crop=(0, 0, 800, 640), mask=[],
        marks=[(8, 338, 792, 373, "予告(Information)", (180, 342)), (8, 376, 792, 411, "完了(13日20時間)", (180, 380))]),
    "ads-transparency": dict(crop=(0, 0, 800, 640), mask=[(748, 6, 794, 46)],
        marks=[(266, 199, 534, 243, "広告主名やサイトで検索"), (0, 438, 434, 504, "広告の数と絞りこみ")]),
    "meta-adlibrary": dict(crop=(0, 0, 800, 640), mask=[],
        marks=[(30, 56, 770, 90, "キーワードで検索"), (44, 370, 218, 390, "出ている場所", (226, 368))]),
    "jpcert-alert": dict(crop=(180, 180, 800, 640), mask=[],
        marks=[(224, 198, 672, 256, "注意喚起の題名"), (224, 306, 346, 392, "番号と公開・更新日", (354, 330))]),
    "chatgpt-answer": dict(crop=(100, 40, 750, 470), mask=[],
        marks=[(428, 61, 732, 99, "質問"), (114, 370, 366, 440, "出典(引用元リンク)", (374, 384))]),
    # Google 以外の検索の AI(aio/bing-ai-search)。2026-12-04 撮影
    "bing-ai-overview": dict(crop=(0, 40, 800, 640), mask=[(770, 56, 800, 90)],
        marks=[(80, 100, 158, 128, "AIモード", (166, 100)), (12, 188, 116, 214, "AIの答え", (124, 188)),
               (12, 362, 124, 382, "出典", (662, 356)), (12, 570, 658, 634, "出典のページ", (300, 532))]),
    "bing-ai-mode": dict(crop=(50, 0, 800, 520), mask=[],
        marks=[(120, 12, 210, 46, "AIモード", (218, 52)), (66, 176, 760, 234, "AIの答え(この質問では出典リンクなし)", (66, 240))]),
    "yahoo-ai-answer": dict(crop=(0, 0, 800, 500), mask=[],
        marks=[(70, 56, 124, 80, "AIモード", (128, 88)), (492, 54, 590, 82, "Agent i", (600, 88)),
               (22, 288, 526, 374, "AIの答えと出典リンク", (240, 380))]),
    "ddg-search-assist": dict(crop=(0, 0, 800, 330), mask=[],
        marks=[(36, 126, 300, 160, "Search Assist(AIの答え)", (40, 280)), (182, 200, 322, 222, "出典", (330, 196)),
               (304, 132, 556, 158, "表示の頻度", (560, 100))]),
    "brave-answer": dict(crop=(0, 0, 800, 560), mask=[],
        marks=[(96, 112, 626, 340, "AIの答え", (634, 150)), (128, 178, 148, 198, "出典リンク", (160, 200))]),
    "bwt-home": dict(crop=(0, 0, 800, 390), mask=[],
        marks=[(708, 6, 784, 36, "ログイン", (560, 40)), (10, 278, 176, 322, "はじめる", (186, 282))]),
    "statcounter-japan": dict(crop=(0, 110, 800, 640), mask=[],
        marks=[(30, 118, 400, 186, "2026年11月・全端末", (30, 194))]),
    # 2026-12-06 Claude in Chrome で撮影(1440×690)。左のメニューと右上のアカウントは切り取る
    "gsc-robots-report": dict(crop=(380, 70, 1360, 690), mask=[(716, 338, 740, 372)],
        marks=[(382, 78, 562, 118, "設定 → robots.txt", (600, 78)), (740, 292, 870, 684, "確認した日時", (690, 196)),
               (878, 292, 1076, 684, "ステータス", (960, 236))]),
    "gsc-host-status": dict(crop=(380, 70, 1360, 660), mask=[],
        marks=[(448, 222, 1350, 348, "ホストのステータス", (900, 150)), (448, 420, 1350, 476, "robots.txt を読めたか", (820, 372)),
               (448, 548, 1350, 606, "サーバーにつながったか", (448, 614))]),
    "gsc-host-server": dict(crop=(380, 70, 1360, 630), mask=[(890, 496, 914, 526)],
        marks=[(448, 320, 1350, 380, "サーバー接続", (900, 392)), (1140, 548, 1200, 586, "点線を超えた日", (960, 470))]),
    "g-ai-mode-site-card": dict(crop=(280, 95, 955, 485), mask=[],
        marks=[(298, 198, 745, 244, "サイト名・URL・タイトル", (520, 150)), (298, 298, 932, 412, "サイトリンク(ページへの近道)", (420, 420))]),
    "g-ai-mode-no-card": dict(crop=(280, 95, 955, 505), mask=[],
        marks=[(286, 186, 944, 213, "当サイトの説明(カードではなく文章)", (400, 134)), (286, 214, 800, 262, "似た名前の別サービス", (560, 268))]),
    "g-site-name-own": dict(crop=(75, 266, 740, 392), mask=[],
        marks=[(80, 272, 268, 312, "サイト名が shiokonbu.com", (282, 270))]),
    "qrg-changelog": dict(crop=(30, 40, 770, 450), mask=[],
        marks=[(44, 176, 756, 270, "2026年12月の変更", (560, 128))]),
    "qrg-outdated": dict(crop=(30, 40, 770, 630), mask=[],
        marks=[(88, 362, 756, 414, "古くても高評価になる条件", (440, 318)), (88, 598, 516, 620, "日付のごまかしは低評価", (530, 596))]),
    "g-ai-mode-tab": dict(crop=(55, 0, 800, 470), mask=[AVATAR],
        marks=[(60, 78, 122, 106, "AIモードのタブ(左はし)", (140, 112)), (62, 138, 590, 166, "AIによる概要", (360, 136))]),
    "g-web-filter-menu": dict(crop=(55, 0, 800, 300), mask=[(732, 18, 784, 64)],
        marks=[(486, 78, 566, 104, "もっと見る", (580, 120)), (484, 154, 546, 186, "ウェブ", (580, 180))]),
    "g-web-filter": dict(crop=(55, 0, 800, 300), mask=[AVATAR],
        marks=[(410, 78, 460, 108, "ウェブ", (470, 110)), (60, 120, 600, 290, "AIによる概要が出ない", (400, 146))]),
    "g-ai-mode-home": dict(crop=(215, 0, 800, 360), mask=[(620, 18, 790, 64), (440, 150, 560, 190)],
        marks=[(225, 24, 290, 56, "AIモード", (300, 80)), (232, 258, 784, 342, "質問を入れる欄", (600, 228))]),
}


def render(src, name, spec):
    im = Image.open(src).convert("RGB")
    d = ImageDraw.Draw(im)
    for (x0, y0, x1, y1) in spec["mask"]:
        color = im.getpixel((max(x0 - 3, 0), y0 + 2))
        d.rectangle((x0, y0, x1, y1), fill=color)
    cx0, cy0, cx1, cy1 = spec["crop"]
    im = im.crop((cx0, cy0, cx1, cy1))
    scale = 2
    im = im.resize((im.width * scale, im.height * scale), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype(FONT, 34)
    for i, m in enumerate(spec["marks"], 1):
        x0, y0, x1, y1, label = m[:5]
        pos = m[5] if len(m) > 5 else None  # 説明の札の左上(撮った画像の座標)。ないときは枠の上
        box = [(x0 - cx0) * scale, (y0 - cy0) * scale, (x1 - cx0) * scale, (y1 - cy0) * scale]
        box = [max(box[0], 2), max(box[1], 2), min(box[2], im.width - 3), min(box[3], im.height - 3)]
        d.rounded_rectangle(box, radius=8, outline=RED, width=5)
        text = f"{'①②③④⑤'[i - 1]} {label}"
        tw = d.textlength(text, font=font)
        th = 46
        if pos:
            lx = min((pos[0] - cx0) * scale, im.width - tw - 24)
            ly = min(max((pos[1] - cy0) * scale, 0), im.height - th)
        else:
            lx = min(max(box[0], 2), im.width - tw - 24)
            ly = box[1] - th - 4 if box[1] - th - 4 >= 0 else box[3] + 4
            if ly + th > im.height:
                ly = box[1] + 4
        d.rounded_rectangle((lx, ly, lx + tw + 20, ly + th), radius=10, fill=RED)
        d.text((lx + 10, ly + 5), text, font=font, fill="white")
    # 本文の幅(最大760px)に合わせて縮める。文字がつぶれないよう 2 倍で描いてから縮める
    w = min(im.width // scale * 1.4, 1100)
    if im.width > w:
        im = im.resize((int(w), int(im.height * w / im.width)), Image.LANCZOS)
    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, name + ".webp")
    im.save(out, "WEBP", quality=80, method=6)
    return out, im.size


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src_dir, names = sys.argv[1], sys.argv[2:] or list(SHOTS)
    for name in names:
        src = next((os.path.join(src_dir, name + e) for e in (".jpg", ".png") if os.path.exists(os.path.join(src_dir, name + e))), None)
        if not src:
            print("撮った画像がありません:", name)
            continue
        out, size = render(src, name, SHOTS[name])
        print(f"{os.path.relpath(out, ROOT)} {size[0]}x{size[1]} {os.path.getsize(out) // 1024}KB")


if __name__ == "__main__":
    main()
