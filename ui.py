"""الشكل: لوجو + CSS (وضع فاتح فقط)."""

NAVY, AMBER = "#12263F", "#E8833A"

LOGO_SVG = (
    '<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" width="{s}" height="{s}">'
    '<circle cx="28" cy="28" r="21" fill="#FFFFFF" stroke="#12263F" stroke-width="5"/>'
    '<line x1="44" y1="44" x2="58" y2="58" stroke="#E8833A" stroke-width="7" stroke-linecap="round"/>'
    '<g transform="rotate(-35 28 28)"><g fill="#12263F">'
    '<rect x="15" y="25" width="26" height="6" rx="3"/>'
    '<circle cx="14.5" cy="24.5" r="4"/><circle cx="14.5" cy="31.5" r="4"/>'
    '<circle cx="41.5" cy="24.5" r="4"/><circle cx="41.5" cy="31.5" r="4"/></g>'
    '<path d="M26 21 L30 26 L26 30 L30 35" fill="none" stroke="#E8833A" stroke-width="2.4" '
    'stroke-linecap="round" stroke-linejoin="round"/></g></svg>'
)


def logo(size: int = 52) -> str:
    return LOGO_SVG.format(s=size)


def build_css(lang: str) -> str:
    rtl = (
        ".block-container{direction:rtl;text-align:right;}"
        ".stTextInput input,.stNumberInput input{text-align:right;}"
        if lang == "ar" else ""
    )
    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&family=Inter:wght@400;500;600;700&display=swap');
:root{{--navy:{NAVY};--amber:{AMBER};--ink:#1D2B3A;--muted:#6B7A8C;--line:#E3E8EF;--soft:#F6F8FB;
--ok:#1E8E5A;--bad:#C8442F;--warn:#C9831A;--info:#476B8F;}}
html,body,.stApp,.stMarkdown,button,label,p,li,h1,h2,h3,h4,input,textarea{{font-family:'Tajawal','Inter',sans-serif;color:var(--ink);}}
.stApp{{background:#FFFFFF;}}
.block-container{{max-width:1180px;padding-top:1.1rem;padding-bottom:3rem;}}
#MainMenu,footer,header[data-testid="stHeader"],.stDeployButton{{visibility:hidden;height:0;}}
{rtl}
.topbar{{display:flex;align-items:center;gap:14px;padding:6px 0 14px;border-bottom:1px solid var(--line);margin-bottom:10px;}}
.brand-name{{font-size:1.65rem;font-weight:800;color:var(--navy);line-height:1.1;letter-spacing:.2px;}}
.brand-name b{{color:var(--amber);}}
.brand-tag{{font-size:.92rem;color:var(--muted);margin-top:2px;}}
.stTabs [data-baseweb="tab-list"]{{gap:6px;border-bottom:1px solid var(--line);}}
.stTabs [data-baseweb="tab"]{{font-weight:700;color:var(--muted);padding:10px 16px;}}
.stTabs [aria-selected="true"]{{color:var(--navy);}}
.stTabs [data-baseweb="tab-highlight"]{{background:var(--amber);height:3px;}}
.sec-title{{font-weight:800;color:var(--navy);font-size:1.05rem;margin:.4rem 0 .5rem;display:flex;align-items:center;gap:8px;}}
.sec-title:before{{content:"";width:5px;height:18px;border-radius:3px;background:var(--amber);display:inline-block;}}
.ph{{border:1.5px dashed var(--line);border-radius:16px;padding:46px 24px;text-align:center;background:var(--soft);}}
.ph .t{{font-weight:800;color:var(--navy);font-size:1.15rem;margin-top:10px;}}
.ph .s{{color:var(--muted);margin-top:6px;}}
.hero{{border-radius:16px;padding:20px 22px;border:1px solid var(--line);border-inline-start:8px solid var(--info);background:var(--soft);margin-bottom:12px;}}
.hero .k{{font-size:.85rem;font-weight:700;letter-spacing:.3px;color:var(--muted);}}
.hero .v{{font-size:1.55rem;font-weight:800;color:var(--navy);margin:2px 0 6px;line-height:1.3;}}
.hero .d{{color:var(--ink);}}
.hero.fracture{{border-inline-start-color:var(--bad);background:#FDF4F2;}}
.hero.ok{{border-inline-start-color:var(--ok);background:#F1FAF5;}}
.hero.warn{{border-inline-start-color:var(--warn);background:#FFF8EC;}}
.hero.rejected{{border-inline-start-color:var(--bad);background:#FDF4F2;}}
.pt{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px;}}
.chip{{background:#fff;border:1px solid var(--line);border-radius:999px;padding:4px 12px;font-size:.88rem;color:var(--ink);}}
.chip b{{color:var(--navy);}}
.cardx{{border:1px solid var(--line);border-radius:14px;padding:14px 16px;background:#fff;margin-bottom:12px;}}
.cardx h4{{margin:0 0 6px;font-size:.98rem;color:var(--navy);font-weight:800;}}
.cardx p,.cardx li{{font-size:.95rem;line-height:1.75;margin:0;}}
.cardx ul{{margin:0;padding-inline-start:20px;}}
.heal-big{{font-size:1.5rem;font-weight:800;color:var(--navy);}}
.heal-tbl{{width:100%;border-collapse:collapse;margin-top:8px;font-size:.9rem;}}
.heal-tbl td{{padding:6px 8px;border-top:1px solid var(--line);}}
.heal-tbl tr.me td{{background:#FFF3E8;font-weight:700;color:var(--navy);}}
.pbar{{display:flex;align-items:center;gap:10px;margin:7px 0;}}
.pbar .n{{flex:0 0 38%;font-size:.88rem;}}
.pbar .b{{flex:1;height:9px;background:#EDF1F6;border-radius:6px;overflow:hidden;}}
.pbar .b span{{display:block;height:100%;border-radius:6px;}}
.pbar .p{{flex:0 0 52px;font-size:.88rem;font-weight:700;color:var(--navy);text-align:end;}}
.note{{border-radius:12px;padding:10px 14px;background:#FFF8EC;border:1px solid #F3DDB5;font-size:.92rem;margin:8px 0;}}
.disc{{border-radius:12px;padding:10px 14px;background:#F2F5F9;border:1px solid var(--line);font-size:.88rem;color:var(--muted);margin-top:14px;}}
.badge{{display:inline-block;border-radius:999px;padding:3px 12px;font-size:.82rem;font-weight:700;}}
.badge.on{{background:#E4F5EB;color:var(--ok);}}
.badge.off{{background:#EEF1F5;color:var(--muted);}}
.metric{{border:1px solid var(--line);border-radius:14px;padding:12px 14px;background:var(--soft);}}
.metric .v{{font-size:1.5rem;font-weight:800;color:var(--navy);}}
.metric .l{{font-size:.84rem;color:var(--muted);}}
div[data-testid="stButton"] button[kind="primary"]{{background:var(--navy);border:none;color:#fff;font-weight:700;border-radius:12px;padding:.6rem 1rem;}}
div[data-testid="stButton"] button[kind="primary"]:hover{{background:#1d3a5e;color:#fff;}}
</style>
"""
