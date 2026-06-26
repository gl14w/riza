import streamlit as st
import time

# ============================================================
#  RIZA — Prototype de démonstration
#  Le Yuka des produits tech.
# ============================================================

st.set_page_config(page_title="Riza", page_icon="🌱", layout="wide")

# ------------------------------------------------------------
#  DONNÉES PRODUITS (saisies à la main — données illustratives)
#  Note globale = moyenne des critères (cohérente, défendable).
# ------------------------------------------------------------
produits = {
    "Fairphone 5": {
        "marque": "Fairphone", "cam": "fairphone",
        "grad": "linear-gradient(135deg,#0ea5e9,#10b981)", "accent": "#10b981",
        "criteres": {"🔧 Réparabilité": 10, "⛏️ Origine des composants": 9,
                     "🤝 Droits des travailleurs": 9, "♻️ Empreinte carbone": 9,
                     "🔄 Longévité logicielle": 8},
        "materiaux": [
            {"nom": "Cobalt", "usage": "Batterie", "origine": "RD Congo", "flag": "🇨🇩", "niveau": "Tracé"},
            {"nom": "Or", "usage": "Circuits", "origine": "Pérou (Fairtrade)", "flag": "🇵🇪", "niveau": "Tracé"},
            {"nom": "Étain", "usage": "Soudure", "origine": "Indonésie", "flag": "🇮🇩", "niveau": "Partiel"},
            {"nom": "Terres rares", "usage": "Aimants", "origine": "Chine", "flag": "🇨🇳", "niveau": "Partiel"},
        ],
        "resume": "Conçu pour durer : modules remplaçables soi-même, matériaux équitables et 8 ans de support. La référence du secteur.",
        "prix_neuf": "699 €", "reconditionne": "≈ 520 €", "duree": "8–10 ans",
        "co2": 42, "contributions": 1240,
    },
    "iPhone 15": {
        "marque": "Apple", "cam": "apple",
        "grad": "linear-gradient(135deg,#6b7280,#374151)", "accent": "#9ca3af",
        "criteres": {"🔧 Réparabilité": 7, "⛏️ Origine des composants": 5,
                     "🤝 Droits des travailleurs": 6, "♻️ Empreinte carbone": 6,
                     "🔄 Longévité logicielle": 8},
        "materiaux": [
            {"nom": "Cobalt", "usage": "Batterie", "origine": "RD Congo", "flag": "🇨🇩", "niveau": "Partiel"},
            {"nom": "Or", "usage": "Circuits", "origine": "Recyclé", "flag": "♻️", "niveau": "Tracé"},
            {"nom": "Étain", "usage": "Soudure", "origine": "Indonésie", "flag": "🇮🇩", "niveau": "Partiel"},
            {"nom": "Terres rares", "usage": "Aimants", "origine": "Recyclées", "flag": "♻️", "niveau": "Tracé"},
        ],
        "resume": "Réparabilité en progression et matériaux recyclés en hausse, mais traçabilité encore partielle au-delà des fournisseurs de rang 1.",
        "prix_neuf": "869 €", "reconditionne": "≈ 620 €", "duree": "6–8 ans",
        "co2": 61, "contributions": 4820,
    },
    "Samsung Galaxy S24": {
        "marque": "Samsung", "cam": "samsung",
        "grad": "linear-gradient(135deg,#1e3a8a,#3b82f6)", "accent": "#3b82f6",
        "criteres": {"🔧 Réparabilité": 6, "⛏️ Origine des composants": 4,
                     "🤝 Droits des travailleurs": 5, "♻️ Empreinte carbone": 6,
                     "🔄 Longévité logicielle": 7},
        "materiaux": [
            {"nom": "Cobalt", "usage": "Batterie", "origine": "RD Congo", "flag": "🇨🇩", "niveau": "Opaque"},
            {"nom": "Or", "usage": "Circuits", "origine": "Multiple", "flag": "🌍", "niveau": "Partiel"},
            {"nom": "Étain", "usage": "Soudure", "origine": "Indonésie", "flag": "🇮🇩", "niveau": "Opaque"},
            {"nom": "Terres rares", "usage": "Aimants", "origine": "Chine", "flag": "🇨🇳", "niveau": "Opaque"},
        ],
        "resume": "Longévité logicielle solide, mais origine des minerais opaque et conditions de travail peu documentées en amont.",
        "prix_neuf": "899 €", "reconditionne": "≈ 600 €", "duree": "6–7 ans",
        "co2": 59, "contributions": 3110,
    },
    "Google Pixel 8": {
        "marque": "Google", "cam": "pixel",
        "grad": "linear-gradient(135deg,#6366f1,#a855f7)", "accent": "#a855f7",
        "criteres": {"🔧 Réparabilité": 7, "⛏️ Origine des composants": 6,
                     "🤝 Droits des travailleurs": 6, "♻️ Empreinte carbone": 7,
                     "🔄 Longévité logicielle": 9},
        "materiaux": [
            {"nom": "Cobalt", "usage": "Batterie", "origine": "RD Congo", "flag": "🇨🇩", "niveau": "Partiel"},
            {"nom": "Or", "usage": "Circuits", "origine": "Multiple", "flag": "🌍", "niveau": "Partiel"},
            {"nom": "Étain", "usage": "Soudure", "origine": "Indonésie", "flag": "🇮🇩", "niveau": "Partiel"},
            {"nom": "Terres rares", "usage": "Aimants", "origine": "Chine", "flag": "🇨🇳", "niveau": "Partiel"},
        ],
        "resume": "7 ans de mises à jour garanties et bonne empreinte carbone ; traçabilité moyenne mais en amélioration.",
        "prix_neuf": "799 €", "reconditionne": "≈ 480 €", "duree": "7 ans",
        "co2": 64, "contributions": 1980,
    },
}

