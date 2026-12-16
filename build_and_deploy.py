#!/usr/bin/env python3
"""
Build & deploy a clean mobile-first showcase website from Desktop/fol
to GitHub Pages: https://fmlysato-sys.github.io/taramanta2-gallery/
"""
from __future__ import annotations

import html
import json
import os
import shutil
import subprocess
import time
import urllib.request
from pathlib import Path
from PIL import Image

FOL_DIR = Path(r"C:\Users\fmlys\OneDrive\Desktop\fol")
SITE_DIR = Path(r"C:\Users\fmlys\.gemini\antigravity\scratch\taramanta2-gallery-site")
GIT_BIN = r"C:\Users\fmlys\.gemini\antigravity\scratch\tools\mingit\cmd"
GH_BIN = r"C:\Users\fmlys\.gemini\antigravity\scratch\tools\gh\bin"
OWNER = "fmlysato-sys"
REPO_NAME = "taramanta2-gallery"
LIVE_URL = f"https://{OWNER}.github.io/{REPO_NAME}/"
BUILD_TAG = "BUILD_TARAMANTA2_GALLERY_V1"

SECTIONS = [
    {
        "id": "dining",
        "tab": "客席ホール (4)",
        "title": "1. 客席ホール完成イメージ",
        "desc": "入口ガラスドアを残した客席専用レイアウト2案と、奥行き全体の2案です。タップで拡大できます。",
        "layout": "grid-2",
        "items": [
            ("01_客席ホール完成イメージ/01_客席専用_右ドア込み_案1_木目ブルー.png", "客席専用 案①｜右ガラスドア込み・木目×ブルー", "入口ガラスドアを活かし、天井『陽光の途』と無煙ロースター卓・青チェアで構成した客席案。"),
            ("01_客席ホール完成イメージ/02_客席専用_右ドア込み_案2_ジンベエモダン.png", "客席専用 案②｜右ガラスドア込み・ジンベエ壁画×モダン", "奥壁にジンベエザメ壁画、ダーク石目床×ウォールナット卓でまとめたモダン案。"),
            ("01_客席ホール完成イメージ/03_客席ホール_案1_木目ブルー×窓間マンタ.png", "客席全体 案①｜木目×ブルー＋窓間マンタ壁紙", "天井全面アートと左2窓間の青背景マンタパネル、無煙ロースター卓の全体バランス。"),
            ("01_客席ホール完成イメージ/04_客席ホール_案2_ジンベエ壁画×モダン.png", "客席全体 案②｜折り上げ天井＋額装マンタ＋ジンベエ壁画", "天井間接照明とひし形額装マンタ、奥壁ジンベエ壁画を組み合わせたモダン案。"),
        ],
    },
    {
        "id": "kitchen",
        "tab": "厨房・トイレ (1)",
        "title": "2. 反対側（厨房＆1畳トイレ個室）",
        "desc": "左側の入口ガラスドアと、手前側ドア仕様の1畳トイレ個室・厨房＆ショーケースの配置案です。",
        "layout": "grid-1",
        "items": [
            ("02_厨房・トイレ側/01_反対側_厨房＆1畳トイレ個室_ドア手前修正版.png", "反対側アングル｜左入口ドア＋1畳トイレ個室＋厨房ゾーン", "左奥の1畳区画をトイレ個室（ドア手前配置）とし、右側に厨房とショーケースを配置した案。"),
        ],
    },
    {
        "id": "oceanwall",
        "tab": "海壁紙マンタ (1)",
        "title": "3. 海の中に溶け込むシームレス青壁紙×マンタ",
        "desc": "壁面全体を同じ海の青トーンで統一し、マンタが空間に自然に溶け込む壁面イメージです。",
        "layout": "grid-1",
        "items": [
            ("04_海壁紙マンタ/01_海の中に溶け込むシームレス青壁紙×マンタ.jpg", "シームレス青壁紙×丸マンタ（壁面イメージ）", "額縁の境界をなくし、海の中に包まれるような一体感を出したブルー壁紙×マンタ案。"),
        ],
    },
    {
        "id": "ceiling",
        "tab": "天井アート比較 (15)",
        "title": "4. 天井アート×店内縦アングル比較",
        "desc": "白壁・青壁・ダーク木目ごとに「客席範囲フィット」「天井全面」「アートなしベース」「見上げ単体」を比較できます。",
        "layout": "grid-3",
        "items": [
            ("03_天井アート・縦アングル比較/01_白壁_天井アート_客席範囲フィット.jpg", "白壁｜天井アート（客席範囲フィット）", "厨房・トイレ手前の客席範囲にアート全体を収めたバランス案。"),
            ("03_天井アート・縦アングル比較/02_白壁_天井アート_天井全面.jpg", "白壁｜天井アート（天井全面）", "天井いっぱいに大きく広げたダイナミック案。"),
            ("03_天井アート・縦アングル比較/03_白壁_天井アートなしベース.jpg", "白壁｜天井アートなしベース", "白壁＋木目床の基本空間（アート有無の比較用）。"),
            ("03_天井アート・縦アングル比較/04_青壁_天井アート_客席範囲フィット.jpg", "青壁｜天井アート（客席範囲フィット）", "ネイビー／ブルー壁と客席範囲フィット天井の組み合わせ。"),
            ("03_天井アート・縦アングル比較/05_青壁_天井アート_天井全面.jpg", "青壁｜天井アート（天井全面）", "青壁と全面天井アートで没入感を高めた案。"),
            ("03_天井アート・縦アングル比較/06_青壁_天井アートなしベース.jpg", "青壁｜天井アートなしベース", "青壁＋木目床の基本空間（アート有無の比較用）。"),
            ("03_天井アート・縦アングル比較/07_ダーク木目_折り上げ天井アート案.jpg", "ダーク木目｜折り上げ天井アート案", "落ち着いたダーク木目カウンターと間接照明付き天井アートの組み合わせ。"),
            ("03_天井アート・縦アングル比較/08_白壁_客席範囲フィット×窓間青マンタ.jpg", "白壁｜客席範囲フィット×窓間青マンタ", "天井アートに加え、左側の窓間にも青マンタパネルを合わせた案。"),
            ("03_天井アート・縦アングル比較/09_白壁_客席範囲フィット_別案A.jpg", "白壁｜客席範囲フィット 別案A", "明るめ木目テーブル構成のバリエーションA。"),
            ("03_天井アート・縦アングル比較/10_白壁_客席範囲フィット_別案B.jpg", "白壁｜客席範囲フィット 別案B", "客席レイアウトと照明トーンを変えたバリエーションB。"),
            ("03_天井アート・縦アングル比較/11_白壁_天井全面×窓間青マンタ_案A.jpg", "白壁｜天井全面×窓間青マンタ 案A", "天井全面アート＋窓間青マンタの構成案A。"),
            ("03_天井アート・縦アングル比較/12_白壁_天井全面×窓間青マンタ_案B.jpg", "白壁｜天井全面×窓間青マンタ 案B", "青ベンチシートと合わせた構成案B。"),
            ("03_天井アート・縦アングル比較/13_白壁_天井全面×窓間青マンタ_案C.jpg", "白壁｜天井全面×窓間青マンタ 案C", "天井全面＋青アクセントの構成案C。"),
            ("03_天井アート・縦アングル比較/14_天井見上げ単体_案A.jpg", "天井見上げ単体｜案A", "真下から見上げたときの『海の星 〜陽光の途〜』見え方A。"),
            ("03_天井アート・縦アングル比較/15_天井見上げ単体_案B.jpg", "天井見上げ単体｜案B", "真下から見上げたときの見え方B（彩度・コントラスト違い）。"),
        ],
    },
    {
        "id": "blank",
        "tab": "空室ベース (3)",
        "title": "5. ブランク空室ベース（Before比較用）",
        "desc": "現場の資材・工具を撤去した状態の各アングル空室です。",
        "layout": "grid-3",
        "items": [
            ("05_空室ベース/01_空室ベース_右入口ドア込み.png", "空室ベース｜右入口ドア込みアングル", "客席専用イメージの元となる右ガラスドア込みの空室。"),
            ("05_空室ベース/02_空室ベース_客席側.png", "空室ベース｜客席全体アングル", "横ワイド客席イメージの元となる空室。"),
            ("05_空室ベース/03_空室ベース_厨房トイレ側.png", "空室ベース｜反対側（厨房＆1畳トイレ区画）", "左ドア・1畳トイレ区画・厨房側の元となる空室。"),
        ],
    },
]

