#!/usr/bin/env python3
"""
Competitive Ad HTML Report Skill
Generate single-file HTML reports for competitive ad analysis with Mobbin-style design
"""
import base64
import json
import sys
from pathlib import Path
from typing import Dict, List, Tuple

def b64(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"

def render_case_card(cid: str, case: Dict, media: Dict) -> str:
    has_video = "video" in media[cid]
    m = media[cid]

    copy_icon = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="5" y="5" width="8" height="8" rx="1.5"/><path d="M3 11V3a1.5 1.5 0 011.5-1.5H11"/></svg>'
    copy_btn = f'<button class="copy-btn" data-type="{"video" if has_video else "image"}" aria-label="Copy media">{copy_icon}<span class="copy-label">Copy</span></button>'

    if has_video:
        media_html = f"""
        <video class="phone-video" muted loop playsinline preload="none"
               poster="{m['poster']}" data-src="{m['video']}"></video>
        <span class="badge badge-video"><svg width="8" height="8" viewBox="0 0 8 8"><polygon points="1,0 7,4 1,8" fill="currentColor"/></svg>VIDEO</span>
        {copy_btn}"""
    else:
        media_html = f'<img class="phone-img" src="{m["poster"]}" alt="{case["brand"]}" loading="lazy" /><span class="badge badge-image">IMAGE</span>{copy_btn}'

    return f"""
      <article class="case" data-cid="{cid.upper()}">
        <div class="phone">{media_html}</div>
        <div class="case-caption">{case['platform']} · {case['brand']}</div>
        <h4 class="case-title">{case['title']}</h4>
        <p class="case-desc">{case['desc']}</p>
      </article>
    """

def render_theme(theme: Dict, cases: Dict, media: Dict) -> str:
    cards = "".join(render_case_card(cid, cases[cid], media) for cid in theme["case_ids"])
    n_cases = len(theme["case_ids"])
    return f"""
  <section class="theme">
    <div class="theme-head">
      <div class="theme-num">{theme['n']}</div>
      <div class="theme-meta">
        <h2 class="theme-title">{theme['title']}</h2>
        <p class="theme-lead">{theme['lead']}</p>
        <div class="theme-count">{n_cases} {'case' if n_cases == 1 else 'cases'}</div>
      </div>
    </div>
    <div class="theme-cases">
      {cards}
    </div>
  </section>
    """

def render_filter_group(label: str, qkey: str, values: List[str]) -> str:
    val_html = "".join(f'<span class="fv">{v}</span>' for v in values)
    return f"""        <div class="fpill">
              <span class="fq">{qkey}</span>
              <span class="flabel">{label}</span>
              <span class="fsep"></span>
              <span class="fvals">{val_html}</span>
            </div>"""

def generate_html(
    themes: List[Dict],
    cases: Dict,
    media: Dict,
    filter_groups: List[Tuple[str, str, List[str]]],
    footer_source_link: str,
    footer_source_text: str,
    report_title: str,
    report_deck: str
) -> str:
    # Process media to base64
    processed_media = {}
    for cid, m in media.items():
        processed = {"poster": b64(Path(m["poster"]), "image/jpeg")}
        if "video" in m:
            processed["video"] = b64(Path(m["video"]), "video/mp4")
        processed_media[cid] = processed

    # Render filters
    filter_html = "\n".join(render_filter_group(l, q, v) for (l, q, v) in filter_groups)

    # Render themes
    themes_html = "".join(render_theme(t, cases, processed_media) for t in themes)

    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{report_title} · Inspiration Search</title>
<link rel="preconnect" href="https://rsms.me/" />
<link rel="stylesheet" href="https://rsms.me/inter/inter.css" />
<style>
  :root {{
    --bg: #ffffff;
    --bg-soft: #f7f7f5;
    --border: #ececea;
    --text: #1a1a1a;
    --text-dim: #5e5e5e;
    --text-mute: #9a9a98;
    --accent: #ff5a1f;
    --num: #e8e8e6;
  }}
  * {{ box-sizing: border-box; }}
  html, body {{ background: var(--bg); color: var(--text); }}
  body {{
    margin: 0;
    font-family: "Inter", "PingFang SC", -apple-system, BlinkMacSystemFont, "Microsoft YaHei", sans-serif;
    font-feature-settings: "ss01","cv11";
    -webkit-font-smoothing: antialiased;
    font-size: 15px; line-height: 1.65;
  }}

  .wrap {{ max-width: 1400px; margin: 0 auto; padding: 0 64px; }}
  @media (max-width: 900px) {{ .wrap {{ padding: 0 24px; }} }}
  @media (max-width: 480px) {{ .wrap {{ padding: 0 16px; }} }}

  /* ---------- Hero ---------- */
  .hero {{
    padding: 80px 0 48px;
    border-bottom: 1px solid var(--border);
  }}
  @media (max-width: 480px) {{ .hero {{ padding: 48px 0 32px; }} }}
  .eyebrow {{
    font-size: 11px; letter-spacing: .18em; text-transform: uppercase;
    color: var(--text-mute); font-weight: 600;
  }}
  h1 {{
    margin: 16px 0 16px;
    font-size: clamp(28px, 5vw, 52px); line-height: 1.08;
    letter-spacing: -.025em; font-weight: 700;
  }}
  .deck {{
    max-width: 720px;
    color: var(--text-dim); font-size: 17px; line-height: 1.65;
  }}
  .deck b {{ color: var(--text); font-weight: 600; }}

  .chips {{
    margin-top: 32px;
    display: flex; flex-wrap: wrap; gap: 8px;
  }}
  .fpill {{
    display: inline-flex; align-items: center; gap: 8px;
    height: 36px; padding: 0 12px 0 6px;
    background: var(--bg-soft);
    border-radius: 999px;
  }}
  .fq {{
    display: inline-flex; align-items: center; justify-content: center;
    min-width: 26px; height: 24px; padding: 0 7px;
    background: var(--text); color: #fff; border-radius: 999px;
    font-size: 10px; font-weight: 700; letter-spacing: .04em;
    font-variant-numeric: tabular-nums;
  }}
  .flabel {{
    font-size: 10px; font-weight: 600; letter-spacing: .14em;
    text-transform: uppercase; color: var(--text-mute);
  }}
  .fsep {{
    width: 1px; height: 14px; background: var(--border);
  }}
  .fvals {{ display: inline-flex; gap: 6px; }}
  .fv {{
    display: inline-flex; align-items: center;
    height: 22px; padding: 0 9px; border-radius: 999px;
    background: #fff; color: var(--text);
    font-size: 12.5px; font-weight: 500;
    box-shadow: inset 0 0 0 1px var(--border);
  }}

  /* ---------- Theme blocks ---------- */
  .themes {{ padding: 24px 0 64px; }}
  .theme {{
    padding: 80px 0;
    border-bottom: 1px solid var(--border);
  }}
  @media (max-width: 480px) {{ .theme {{ padding: 48px 0; }} }}
  .theme:last-child {{ border-bottom: none; }}
  .theme-head {{
    display: grid;
    grid-template-columns: 220px 1fr;
    gap: 32px;
    margin-bottom: 56px;
  }}
  @media (max-width: 900px) {{
    .theme-head {{ grid-template-columns: 1fr; gap: 12px; margin-bottom: 36px; }}
  }}
  .theme-num {{
    font-size: clamp(72px, 10vw, 140px); line-height: 1; font-weight: 700;
    color: var(--num); letter-spacing: -.05em;
    font-variant-numeric: tabular-nums;
  }}
  .theme-title {{
    margin: 0 0 16px; font-size: clamp(20px, 2.5vw, 28px); line-height: 1.25;
    font-weight: 700; letter-spacing: -.015em;
  }}
  .theme-lead {{
    margin: 0; max-width: 760px;
    color: var(--text-dim); font-size: 17px; line-height: 1.7;
  }}
  .theme-count {{
    margin-top: 14px;
    font-size: 11px; font-weight: 600; letter-spacing: .14em;
    text-transform: uppercase; color: var(--text-mute);
    font-family: "Inter", monospace;
  }}

  /* ---------- Case grid inside a theme ---------- */
  .theme-cases {{
    display: grid; gap: 48px 32px;
    grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  }}
  @media (max-width: 480px) {{ .theme-cases {{ gap: 36px 16px; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); }} }}

  .case {{ display: flex; flex-direction: column; }}
  .phone {{
    position: relative;
    width: 100%; aspect-ratio: 9/19;
    border-radius: 18px;
    background: var(--bg-soft);
    overflow: hidden;
    cursor: pointer;
  }}
  @media (max-width: 480px) {{ .phone {{ border-radius: 12px; }} }}
  .phone-img,
  .phone-video {{
    position: absolute; inset: 0;
    width: 100%; height: 100%; object-fit: cover;
    display: block;
  }}
  .phone-video {{
    background-color: #000;
    background-image: var(--poster-bg);
    background-size: cover;
    background-position: center;
  }}

  /* Media type badge (top-left of phone card) */
  .badge {{
    position: absolute; top: 10px; left: 10px;
    display: inline-flex; align-items: center; gap: 4px;
    height: 22px; padding: 0 8px;
    border-radius: 999px;
    font-size: 10px; font-weight: 700; letter-spacing: .08em;
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    z-index: 2;
    user-select: none;
  }}
  .badge svg {{ display: block; }}
  .badge-video {{
    background: rgba(0, 0, 0, 0.6);
    color: #fff;
  }}
  .badge-image {{
    background: rgba(255, 255, 255, 0.85);
    color: var(--text);
    box-shadow: inset 0 0 0 1px rgba(0, 0, 0, 0.06);
  }}

  /* ---------- Copy button ---------- */
  .copy-btn {{
    position: absolute; top: 10px; right: 10px;
    display: inline-flex; align-items: center; gap: 5px;
    height: 28px; padding: 0 10px;
    border-radius: 999px;
    border: none; cursor: pointer;
    font-size: 10px; font-weight: 700; letter-spacing: .06em;
    text-transform: uppercase;
    background: rgba(255,255,255,0.92);
    color: var(--text);
    box-shadow: 0 1px 4px rgba(0,0,0,0.10), inset 0 0 0 1px rgba(0,0,0,0.06);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    z-index: 3;
    opacity: 0;
    transition: opacity .2s, transform .15s, background .15s;
    transform: translateY(-4px);
  }}
  .phone:hover .copy-btn {{
    opacity: 1; transform: translateY(0);
  }}
  .copy-btn:hover {{
    background: var(--text); color: #fff;
  }}
  .copy-btn:active {{
    transform: scale(.95);
  }}
  .copy-btn.copied {{
    background: #10b981; color: #fff;
  }}
  .copy-btn svg {{ display: block; width: 12px; height: 12px; }}

  .case-caption {{
    margin-top: 24px;
    font-size: 11px; font-weight: 600; letter-spacing: .14em;
    text-transform: uppercase; color: var(--text-mute);
  }}
  .case-title {{
    margin: 8px 0 12px;
    font-size: 19px; font-weight: 700; letter-spacing: -.01em;
    color: var(--text);
  }}
  .case-desc {{
    margin: 0;
    font-size: 14px; line-height: 1.7; color: var(--text-dim);
  }}

  /* ---------- Footer ---------- */
  footer {{
    padding: 48px 0 64px;
    border-top: 1px solid var(--border);
    display: flex; justify-content: space-between; flex-wrap: wrap; gap: 12px;
    color: var(--text-mute); font-size: 12px;
  }}
  @media (max-width: 480px) {{ footer {{ padding: 32px 0 48px; flex-direction: column; }} }}
  footer a {{ color: var(--text); text-decoration: none; border-bottom: 1px solid var(--border); padding-bottom: 1px; }}
  footer a:hover {{ border-bottom-color: var(--text); }}
  footer code {{ font-size: 11px; color: var(--text-dim); }}