noms = list(produits.keys())
best = max(produits, key=lambda k: round(sum(produits[k]["criteres"].values()) / len(produits[k]["criteres"]), 1))


def note_globale(p):
    v = list(p["criteres"].values())
    return round(sum(v) / len(v), 1)


def couleur(v):
    if v >= 7.0:
        return "#22c55e"
    elif v >= 5.0:
        return "#f59e0b"
    return "#ef4444"


def niveau_couleur(niveau):
    return {"Tracé": "#22c55e", "Partiel": "#f59e0b", "Opaque": "#ef4444"}.get(niveau, "#8b92a5")


# ------------------------------------------------------------
#  ILLUSTRATIONS TÉLÉPHONES (SVG intégré = jamais cassé)
# ------------------------------------------------------------
def phone_svg(camera, width=180):
    h = int(width * 2)
    cams = {
        "apple": (
            '<rect x="44" y="34" width="78" height="78" rx="22" fill="#1d2230" stroke="#323849" stroke-width="2"/>'
            '<circle cx="68" cy="58" r="15" fill="#0a0c12"/><circle cx="68" cy="58" r="9" fill="#232b3b"/><circle cx="64" cy="54" r="3" fill="#4b5670"/>'
            '<circle cx="98" cy="88" r="15" fill="#0a0c12"/><circle cx="98" cy="88" r="9" fill="#232b3b"/><circle cx="94" cy="84" r="3" fill="#4b5670"/>'
            '<circle cx="98" cy="58" r="6" fill="#0a0c12"/><circle cx="68" cy="88" r="5" fill="#0a0c12"/>'
        ),
        "samsung": (
            '<circle cx="64" cy="50" r="13" fill="#0a0c12"/><circle cx="64" cy="50" r="8" fill="#232b3b"/><circle cx="61" cy="47" r="3" fill="#4b5670"/>'
            '<circle cx="64" cy="84" r="13" fill="#0a0c12"/><circle cx="64" cy="84" r="8" fill="#232b3b"/><circle cx="61" cy="81" r="3" fill="#4b5670"/>'
            '<circle cx="64" cy="118" r="13" fill="#0a0c12"/><circle cx="64" cy="118" r="8" fill="#232b3b"/><circle cx="61" cy="115" r="3" fill="#4b5670"/>'
            '<circle cx="98" cy="52" r="5" fill="#0a0c12"/>'
        ),
        "pixel": (
            '<rect x="30" y="44" width="160" height="48" rx="16" fill="#1b1f2b" stroke="#323849" stroke-width="2"/>'
            '<circle cx="74" cy="68" r="14" fill="#0a0c12"/><circle cx="74" cy="68" r="9" fill="#232b3b"/><circle cx="70" cy="64" r="3" fill="#4b5670"/>'
            '<circle cx="120" cy="68" r="14" fill="#0a0c12"/><circle cx="120" cy="68" r="9" fill="#232b3b"/><circle cx="116" cy="64" r="3" fill="#4b5670"/>'
            '<rect x="150" y="61" width="14" height="14" rx="4" fill="#0a0c12"/>'
        ),
        "fairphone": (
            '<rect x="44" y="34" width="64" height="64" rx="18" fill="#1d2230" stroke="#323849" stroke-width="2"/>'
            '<circle cx="66" cy="56" r="13" fill="#0a0c12"/><circle cx="66" cy="56" r="8" fill="#232b3b"/><circle cx="63" cy="53" r="3" fill="#4b5670"/>'
            '<circle cx="90" cy="80" r="9" fill="#0a0c12"/><circle cx="90" cy="80" r="5" fill="#232b3b"/>'
            '<circle cx="40" cy="30" r="4" fill="#2a3142"/><circle cx="180" cy="30" r="4" fill="#2a3142"/>'
            '<circle cx="40" cy="410" r="4" fill="#2a3142"/><circle cx="180" cy="410" r="4" fill="#2a3142"/>'
        ),
    }
    inner = cams.get(camera, "")
    return (
        f'<svg width="{width}" height="{h}" viewBox="0 0 220 440" xmlns="http://www.w3.org/2000/svg">'
        f'<rect x="22" y="12" width="176" height="416" rx="36" fill="#13161e" stroke="#2a2f3c" stroke-width="2"/>'
        f'<rect x="28" y="18" width="164" height="404" rx="31" fill="#171b25"/>{inner}</svg>'
    )