VIDEOS = [
    ("06_動画/01_全店15秒フルツアー動画_客席ドア込み＋厨房トイレ.mp4", "vid_01_full_tour.mp4", "全店15秒フルツアー動画", "右入口ドア込みの客席2案と、反対側の厨房・トイレ案を1本に繋いだ15秒比較動画です。"),
    ("06_動画/02_ビフォーアフター15秒比較動画_空室から完成案.mp4", "vid_02_before_after.mp4", "ビフォーアフター15秒比較動画", "現状 → ブランク空室 → たらまんた案① → 案②へ切り替わる15秒スライド比較動画です。"),
    ("06_動画/03_店内ウォークスルー10秒動画_天井アート＆客席.mp4", "vid_03_walkthrough.mp4", "店内ウォークスルー10秒動画", "天井全面アートと無煙ロースター客席を立体的に見渡す10秒ウォークスルー映像です。"),
]


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def build_site() -> None:
    SITE_DIR.mkdir(parents=True, exist_ok=True)
    assets_dir = SITE_DIR / "assets"
    if assets_dir.exists():
        shutil.rmtree(assets_dir)
    assets_dir.mkdir(parents=True, exist_ok=True)

    lightbox_items = []
    sec_html_parts = []
    img_counter = 0

    for sec in SECTIONS:
        cards = []
        for rel_src, title, caption in sec["items"]:
            img_counter += 1
            src_path = FOL_DIR / rel_src
            if not src_path.exists():
                raise FileNotFoundError(f"Missing image: {src_path}")
            out_name = f"img_{img_counter:02d}.jpg"
            out_path = assets_dir / out_name
            with Image.open(src_path) as im:
                im = im.convert("RGB")
                im.save(out_path, "JPEG", quality=88, optimize=True)
            idx = len(lightbox_items)
            lightbox_items.append({
                "src": f"assets/{out_name}",
                "title": title,
                "caption": caption,
            })
            cards.append(f"""
      <article class="card-item" onclick="openLb({idx})">
        <div class="thumb-wrap"><img src="assets/{out_name}" alt="{esc(title)}" loading="lazy"></div>
        <div class="card-body">
          <h3>{esc(title)}</h3>
          <p>{esc(caption)}</p>
        </div>
      </article>""")

        sec_html_parts.append(f"""
  <section class="sec" data-cat="{sec['id']}">
    <div class="sec-head">
      <h2>{esc(sec['title'])}</h2>
      <p>{esc(sec['desc'])}</p>
    </div>
    <div class="{sec['layout']}">{''.join(cards)}
    </div>
  </section>""")

    vid_cards = []
    for rel_src, out_name, title, caption in VIDEOS:
        src_path = FOL_DIR / rel_src
        if not src_path.exists():
            raise FileNotFoundError(f"Missing video: {src_path}")
        shutil.copy2(src_path, assets_dir / out_name)
        vid_cards.append(f"""
      <article class="card-item vid-card">
        <video controls playsinline preload="metadata" src="assets/{out_name}"></video>
        <div class="card-body">
          <h3>{esc(title)}</h3>
          <p>{esc(caption)}</p>
        </div>
      </article>""")

    sec_html_parts.append(f"""
  <section class="sec" data-cat="videos">
    <div class="sec-head">
      <h2>6. 動画（比較・店内ウォークスルー 3本）</h2>
      <p>再生ボタンでそのまま視聴できます（スマホ・PC対応）。</p>
    </div>
    <div class="grid-2">{''.join(vid_cards)}
    </div>
  </section>""")

    tabs_html = ['<button type="button" class="tab active" data-filter="all" onclick="setFilter(\'all\')">すべて (27)</button>']
    for sec in SECTIONS:
        tabs_html.append(f'<button type="button" class="tab" data-filter="{sec["id"]}" onclick="setFilter(\'{sec["id"]}\')">{esc(sec["tab"])}</button>')
    tabs_html.append('<button type="button" class="tab" data-filter="videos" onclick="setFilter(\'videos\')">動画 (3)</button>')

    page_html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow, noimageindex">