</style>
</head>
<body>

<div class="wrap">

  <!-- ============ HERO ============ -->
  <header class="hero">
    <div class="eyebrow">Inspiration Search · Ad Experience</div>
    <h1>{report_title}</h1>
    <p class="deck">{report_deck}</p>
    <div class="chips">
{filter_html}
    </div>
  </header>

  <!-- ============ THEMES ============ -->
  <main class="themes">
{themes_html}
  </main>

  <!-- ============ FOOTER ============ -->
  <footer>
    <div>Data · <a href="{footer_source_link}" target="_blank" rel="noopener">{footer_source_text} ↗</a></div>
    <div>inspiration-smart-search v2.1 · Generated {__import__('datetime').date.today().isoformat()}</div>
  </footer>

</div>

<script>
  // Hover to play inline mp4; pause on leave; lazy-load src on first hover.
  document.querySelectorAll('.case').forEach(card => {{
    const v = card.querySelector('video.phone-video');
    if (!v) return;
    card.addEventListener('mouseenter', () => {{
      if (!v.src) v.src = v.dataset.src;
      v.currentTime = 0;
      const p = v.play();
      if (p && typeof p.catch === 'function') p.catch(() => {{}});
    }});
    card.addEventListener('mouseleave', () => {{
      v.pause();
    }});
  }});

  // --- Copy logic: execCommand with contenteditable (paste to Feishu Docs) ---
  function getMediaSrc(phone, type) {{
    if (type === 'video') {{
      const video = phone.querySelector('video.phone-video');
      if (video && video.readyState >= 2 && video.videoWidth > 0) {{
        const c = document.createElement('canvas');
        c.width = video.videoWidth;
        c.height = video.videoHeight;
        c.getContext('2d').drawImage(video, 0, 0);
        return c.toDataURL('image/png');
      }}
      return video ? video.getAttribute('poster') : null;
    }}
    const img = phone.querySelector('img.phone-img');
    return img ? img.src : null;
  }}

  function copyImageToClipboard(dataURI) {{
    const container = document.createElement('div');
    container.contentEditable = 'true';
    container.style.cssText = 'position:fixed;left:-9999px;top:-9999px;opacity:0;';
    const img = document.createElement('img');
    img.src = dataURI;
    container.appendChild(img);
    document.body.appendChild(container);
    const range = document.createRange();
    range.selectNodeContents(container);
    const sel = window.getSelection();
    sel.removeAllRanges();
    sel.addRange(range);
    container.focus();
    let ok = false;
    try {{ ok = document.execCommand('copy'); }} catch(e) {{}}
    sel.removeAllRanges();
    document.body.removeChild(container);
    return ok;
  }}

  document.querySelectorAll('.copy-btn').forEach(btn => {{
    btn.addEventListener('click', async (e) => {{
      e.stopPropagation();
      e.preventDefault();
      const phone = btn.closest('.phone');
      const type = btn.dataset.type;
      const label = btn.querySelector('.copy-label');
      const src = getMediaSrc(phone, type);
      if (!src) {{ label.textContent = 'N/A'; setTimeout(() => {{ label.textContent = 'Copy'; }}, 2000); return; }}

      const ok = copyImageToClipboard(src);
      if (ok) {{
        label.textContent = 'Copied!';
        btn.classList.add('copied');
      }} else {{
        label.textContent = 'Failed';
      }}
      setTimeout(() => {{ label.textContent = 'Copy'; btn.classList.remove('copied'); }}, 2000);
    }});
  }});
</script>

</body>
</html>
"""

def main():
    if len(sys.argv) != 2:
        print("Usage: python generate_report.py <input_json>")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    with open(input_path, 'r', encoding='utf-8') as f:
        params = json.load(f)

    html = generate_html(
        themes=params['themes'],
        cases=params['cases'],
        media=params['media'],
        filter_groups=params['filter_groups'],
        footer_source_link=params['footer_source_link'],
        footer_source_text=params['footer_source_text'],
        report_title=params['report_title'],
        report_deck=params['report_deck']
    )

    output_path = Path(params['output_path'])
    output_path.write_text(html, encoding='utf-8')
    size_mb = output_path.stat().st_size / 1024 / 1024
    print(json.dumps({
        "success": True,
        "output_path": str(output_path.absolute()),
        "size_mb": round(size_mb, 2),
        "message": f"Successfully generated report at {output_path}"
    }))

if __name__ == "__main__":
    main()