LOGO_SVG = (
    '<svg width="78" height="78" viewBox="0 0 96 96" xmlns="http://www.w3.org/2000/svg">'
    '<defs>'
    '<linearGradient id="tileg" x1="0" y1="0" x2="1" y2="1">'
    '<stop offset="0" stop-color="#11271f"/><stop offset="1" stop-color="#0b1613"/></linearGradient>'
    '<linearGradient id="leafg" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#34d399"/><stop offset="1" stop-color="#10b981"/></linearGradient>'
    '</defs>'
    '<rect x="3" y="3" width="90" height="90" rx="24" fill="url(#tileg)" stroke="#34d399" stroke-opacity="0.45" stroke-width="1.5"/>'
    '<line x1="27" y1="52" x2="69" y2="52" stroke="#1f5a44" stroke-width="2" stroke-linecap="round"/>'
    '<path d="M48 53 L48 33" stroke="url(#leafg)" stroke-width="3.2" stroke-linecap="round" fill="none"/>'
    '<path d="M48 38 C 36 36 31 26 35 20 C 41 23 46 30 48 38 Z" fill="url(#leafg)"/>'
    '<path d="M48 36 C 60 31 65 20 63 15 C 55 18 50 27 48 36 Z" fill="url(#leafg)"/>'
    '<path d="M48 52 C 47 60 49 66 48 77" stroke="url(#leafg)" stroke-width="3" stroke-linecap="round" fill="none"/>'
    '<path d="M48 54 C 44 58 35 62 29 75" stroke="url(#leafg)" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
    '<path d="M48 54 C 53 59 61 61 67 71" stroke="url(#leafg)" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
    '<path d="M58 59 C 60 63 61 66 60 71" stroke="url(#leafg)" stroke-width="1.6" stroke-linecap="round" fill="none"/>'
    '<circle cx="48" cy="77" r="2" fill="#34d399"/>'
    '<circle cx="29" cy="75" r="2" fill="#34d399"/>'
    '<circle cx="67" cy="71" r="2" fill="#34d399"/></svg>'
)