<meta name="build-id" content="{BUILD_TAG}">
<meta property="og:title" content="たらまんた2号店｜内装・アート検討ギャラリー">
<meta property="og:image" content="assets/img_01.jpg">
<title>たらまんた2号店｜内装・アート検討ギャラリー</title>
<style>
  :root {{
    --bg: #08101e;
    --panel: #101b30;
    --card: #14223b;
    --border: #233759;
    --text: #f1f5f9;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --accent-bg: rgba(56, 189, 248, 0.14);
  }}
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0; padding: 0; background: var(--bg); color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Hiragino Sans", "Hiragino Kaku Gothic ProN", "Yu Gothic UI", "Meiryo", sans-serif;
    line-height: 1.55; overflow-x: hidden; -webkit-text-size-adjust: 100%;
  }}
  .top-links {{
    display: flex; gap: 8px; flex-wrap: wrap; justify-content: center;
    padding: 10px 12px; background: #060c17; border-bottom: 1px solid var(--border);
  }}
  .top-links a {{
    color: var(--accent); text-decoration: none; font-size: 12px; font-weight: 600;
    padding: 6px 12px; border-radius: 999px; border: 1px solid rgba(56, 189, 248, 0.35);
    background: var(--accent-bg);
  }}
  .top-links a:hover {{ background: rgba(56, 189, 248, 0.25); }}
  .wrap {{ max-width: 1240px; margin: 0 auto; padding: 18px 14px 56px; }}
  header {{
    background: linear-gradient(135deg, #0f203d 0%, #101b30 100%);
    border: 1px solid var(--border); border-radius: 16px; padding: 18px 18px 16px; margin-bottom: 16px;
  }}
  h1 {{ margin: 0 0 6px; font-size: clamp(1.18rem, 3.8vw, 1.65rem); }}
  .lead {{ margin: 0; color: var(--muted); font-size: 0.9rem; }}
  .tabs {{
    position: sticky; top: 0; z-index: 20;
    display: flex; gap: 8px; overflow-x: auto; padding: 10px 2px 12px;
    background: rgba(8, 16, 30, 0.94); backdrop-filter: blur(8px);
    margin-bottom: 14px; -webkit-overflow-scrolling: touch;
  }}
  .tab {{
    flex: 0 0 auto; border: 1px solid var(--border); background: var(--panel); color: var(--text);
    padding: 7px 14px; border-radius: 999px; font-size: 13px; font-weight: 600; cursor: pointer;
    white-space: nowrap;
  }}
  .tab.active {{ background: #0284c7; border-color: #38bdf8; color: #fff; }}
  .sec {{ margin-bottom: 28px; }}
  .sec.hidden {{ display: none; }}
  .sec-head {{ margin-bottom: 12px; padding-left: 10px; border-left: 4px solid var(--accent); }}
  .sec-head h2 {{ margin: 0 0 4px; font-size: 1.12rem; }}
  .sec-head p {{ margin: 0; color: var(--muted); font-size: 0.86rem; }}
  .grid-1 {{ display: grid; grid-template-columns: minmax(0, 760px); gap: 14px; }}
  .grid-2 {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }}
  .grid-3 {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }}
  .card-item {{
    background: var(--card); border: 1px solid var(--border); border-radius: 14px;
    overflow: hidden; display: flex; flex-direction: column; cursor: zoom-in;
    transition: transform 0.14s ease, border-color 0.14s ease;
  }}
  .card-item:hover {{ border-color: var(--accent); transform: translateY(-2px); }}
  .vid-card {{ cursor: default; }}
  .vid-card:hover {{ transform: none; }}
  .thumb-wrap {{ background: #050a14; display: flex; align-items: center; justify-content: center; overflow: hidden; }}
  .thumb-wrap img {{ width: 100%; height: auto; max-height: 460px; object-fit: contain; display: block; }}
  video {{ width: 100%; aspect-ratio: 16 / 9; background: #000; display: block; }}
  .card-body {{ padding: 11px 13px 13px; }}
  .card-body h3 {{ margin: 0 0 4px; font-size: 0.94rem; line-height: 1.35; }}
  .card-body p {{ margin: 0; color: var(--muted); font-size: 0.82rem; }}
  .lb {{
    display: none; position: fixed; inset: 0; z-index: 9999;
    background: rgba(3, 7, 18, 0.94); padding: 16px;
    flex-direction: column; align-items: center; justify-content: center;
  }}
  .lb.open {{ display: flex; }}
  .lb-img {{ max-width: 96vw; max-height: 76vh; border-radius: 10px; box-shadow: 0 18px 50px rgba(0,0,0,0.7); }}
  .lb-cap {{ margin-top: 12px; text-align: center; max-width: 720px; }}
  .lb-cap h3 {{ margin: 0 0 4px; font-size: 1rem; }}
  .lb-cap p {{ margin: 0; color: var(--muted); font-size: 0.86rem; }}
  .lb-bar {{ display: flex; gap: 10px; margin-top: 12px; }}
  .lb-btn {{
    background: #1e293b; color: #fff; border: 1px solid #475569; border-radius: 999px;
    padding: 8px 18px; font-size: 13px; font-weight: 600; cursor: pointer;
  }}
  @media (max-width: 820px) {{
    .grid-3 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  }}
  @media (max-width: 600px) {{
    .wrap {{ padding: 12px 10px 44px; }}
    .grid-2, .grid-3 {{ grid-template-columns: minmax(0, 1fr); }}
  }}
</style>
</head>
<body>
<!-- {BUILD_TAG} -->
<nav class="top-links">
  <a href="https://fmlysato-sys.github.io/izakaya-art-layout-mock/window-manta/?v=5" target="_blank" rel="noopener">正面2窓 マンタ配置シミュレーター ↗</a>
  <a href="https://fmlysato-sys.github.io/izakaya-art-layout-mock/ceiling/" target="_blank" rel="noopener">天井3パターン比較ページ ↗</a>
</nav>

<div class="wrap">
  <header>
    <h1>湧川畜産 たらまんた2号店｜内装・アート検討ギャラリー</h1>
    <p class="lead">客席ホール・厨房＆トイレ・海壁紙マンタ・天井アート比較・空室ベース・動画を一画面にまとめた中間共有ページです（画像タップで拡大）。</p>
  </header>

  <div class="tabs" role="tablist">
    {''.join(tabs_html)}
  </div>
{''.join(sec_html_parts)}
</div>

<div class="lb" id="lb" onclick="if(event.target===this)closeLb()">
  <img id="lbImg" class="lb-img" src="" alt="">
  <div class="lb-cap">
    <h3 id="lbTitle"></h3>
    <p id="lbDesc"></p>
  </div>
  <div class="lb-bar">
    <button type="button" class="lb-btn" onclick="stepLb(-1)">← 前へ</button>
    <button type="button" class="lb-btn" onclick="closeLb()">閉じる</button>
    <button type="button" class="lb-btn" onclick="stepLb(1)">次へ →</button>
  </div>
</div>

<script>
const ITEMS = {json.dumps(lightbox_items, ensure_ascii=False)};
let curIdx = 0;

function setFilter(cat) {{
  document.querySelectorAll('.tab').forEach(b => b.classList.toggle('active', b.dataset.filter === cat));
  document.querySelectorAll('.sec').forEach(s => {{
    s.classList.toggle('hidden', cat !== 'all' && s.dataset.cat !== cat);
  }});
  window.scrollTo({{ top: 0, behavior: 'smooth' }});
}}

function openLb(i) {{
  curIdx = (i + ITEMS.length) % ITEMS.length;
  const it = ITEMS[curIdx];
  document.getElementById('lbImg').src = it.src;
  document.getElementById('lbTitle').textContent = (curIdx + 1) + ' / ' + ITEMS.length + '　' + it.title;
  document.getElementById('lbDesc').textContent = it.caption;
  document.getElementById('lb').classList.add('open');
}}

function stepLb(d) {{ openLb(curIdx + d); }}
function closeLb() {{ document.getElementById('lb').classList.remove('open'); }}

document.addEventListener('keydown', e => {{
  const lb = document.getElementById('lb');
  if (!lb.classList.contains('open')) return;
  if (e.key === 'Escape') closeLb();
  if (e.key === 'ArrowLeft') stepLb(-1);
  if (e.key === 'ArrowRight') stepLb(1);
}});
</script>
</body>
</html>
"""
    (SITE_DIR / "index.html").write_text(page_html, encoding="utf-8")
    (SITE_DIR / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built site at {SITE_DIR} ({len(lightbox_items)} images, {len(VIDEOS)} videos)")


def deploy_site() -> None:
    env = os.environ.copy()
    env["PATH"] = f"{GIT_BIN};{GH_BIN};" + env.get("PATH", "")

    def run(cmd: str, check: bool = True) -> int:
        print(f"> {cmd}", flush=True)
        res = subprocess.run(cmd, cwd=SITE_DIR, env=env, shell=True, text=True)
        if check and res.returncode != 0:
            raise RuntimeError(f"Command failed ({res.returncode}): {cmd}")
        return res.returncode

    run("gh auth setup-git")
    if not (SITE_DIR / ".git").exists():
        run("git init -b main")
        run('git config user.name "fmlysato-sys"')
        run('git config user.email "fmlysato-sys@users.noreply.github.com"')

    # Check if repo already exists on GitHub
    rc_view = run(f"gh repo view {OWNER}/{REPO_NAME}", check=False)
    if rc_view != 0:
        run(f'gh repo create {OWNER}/{REPO_NAME} --public --description "Taramanta 2nd Store interior & art gallery"')

    rc_rem = run("git remote get-url origin", check=False)
    if rc_rem != 0:
        run(f"git remote add origin https://github.com/{OWNER}/{REPO_NAME}.git")

    run("git config http.postBuffer 524288000")
    run("git add -A")
    rc_diff = subprocess.run("git diff --cached --quiet", cwd=SITE_DIR, env=env, shell=True).returncode
    if rc_diff != 0:
        run('git commit -m "Publish Taramanta 2nd Store curated gallery website"')
    run("git push -u origin main --force")

    # Enable GitHub Pages on main branch root
    rc_pages = run(f"gh api repos/{OWNER}/{REPO_NAME}/pages", check=False)
    if rc_pages != 0:
        run(f'gh api -X POST repos/{OWNER}/{REPO_NAME}/pages -f "source[branch]=main" -f "source[path]=/"', check=False)

    print(f"Waiting for GitHub Pages to serve {LIVE_URL} ...", flush=True)
    for attempt in range(1, 45):
        try:
            req = urllib.request.Request(f"{LIVE_URL}?t={int(time.time())}", headers={"Cache-Control": "no-cache"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                body = resp.read().decode("utf-8", errors="ignore")
                if resp.status == 200 and BUILD_TAG in body:
                    print(f"[OK] LIVE at {LIVE_URL} (attempt {attempt})!", flush=True)
                    break
                print(f"Attempt {attempt}: status={resp.status} tag={BUILD_TAG in body}", flush=True)
        except Exception as e:
            print(f"Attempt {attempt}: {e}", flush=True)
        time.sleep(5)
    else:
        raise RuntimeError("Timeout waiting for GitHub Pages")


if __name__ == "__main__":
    build_site()
    deploy_site()