def jauge(note, c, size=150):
    r = 72
    circ = 2 * 3.14159 * r
    portion = note / 10 * circ
    reste = circ - portion
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 190 190" xmlns="http://www.w3.org/2000/svg">'
        f'<circle cx="95" cy="95" r="{r}" fill="none" stroke="#1c2130" stroke-width="15"/>'
        f'<circle cx="95" cy="95" r="{r}" fill="none" stroke="{c}" stroke-width="15" '
        f'stroke-linecap="round" stroke-dasharray="{portion} {reste}" transform="rotate(-90 95 95)"/>'
        f'<text x="95" y="92" text-anchor="middle" font-size="50" font-weight="700" '
        f'fill="{c}" font-family="Space Grotesk, sans-serif">{note}</text>'
        f'<text x="95" y="120" text-anchor="middle" font-size="16" '
        f'fill="#8b92a5" font-family="Inter, sans-serif">sur 10</text></svg>'
    )


def barre(label, valeur):
    c = couleur(valeur)
    return (
        f'<div class="crit"><div class="crit-head"><span class="crit-label">{label}</span>'
        f'<span class="crit-val" style="color:{c}">{valeur}<span class="crit-max"> / 10</span></span></div>'
        f'<div class="track"><div class="fill" style="width:{valeur*10}%; background:{c};"></div></div></div>'
    )


def viseur_html(cible):
    phone = phone_svg(produits[cible]["cam"], width=120)
    return (
        f"<div class='scanner'>"
        f"<div class='corner tl'></div><div class='corner tr'></div>"
        f"<div class='corner bl'></div><div class='corner br'></div>"
        f"<div class='scan-line'></div>"
        f"<div class='scan-phone'>{phone}</div>"
        f"<div class='scan-text'>Analyse de l'appareil…</div></div>"
    )


# ------------------------------------------------------------
#  STYLE GLOBAL
# ------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&display=swap');
#MainMenu, header, footer {visibility: hidden;}
.block-container {padding-top: 1.2rem; padding-bottom: 3rem; max-width: 1100px;}
.stApp { background: radial-gradient(1200px 600px at 20% -10%, #15233b 0%, #0a0c12 55%); font-family: 'Inter', sans-serif; }
h1,h2,h3,h4,p,span,label,div { color: #e8eaf0; font-family: 'Inter', sans-serif; }

.riza-logo { font-family:'Space Grotesk',sans-serif; font-size:42px; font-weight:700; letter-spacing:-1px; line-height:1;
    background:linear-gradient(90deg,#34d399,#10b981); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }
.riza-tag { color:#8b92a5; font-size:15px; margin-top:4px; }
.badge { display:inline-block; margin-top:14px; background:rgba(16,185,129,0.12); border:1px solid rgba(16,185,129,0.35);
    color:#34d399; font-size:12px; font-weight:600; padding:5px 12px; border-radius:999px; }

.tile { border-radius:18px; padding:18px; min-height:215px; display:flex; flex-direction:column; justify-content:space-between;
    position:relative; overflow:hidden; box-shadow:0 8px 24px rgba(0,0,0,0.35); }
.tile-name { font-family:'Space Grotesk',sans-serif; font-weight:700; font-size:17px; color:#fff; }
.tile-brand { color:rgba(255,255,255,0.78); font-size:13px; }
.tile-score { position:absolute; top:14px; right:14px; background:rgba(0,0,0,0.38); backdrop-filter:blur(4px);
    font-family:'Space Grotesk',sans-serif; font-weight:700; font-size:16px; color:#fff; border-radius:10px; padding:4px 10px; }

.stButton > button { background:#161a24; color:#c8cdd9; border:1px solid #262b3a; border-radius:12px;
    font-weight:600; font-size:13px; transition:all 0.15s ease; }
.stButton > button:hover { border-color:#10b981; color:#fff; transform:translateY(-1px); }

.stTabs [data-baseweb="tab-list"] { gap:8px; }
.stTabs [data-baseweb="tab"] { background:#12151f; border:1px solid #232838; border-radius:12px; padding:8px 16px; color:#9aa0ac; }
.stTabs [aria-selected="true"] { background:#161a24; border-color:#10b981; color:#fff; }

.fiche { background:#12151f; border:1px solid #232838; border-radius:22px; padding:30px; margin-top:8px; }
.fiche-brand { color:#8b92a5; font-size:13px; font-weight:600; letter-spacing:1px; text-transform:uppercase; }
.fiche-name { font-family:'Space Grotesk',sans-serif; font-size:32px; font-weight:700; margin:2px 0 6px 0; }
.fiche-resume { color:#b6bccb; font-size:15px; line-height:1.6; }

.info-pill { background:#161a24; border:1px solid #262b3a; border-radius:14px; padding:14px 18px; text-align:center; }
.info-label { color:#8b92a5; font-size:12px; }
.info-value { font-family:'Space Grotesk',sans-serif; font-weight:700; font-size:18px; color:#e8eaf0; }

.crit { margin-bottom:16px; }
.crit-head { display:flex; justify-content:space-between; align-items:baseline; margin-bottom:6px; }
.crit-label { font-size:15px; font-weight:500; color:#d7dbe6; }
.crit-val { font-family:'Space Grotesk',sans-serif; font-weight:700; font-size:16px; }
.crit-max { color:#6b7280; font-size:12px; font-weight:500; }
.track { background:#1c2130; border-radius:999px; height:10px; overflow:hidden; }
.fill { height:100%; border-radius:999px; animation:grow 1.1s cubic-bezier(.22,1,.36,1); }
@keyframes grow { from { width:0; } }

.mat { display:flex; align-items:center; gap:14px; background:#161a24; border:1px solid #262b3a; border-radius:14px; padding:12px 16px; margin-bottom:10px; }
.mat-flag { font-size:24px; }
.mat-info { flex:1; }
.mat-nom { font-weight:600; font-size:15px; color:#e8eaf0; }
.mat-usage { color:#6b7280; font-weight:400; font-size:13px; }
.mat-origine { color:#8b92a5; font-size:13px; }
.mat-niveau { font-size:13px; font-weight:700; padding:4px 12px; border-radius:999px; }

.impact { background:linear-gradient(135deg,rgba(16,185,129,0.14),rgba(16,185,129,0.04)); border:1px solid rgba(16,185,129,0.3); border-radius:16px; padding:18px 20px; }
.impact-num { font-family:'Space Grotesk',sans-serif; font-weight:700; font-size:28px; color:#34d399; }

.alt { display:flex; align-items:center; gap:14px; background:#161a24; border:1px solid #262b3a; border-radius:16px; padding:14px 18px; }
.choix { display:inline-block; background:linear-gradient(90deg,#34d399,#10b981); color:#06281c; font-weight:700; font-size:12px; padding:4px 12px; border-radius:999px; }

.action { border-radius:16px; padding:18px 20px; border:1px solid #262b3a; background:#12151f; transition:all 0.15s ease; }
.action:hover { border-color:#10b981; }
.action-title { font-weight:600; font-size:15px; color:#e8eaf0; }
.action-sub { color:#8b92a5; font-size:13px; }

.scanner { position:relative; width:260px; height:340px; margin:14px auto; background:#0d1017; border-radius:20px; overflow:hidden; border:1px solid #232838; }
.corner { position:absolute; width:30px; height:30px; border:3px solid #34d399; }
.corner.tl { top:14px; left:14px; border-right:none; border-bottom:none; border-radius:6px 0 0 0; }
.corner.tr { top:14px; right:14px; border-left:none; border-bottom:none; border-radius:0 6px 0 0; }
.corner.bl { bottom:14px; left:14px; border-right:none; border-top:none; border-radius:0 0 0 6px; }
.corner.br { bottom:14px; right:14px; border-left:none; border-top:none; border-radius:0 0 6px 0; }
.scan-line { position:absolute; left:8%; width:84%; height:3px; background:linear-gradient(90deg,transparent,#34d399,transparent);
    box-shadow:0 0 12px #34d399; animation:scanmove 1.6s ease-in-out infinite; }
@keyframes scanmove { 0%{top:12%} 50%{top:80%} 100%{top:12%} }
.scan-phone { position:absolute; top:50%; left:50%; transform:translate(-50%,-55%); opacity:0.45; }
.scan-text { position:absolute; bottom:16px; width:100%; text-align:center; color:#34d399; font-size:13px; font-weight:600; }

.cmp-row { display:grid; grid-template-columns:1.4fr 1fr 1fr; gap:14px; align-items:center; padding:11px 0; border-bottom:1px solid #1c2130; }
.cmp-label { font-size:14px; color:#d7dbe6; }
.cmp-cell { display:flex; align-items:center; gap:10px; }
.cmp-val { font-family:'Space Grotesk',sans-serif; font-weight:700; width:30px; text-align:right; }
.cmp-bar { flex:1; height:8px; background:#1c2130; border-radius:999px; overflow:hidden; }
.cmp-fill { height:100%; border-radius:999px; }
</style>
""", unsafe_allow_html=True)


# ------------------------------------------------------------
#  FONCTION : afficher une fiche produit complète
# ------------------------------------------------------------
def afficher_fiche(nom):
    p = produits[nom]
    n = note_globale(p)
    c = couleur(n)

    st.markdown("<div class='fiche'>", unsafe_allow_html=True)

    col_g, col_d = st.columns([1, 1.5])
    with col_g:
        st.markdown(
            f"<div style='background:radial-gradient(circle at 50% 35%, {p['accent']}26, transparent 70%);"
            f" border-radius:20px; padding:12px; display:flex; justify-content:center;'>"
            f"{phone_svg(p['cam'], width=150)}</div>",
            unsafe_allow_html=True,
        )
    with col_d:
        marque_html = f"<div class='fiche-brand'>{p['marque']}</div>"
        if nom == best:
            marque_html = f"<div class='fiche-brand'>{p['marque']} &nbsp; <span class='choix'>★ Choix Riza</span></div>"
        st.markdown(
            marque_html
            + f"<div class='fiche-name'>{nom}</div>"
            + f"<div style='display:flex; gap:18px; align-items:center; margin-top:8px;'>"
            + f"<div>{jauge(n, c, size=130)}</div>"
            + f"<div class='fiche-resume'>{p['resume']}</div></div>",
            unsafe_allow_html=True,
        )

    st.write("")
    i1, i2, i3 = st.columns(3)
    for col, (lab, val) in zip([i1, i2, i3],
                               [("Prix neuf", p["prix_neuf"]),
                                ("Reconditionné", p["reconditionne"]),
                                ("Durée de vie", p["duree"])]):
        with col:
            st.markdown(
                f"<div class='info-pill'><div class='info-label'>{lab}</div>"
                f"<div class='info-value'>{val}</div></div>",
                unsafe_allow_html=True,
            )

    st.write("")
    st.markdown(
        f"<div class='impact'><div style='font-size:13px; color:#8b92a5;'>💡 Votre impact</div>"
        f"<div style='margin-top:2px;'><span class='impact-num'>{p['co2']} kg</span>"
        f"<span style='color:#cdd3df;'> de CO₂ évités</span></div>"
        f"<div style='color:#8b92a5; font-size:13px; margin-top:2px;'>"
        f"en prolongeant la vie de cet appareil plutôt qu'en le remplaçant par un neuf.</div></div>",
        unsafe_allow_html=True,
    )

    st.write("")
    st.markdown("##### Critères de notation")
    for label, valeur in p["criteres"].items():
        st.markdown(barre(label, valeur), unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)
    st.caption(f"📊 Note établie à partir de {p['contributions']:,} contributions communautaires et de 3 sources officielles (indice de réparabilité, fiches constructeur, données de démontage).".replace(",", " "))

    st.write("")
    st.markdown("##### ⛏️ Origine des matériaux critiques")
    st.caption("Cobalt, étain, or et terres rares sont souvent extraits dans des mines aux conditions de travail difficiles. Riza évalue la traçabilité et le respect des droits humains.")
    for m in p["materiaux"]:
        nc = niveau_couleur(m["niveau"])
        st.markdown(
            f"<div class='mat'><span class='mat-flag'>{m['flag']}</span>"
            f"<div class='mat-info'><div class='mat-nom'>{m['nom']} <span class='mat-usage'>· {m['usage']}</span></div>"
            f"<div class='mat-origine'>{m['origine']}</div></div>"
            f"<span class='mat-niveau' style='background:{nc}22; color:{nc};'>{m['niveau']}</span></div>",
            unsafe_allow_html=True,
        )

    # Suggestion d'alternative si ce n'est pas le mieux noté
    if nom != best:
        b = produits[best]
        nb = note_globale(b)
        st.write("")
        st.markdown(
            f"<div class='alt'><div>{phone_svg(b['cam'], 44)}</div>"
            f"<div style='flex:1;'><div style='font-size:12px; color:#8b92a5;'>Une alternative mieux notée</div>"
            f"<div style='font-weight:700; font-size:16px;'>{best} — {nb} / 10</div></div>"
            f"<span class='choix'>★ Choix Riza</span></div>",
            unsafe_allow_html=True,
        )

    st.write("")
    st.markdown("##### Prolongez la vie de ce produit")
    a1, a2 = st.columns(2)
    with a1:
        st.markdown(
            "<div class='action'><div class='action-title'>🔧 Réparer près de chez moi</div>"
            "<div class='action-sub'>Trouvez un réparateur agréé et des pièces détachées.</div></div>",
            unsafe_allow_html=True,
        )
    with a2:
        st.markdown(
            "<div class='action'><div class='action-title'>♻️ Acheter reconditionné</div>"
            "<div class='action-sub'>Comparez les offres reconditionnées vérifiées.</div></div>",
            unsafe_allow_html=True,
        )


# ------------------------------------------------------------
#  ÉTAT
# ------------------------------------------------------------
if "produit" not in st.session_state:
    st.session_state.produit = "Fairphone 5"
if "scanned" not in st.session_state:
    st.session_state.scanned = None

# ------------------------------------------------------------
#  BARRE LATÉRALE : pitch
# ------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🌱 Riza")
    st.markdown("**Le problème**")
    st.caption("L'origine, la fabrication et la durée de vie des produits tech sont opaques — même pour les fabricants.")
    st.markdown("**La solution**")
    st.caption("Scanner ou rechercher un appareil pour connaître en un instant sa durabilité, l'origine de ses composants et le respect des droits humains.")
    st.markdown("**Le moment**")
    st.caption("Le Passeport Numérique de Produit européen rendra ces données obligatoires dès 2027, à commencer par les batteries.")
    st.markdown("---")
    st.caption("Indépendance totale : aucun financement des marques notées.")

# ------------------------------------------------------------
#  EN-TÊTE
# ------------------------------------------------------------
st.markdown(
    f"<div style='display:flex; align-items:center; gap:16px; margin-bottom:4px;'>{LOGO_SVG}"
    f"<div><div class='riza-logo'>Riza</div>"
    f"<div class='riza-tag'>Notez la durabilité de votre tech.</div></div></div>"
    f"<div class='badge'>● Conforme au Passeport Numérique de Produit · 2027</div>",
    unsafe_allow_html=True,
)
st.write("")

# ------------------------------------------------------------
#  ONGLETS
# ------------------------------------------------------------
tab_decouvrir, tab_scan, tab_comparer = st.tabs(["🔍 Découvrir", "📷 Scanner", "⚖️ Comparer"])

# ---- ONGLET DÉCOUVRIR ----
with tab_decouvrir:
    q = st.text_input("Rechercher un appareil", placeholder="iPhone, Samsung, Fairphone…", label_visibility="collapsed")
    if q:
        filtres = [x for x in noms if q.lower() in x.lower() or q.lower() in produits[x]["marque"].lower()]
    else:
        filtres = noms

    if not filtres:
        st.info("Aucun appareil trouvé. Essayez « iPhone », « Pixel », « Fairphone »…")
    else:
        for i in range(0, len(filtres), 2):
            cols = st.columns(2)
            for col, nom in zip(cols, filtres[i:i + 2]):
                p = produits[nom]
                n = note_globale(p)
                with col:
                    st.markdown(
                        f"<div class='tile' style='background:{p['grad']};'>"
                        f"<div class='tile-score'>{n}</div>"
                        f"<div style='display:flex; justify-content:center;'>{phone_svg(p['cam'], width=66)}</div>"
                        f"<div><div class='tile-name'>{nom}</div>"
                        f"<div class='tile-brand'>{p['marque']}</div></div></div>",
                        unsafe_allow_html=True,
                    )
                    if st.button("Voir la fiche →", key=f"btn_{nom}", use_container_width=True):
                        st.session_state.produit = nom

    st.markdown("---")
    afficher_fiche(st.session_state.produit)

# ---- ONGLET SCANNER ----
with tab_scan:
    st.markdown("##### 📷 Scanner un appareil")
    st.caption("Pointez l'appareil photo vers un produit pour obtenir instantanément sa fiche Riza.")
    cible = st.selectbox("Simuler la détection de :", noms, index=noms.index("iPhone 15"))
    placeholder = st.empty()
    if st.button("📷 Lancer le scan", use_container_width=True):
        placeholder.markdown(viseur_html(cible), unsafe_allow_html=True)
        time.sleep(1.8)
        placeholder.empty()
        st.session_state.scanned = cible
    st.caption("🔬 Prototype : la reconnaissance par caméra sera intégrée dans la version finale, connectée au Passeport Numérique de Produit.")

    if st.session_state.scanned:
        st.success(f"✅ Appareil identifié : {st.session_state.scanned}")
        afficher_fiche(st.session_state.scanned)

# ---- ONGLET COMPARER ----
with tab_comparer:
    st.markdown("##### ⚖️ Comparer deux appareils")
    cca, ccb = st.columns(2)
    with cca:
        a = st.selectbox("Appareil A", noms, index=0, key="cmpA")
    with ccb:
        b = st.selectbox("Appareil B", noms, index=1, key="cmpB")

    pa, pb = produits[a], produits[b]
    na, nb = note_globale(pa), note_globale(pb)

    if na > nb:
        st.markdown(f"🏆 **{a}** obtient une meilleure note globale ({na} contre {nb}).")
    elif nb > na:
        st.markdown(f"🏆 **{b}** obtient une meilleure note globale ({nb} contre {na}).")
    else:
        st.markdown(f"🤝 Les deux appareils sont à égalité ({na} / 10).")

    ha, hb = st.columns(2)
    for col, nom_, p_, n_ in [(ha, a, pa, na), (hb, b, pb, nb)]:
        with col:
            st.markdown(
                f"<div style='text-align:center;'>{phone_svg(p_['cam'], width=90)}"
                f"<div style='font-family:Space Grotesk,sans-serif; font-weight:700; font-size:18px; margin-top:6px;'>{nom_}</div>"
                f"<div>{jauge(n_, couleur(n_), size=120)}</div></div>",
                unsafe_allow_html=True,
            )

    st.write("")
    rows = (
        f"<div class='cmp-row'><div class='cmp-label' style='color:#8b92a5; font-size:12px;'>CRITÈRE</div>"
        f"<div class='cmp-label' style='text-align:right; color:#8b92a5; font-size:12px;'>{a}</div>"
        f"<div class='cmp-label' style='text-align:right; color:#8b92a5; font-size:12px;'>{b}</div></div>"
    )
    for label in pa["criteres"]:
        vA = pa["criteres"][label]
        vB = pb["criteres"][label]
        cA, cB = couleur(vA), couleur(vB)
        rows += (
            f"<div class='cmp-row'><div class='cmp-label'>{label}</div>"
            f"<div class='cmp-cell'><div class='cmp-bar'><div class='cmp-fill' style='width:{vA*10}%; background:{cA};'></div></div>"
            f"<span class='cmp-val' style='color:{cA};'>{vA}</span></div>"
            f"<div class='cmp-cell'><div class='cmp-bar'><div class='cmp-fill' style='width:{vB*10}%; background:{cB};'></div></div>"
            f"<span class='cmp-val' style='color:{cB};'>{vB}</span></div></div>"
        )
    st.markdown(rows, unsafe_allow_html=True)

st.write("")
st.caption("Prototype · données illustratives · Riza — du grec ῥίζα, « racine ».")
