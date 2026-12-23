import io
import os
import base64
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from PIL import Image, ImageDraw

st.set_page_config(
    page_title="Vectoria — Linear Algebra Project (Group 8)",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)

RESAMPLE_BICUBIC = Image.Resampling.BICUBIC if hasattr(Image, "Resampling") else Image.BICUBIC

# ==============================================================================
# HELPERS: FORMATTING, AVATARS & SAMPLE IMAGE
# ==============================================================================
def fmt(x, d=2):
    val = float(x)
    if abs(val) < 1e-9:
        val = 0.0
    return f"{val:.{d}f}"

def safe_unit(vec):
    n = float(np.linalg.norm(vec))
    return (vec / n if n > 1e-12 else np.zeros_like(vec, dtype=float)), n

def make_default_avatar(bg_hex, hair_hex, shirt_hex, accent_hex):
    svg = f"""
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
        <defs>
            <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0%" stop-color="{bg_hex}"/>
                <stop offset="100%" stop-color="{accent_hex}"/>
            </linearGradient>
        </defs>
        <rect width="200" height="200" rx="100" fill="url(#g)"/>
        <circle cx="100" cy="78" r="36" fill="#FDE6D8"/>
        <path d="M64 74 C64 42, 136 42, 136 74 C132 56, 68 56, 64 74 Z" fill="{hair_hex}"/>
        <circle cx="88" cy="78" r="3.5" fill="#1E293B"/>
        <circle cx="112" cy="78" r="3.5" fill="#1E293B"/>
        <path d="M92 91 Q100 97 108 91" stroke="#C26D53" stroke-width="3" fill="none" stroke-linecap="round"/>
        <path d="M42 185 C46 138, 154 138, 158 185 Z" fill="{shirt_hex}"/>
    </svg>
    """.strip()
    b64 = base64.b64encode(svg.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{b64}"

def load_member_photo(base_name, fallback_uri):
    for ext in ["jpg", "jpeg", "png", "webp", "JPG", "JPEG", "PNG", "WEBP"]:
        filename = f"{base_name}.{ext}"
        if os.path.exists(filename):
            with open(filename, "rb") as f:
                raw = f.read()
            mime = "image/jpeg" if ext.lower() in ["jpg", "jpeg"] else f"image/{ext.lower()}"
            b64 = base64.b64encode(raw).decode("utf-8")
            return f"data:{mime};base64,{b64}"
    return fallback_uri

def generate_sample_grid_image():
    w, h = 480, 360
    img = Image.new("RGB", (w, h), (241, 245, 249))
    draw = ImageDraw.Draw(img)

    for x in range(0, w, 30):
        draw.line([(x, 0), (x, h)], fill=(203, 213, 225), width=1)
    for y in range(0, h, 30):
        draw.line([(0, y), (w, y)], fill=(203, 213, 225), width=1)

    draw.line([(w // 2, 0), (w // 2, h)], fill=(100, 116, 139), width=2)
    draw.line([(0, h // 2), (w, h // 2)], fill=(100, 116, 139), width=2)
    draw.text((w - 22, h // 2 + 6), "+X", fill=(71, 85, 105))
    draw.text((w // 2 + 6, 8), "+Y", fill=(71, 85, 105))

    draw.rounded_rectangle([95, 75, 385, 285], radius=22, fill=(255, 255, 255), outline=(29, 78, 216), width=4)
    draw.polygon([(240, 105), (165, 215), (315, 215)], fill=(37, 99, 235), outline=(30, 58, 138))
    draw.ellipse([217, 152, 263, 198], fill=(13, 148, 136), outline=(15, 118, 110), width=3)
    draw.rectangle([175, 228, 305, 242], fill=(219, 234, 254), outline=(37, 99, 235), width=1)
    draw.text((196, 252), "VECTORIA  2D", fill=(15, 23, 42))
    return img

def add_2d_vector(fig, x0, y0, x1, y1, name, color, dash="solid", width=3):
    fig.add_trace(go.Scatter(
        x=[x0, x1], y=[y0, y1], mode="lines+markers",
        name=name,
        line=dict(color=color, width=width, dash=dash),
        marker=dict(size=[4, 8], color=color),
        hovertemplate=f"{name}: (%{{x:.2f}}, %{{y:.2f}})<extra></extra>"
    ))
    if np.hypot(x1 - x0, y1 - y0) > 1e-6:
        fig.add_annotation(
            x=x1, y=y1, ax=x0, ay=y0,
            xref="x", yref="y", axref="x", ayref="y",
            showarrow=True, arrowhead=3, arrowsize=1.15,
            arrowwidth=max(width - 0.5, 1.5), arrowcolor=color
        )

def add_3d_vector(fig, p0, p1, name, color, dash="solid", width=6):
    fig.add_trace(go.Scatter3d(
        x=[p0[0], p1[0]], y=[p0[1], p1[1]], z=[p0[2], p1[2]],
        mode="lines+markers+text", name=name,
        text=["", name], textposition="top center",
        line=dict(color=color, width=width, dash=dash),
        marker=dict(size=[3, 5], color=color),
        hovertemplate=f"{name}: (%{{x:.2f}}, %{{y:.2f}}, %{{z:.2f}})<extra></extra>"
    ))

DEFAULT_AVATARS = [
    load_member_photo("member1", make_default_avatar("#DBEAFE", "#1E3A8A", "#2563EB", "#BFDBFE")),
    load_member_photo("member2", make_default_avatar("#CCFBF1", "#115E59", "#0D9488", "#99F6E4")),
    load_member_photo("member3", make_default_avatar("#E0E7FF", "#312E81", "#4F46E5", "#C7D2FE"))
]

# ==============================================================================
# CLEAN NORDIC SLATE & OCEAN BLUE THEME CSS
# ==============================================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');

.stApp {
    background-color: #F4F6F9;
    color: #1E293B;
    font-family: 'Inter', sans-serif;
}
h1, h2, h3, h4 {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    color: #0F172A !important;
    letter-spacing: -0.02em;
}
p, label, .stMarkdown {
    color: #334155;
}
[data-testid="stSidebar"] {
    background-color: #EEF2F6;
    border-right: 1px solid #CBD5E1;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span {
    color: #0F172A;
}
[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    border-radius: 12px;
    padding: 0.72rem 0.95rem;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 700;
    font-size: 0.88rem;
    letter-spacing: 0.01em;
    text-align: left;
    margin-bottom: 0.45rem;
    transition: all 0.18s ease;
}
[data-testid="stSidebar"] button[kind="primary"] {
    background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 100%) !important;
    color: #FFFFFF !important;
    border: none !important;
    box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25) !important;
}
[data-testid="stSidebar"] button[kind="primary"] * {
    color: #FFFFFF !important;
}
[data-testid="stSidebar"] button[kind="secondary"] {
    background-color: #FFFFFF !important;
    color: #1E293B !important;
    border: 1px solid #CBD5E1 !important;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04) !important;
}
[data-testid="stSidebar"] button[kind="secondary"]:hover {
    background-color: #E0F2FE !important;
    border-color: #38BDF8 !important;
    color: #0369A1 !important;
}
.stButton > button {
    background-color: #FFFFFF;
    color: #1E293B;
    border: 1px solid #CBD5E1;
    border-radius: 10px;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 600;
    box-shadow: 0 1px 4px rgba(15, 23, 42, 0.05);
    transition: all 0.18s ease;
}
.stButton > button:hover {
    background-color: #EFF6FF;
    border-color: #3B82F6;
    color: #1D4ED8;
}
.hero-box {
    background: linear-gradient(135deg, #FFFFFF 0%, #F8FAFC 100%);
    border: 1px solid #DCE4EE;
    border-left: 5px solid #2563EB;
    box-shadow: 0 4px 20px rgba(15, 23, 42, 0.04);
    padding: 1.45rem 1.8rem;
    border-radius: 18px;
    margin-bottom: 1.35rem;
}
.hero-pill {
    display: inline-block;
    background-color: #EFF6FF;
    color: #1D4ED8;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.73rem;
    font-weight: 700;
    padding: 4px 11px;
    border-radius: 999px;
    border: 1px solid #BFDBFE;
    margin-bottom: 0.5rem;
}
.hero-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.95rem;
    font-weight: 800;
    color: #0F172A;
    margin: 0;
    line-height: 1.18;
}
.hero-desc {
    font-size: 0.94rem;
    color: #475569;
    margin-top: 0.4rem;
    margin-bottom: 0;
}
.member-card {
    background: #FFFFFF;
    border: 1px solid #DCE4EE;
    border-radius: 20px;
    padding: 1.7rem 1.25rem;
    text-align: center;
    box-shadow: 0 6px 20px rgba(15, 23, 42, 0.05);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    min-height: 360px;
}
.member-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 26px rgba(37, 99, 235, 0.10);
}
.member-photo {
    width: 132px !important;
    height: 132px !important;
    min-width: 132px !important;
    min-height: 132px !important;
    max-width: 132px !important;
    max-height: 132px !important;
    border-radius: 50% !important;
    object-fit: cover !important;
    object-position: center 20% !important;
    display: block !important;
    margin: 0 auto 1rem auto !important;
    border: 4px solid #DBEAFE !important;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.12) !important;
}
.member-badge {
    display: inline-block;
    padding: 3px 13px;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 700;
    font-family: 'JetBrains Mono', monospace;
    margin-bottom: 0.4rem;
}
.member-name {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 700;
    font-size: 1.18rem;
    line-height: 1.25;
    color: #0F172A;
    text-align: center;
    width: 100%;
    min-height: 3.0rem;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0.2rem 0 0.2rem 0;
}
.member-id {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.85rem;
    color: #1D4ED8;
    background: #EFF6FF;
    border: 1px solid #BFDBFE;
    padding: 3px 12px;
    border-radius: 8px;
    margin-bottom: 0.9rem;
}
.member-role {
    border-top: 1px dashed #CBD5E1;
    padding-top: 0.75rem;
    font-size: 0.88rem;
    color: #475569;
    text-align: center;
    width: 100%;
    line-height: 1.45;
}
.soft-card {
    background: #FFFFFF;
    border: 1px solid #DCE4EE;
    border-radius: 16px;
    padding: 1.05rem 1.25rem;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04);
    margin-bottom: 0.9rem;
}
.op-card-header {
    background: #FFFFFF;
    border: 1px solid #DCE4EE;
    border-radius: 12px;
    padding: 0.65rem 0.9rem;
    margin-bottom: 0.5rem;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.03);
}
.op-badge {
    display: inline-block;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    font-weight: 700;
    padding: 2px 9px;
    border-radius: 999px;
    margin-bottom: 0.2rem;
}
.op-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.0rem;
    font-weight: 800;
    color: #0F172A;
    margin: 0;
}
.op-sub {
    font-size: 0.78rem;
    color: #64748B;
    margin: 0.1rem 0 0 0;
}
.matrix-banner {
    background: #FFFFFF;
    border: 1.5px solid #BFDBFE;
    border-radius: 14px;
    padding: 0.9rem 1.15rem;
    box-shadow: 0 4px 14px rgba(37, 99, 235, 0.05);
    margin-bottom: 0.9rem;
}
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE4EE;
    box-shadow: 0 3px 10px rgba(15, 23, 42, 0.04);
    padding: 0.85rem 1rem;
    border-radius: 14px;
}
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# SESSION STATE DEFAULTS (SAFE FOR RELOADS & CALLBACKS)
# ==============================================================================
VALID_PAGES = {"team", "vectors", "transform"}
if "active_page" not in st.session_state or st.session_state.active_page not in VALID_PAGES:
    st.session_state.active_page = "team"

if "team_members" not in st.session_state:
    st.session_state.team_members = [
        {
            "Name": "Reyfa Nabila Putri (Team Leader)",
            "ID": "004202500123",
            "Role": "Vector Operations Engine & 2D/3D Mathematical Modeling",
            "Photo": DEFAULT_AVATARS[0],
            "BadgeBg": "#DBEAFE",
            "BadgeColor": "#1D4ED8"
        },
        {
            "Name": "Bunga Gembira",
            "ID": "004202300037",
            "Role": "2D/3D Interactive Visualization & Geometric Analysis",
            "Photo": DEFAULT_AVATARS[1],
            "BadgeBg": "#CCFBF1",
            "BadgeColor": "#0F766E"
        },
        {
            "Name": "Kenzie Adityawarman",
            "ID": "00420250008",
            "Role": "2D Matrix Image Transformations & UI Design",
            "Photo": DEFAULT_AVATARS[2],
            "BadgeBg": "#E0E7FF",
            "BadgeColor": "#4338CA"
        }
    ]

VEC_DEFAULTS = {
    "u_x": 3.0, "u_y": 2.0, "u_z": 1.5,
    "v_x": 1.0, "v_y": 4.0, "v_z": 2.0,
    "k_val": 1.5
}
for k, v in VEC_DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

REF_OPTIONS = [
    "None (Identity Matrix)",
    "Horizontal Flip (Reflect across Y-axis)",
    "Vertical Flip (Reflect across X-axis)",
    "Both Axes (Reflect through Origin)"
]
TR_DEFAULTS = {
    "tr_rot": 0,
    "tr_sx": 1.0, "tr_sy": 1.0,
    "tr_ref": REF_OPTIONS[0],
    "tr_shx": 0.0, "tr_shy": 0.0,
    "tr_tx": 0, "tr_ty": 0
}
for k, v in TR_DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

def set_vec_preset(ux, uy, uz, vx, vy, vz, k):
    st.session_state.u_x = float(ux)
    st.session_state.u_y = float(uy)
    st.session_state.u_z = float(uz)
    st.session_state.v_x = float(vx)
    st.session_state.v_y = float(vy)
    st.session_state.v_z = float(vz)
    st.session_state.k_val = float(k)

def set_tr_preset(rot, sx, sy, ref, shx, shy, tx, ty):
    st.session_state.tr_rot = int(rot)
    st.session_state.tr_sx = float(sx)
    st.session_state.tr_sy = float(sy)
    st.session_state.tr_ref = ref
    st.session_state.tr_shx = float(shx)
    st.session_state.tr_shy = float(shy)
    st.session_state.tr_tx = int(tx)
    st.session_state.tr_ty = int(ty)

# ==============================================================================
# SIDEBAR NAVIGATION (3 MENUS)
# ==============================================================================
with st.sidebar:
    st.markdown("### 📐 Vectoria")
    st.caption("GROUP 8 · IE CLASS 2 · LINEAR ALGEBRA")
    st.markdown("---")

    nav_items = [
        ("team", "👥  1. Team Profile"),
        ("vectors", "📊  2. Vector Operations (2D & 3D)"),
        ("transform", "🖼️  3. Image Transformations")
    ]
    for page_key, page_label in nav_items:
        btn_type = "primary" if st.session_state.active_page == page_key else "secondary"
        if st.button(page_label, key=f"nav_{page_key}", type=btn_type):
            st.session_state.active_page = page_key
            st.rerun()

    st.markdown("---")
    st.markdown("**Class:** `IE Class 2`")
    st.markdown("**Group:** `Group 8 — Vectoria`")
    st.markdown("**Modules:** `3 Interactive Menus`")

# ==============================================================================
# MENU 1: TEAM PROFILE (NAME, PHOTO, SID)
# ==============================================================================
if st.session_state.active_page == "team":
    st.markdown("""
    <div class="hero-box">
        <div class="hero-pill">MENU 01 // GROUP 8 · IE CLASS 2</div>
        <h1 class="hero-title">Vectoria — Team Profile</h1>
        <p class="hero-desc">Linear Algebra Final Project featuring interactive 2D/3D vector operations, geometric visualizations, and 2D matrix image transformations.</p>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(3)
    for idx, member in enumerate(st.session_state.team_members):
        with cols[idx]:
            st.markdown(f"""
            <div class="member-card">
                <img src="{member['Photo']}" class="member-photo" alt="{member['Name']}"/>
                <div>
                    <span class="member-badge" style="background:{member['BadgeBg']}; color:{member['BadgeColor']};">MEMBER 0{idx+1}</span>
                </div>
                <div class="member-name">{member['Name']}</div>
                <div class="member-id">SID · {member['ID']}</div>
                <div class="member-role">{member['Role']}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    with st.expander("✏️ Edit Team Profiles & Preview Temporary Photo"):
        st.caption("Upload permanently by naming files `member1.jpeg`, `member2.jpeg`, and `member3.jpeg` inside your GitHub repository.")
        with st.form("edit_team_form"):
            updated_members = []
            for idx, member in enumerate(st.session_state.team_members):
                st.markdown(f"**Member 0{idx+1}**")
                c1, c2, c3, c4 = st.columns([1.3, 0.9, 1.8, 1.3])
                with c1:
                    nama = st.text_input("Full Name", value=member["Name"], key=f"nama_{idx}")
                with c2:
                    nim = st.text_input("Student ID (SID)", value=member["ID"], key=f"nim_{idx}")
                with c3:
                    peran = st.text_input("Role / Contribution", value=member["Role"], key=f"peran_{idx}")
                with c4:
                    uploaded_photo = st.file_uploader("Upload Photo", type=["png", "jpg", "jpeg", "webp"], key=f"photo_{idx}")

                photo_uri = member["Photo"]
                if uploaded_photo is not None:
                    raw_bytes = uploaded_photo.getvalue()
                    mime = uploaded_photo.type or "image/png"
                    photo_uri = f"data:{mime};base64,{base64.b64encode(raw_bytes).decode('utf-8')}"

                updated_members.append({
                    "Name": nama, "ID": nim, "Role": peran, "Photo": photo_uri,
                    "BadgeBg": member["BadgeBg"], "BadgeColor": member["BadgeColor"]
                })

            if st.form_submit_button("Save Changes"):
                st.session_state.team_members = updated_members
                st.success("Team profile updated for this session.")
                st.rerun()

# ==============================================================================
# MENU 2: VECTOR OPERATIONS & VISUALIZATION (2D & 3D)
# ==============================================================================
elif st.session_state.active_page == "vectors":
    st.markdown("""
    <div class="hero-box">
        <div class="hero-pill">MENU 02 // VECTOR CALCULATOR & PLOTTER</div>
        <h1 class="hero-title">Vector Operations & Visualization (2D / 3D)</h1>
        <p class="hero-desc">Compute vector addition, subtraction, scalar multiplication, dot product, angle, projection, and cross product with interactive 2D and 3D plots.</p>
    </div>
    """, unsafe_allow_html=True)

    mode_col, preset_col = st.columns([1.2, 2.2])
    with mode_col:
        dim_mode = st.radio(
            "Coordinate Space:",
            ["2D Space (ℝ²)", "3D Space (ℝ³)"],
            horizontal=True
        )
    is_3d = dim_mode.startswith("3D")

    with preset_col:
        st.write("**Quick Vector Examples:**")
        vp1, vp2, vp3 = st.columns(3)
        vp1.button("Default", on_click=set_vec_preset, args=(3, 2, 1.5, 1, 4, 2, 1.5), use_container_width=True)
        vp2.button("Orthogonal (90°)", on_click=set_vec_preset, args=(4, 0, 0, 0, 4, 0, 1.5), use_container_width=True)
        vp3.button("Parallel (0°)", on_click=set_vec_preset, args=(2, 1, 1, 4, 2, 2, -1.0), use_container_width=True)

    # Inputs for Vector u, Vector v, Scalar k
    in_c1, in_c2, in_c3 = st.columns([1.2, 1.2, 0.8])
    with in_c1:
        st.markdown("**Vector u** (Ocean Blue)")
        uc = st.columns(3 if is_3d else 2)
        ux = uc[0].number_input("uₓ", step=0.5, key="u_x")
        uy = uc[1].number_input("uᵧ", step=0.5, key="u_y")
        uz = uc[2].number_input("u_z", step=0.5, key="u_z") if is_3d else 0.0

    with in_c2:
        st.markdown("**Vector v** (Teal)")
        vc = st.columns(3 if is_3d else 2)
        vx = vc[0].number_input("vₓ", step=0.5, key="v_x")
        vy = vc[1].number_input("vᵧ", step=0.5, key="v_y")
        vz = vc[2].number_input("v_z", step=0.5, key="v_z") if is_3d else 0.0

    with in_c3:
        st.markdown("**Scalar Multiplier (k)**")
        k_val = st.number_input("k (for k·u)", step=0.5, key="k_val")

    u = np.array([ux, uy, uz], dtype=float) if is_3d else np.array([ux, uy], dtype=float)
    v = np.array([vx, vy, vz], dtype=float) if is_3d else np.array([vx, vy], dtype=float)

    u_unit, norm_u = safe_unit(u)
    v_unit, norm_v = safe_unit(v)
    u_plus_v = u + v
    u_minus_v = u - v
    ku = k_val * u
    dot_uv = float(np.dot(u, v))
    dist_uv = float(np.linalg.norm(u - v))

    if norm_u > 1e-12 and norm_v > 1e-12:
        cos_theta = float(np.clip(dot_uv / (norm_u * norm_v), -1.0, 1.0))
        theta_rad = float(np.arccos(cos_theta))
        theta_deg = float(np.degrees(theta_rad))
    else:
        cos_theta, theta_rad, theta_deg = 0.0, 0.0, 0.0

    if norm_v > 1e-12:
        proj_scalar = dot_uv / (norm_v ** 2)
        proj_uv = proj_scalar * v
    else:
        proj_scalar = 0.0
        proj_uv = np.zeros_like(v)

    if is_3d:
        cross_uv = np.cross(u, v)
        area_para = float(np.linalg.norm(cross_uv))
    else:
        det_2d = float(u[0] * v[1] - u[1] * v[0])
        area_para = abs(det_2d)

    # Display layer toggles
    st.markdown("**Display on Graph:**")
    tg_cols = st.columns(5 if is_3d else 4)
    show_add = tg_cols[0].checkbox("u + v (Parallelogram)", value=True)
    show_sub = tg_cols[1].checkbox("u − v", value=False)
    show_ku = tg_cols[2].checkbox("k · u", value=False)
    show_proj = tg_cols[3].checkbox("projᵥ(u)", value=True)
    show_cross = tg_cols[4].checkbox("u × v (Normal)", value=True) if is_3d else False

    # Plot + Key Metrics Side by Side
    plot_col, calc_col = st.columns([1.35, 1.05])

    with plot_col:
        if not is_3d:
            all_pts = [np.array([0.0, 0.0]), u, v]
            if show_add:
                all_pts.append(u_plus_v)
            if show_sub:
                all_pts.append(u_minus_v)
            if show_ku:
                all_pts.append(ku)
            if show_proj:
                all_pts.append(proj_uv)
            max_abs = max(float(np.max(np.abs(np.vstack(all_pts)))), 3.0) * 1.28

            fig = go.Figure()
            if show_add:
                fig.add_trace(go.Scatter(
                    x=[u[0], u_plus_v[0], v[0]],
                    y=[u[1], u_plus_v[1], v[1]],
                    mode="lines", showlegend=False,
                    line=dict(color="#94A3B8", width=1.6, dash="dot")
                ))
            if show_proj and norm_v > 1e-12:
                fig.add_trace(go.Scatter(
                    x=[u[0], proj_uv[0]], y=[u[1], proj_uv[1]],
                    mode="lines", showlegend=False,
                    line=dict(color="#D97706", width=1.6, dash="dash")
                ))

            add_2d_vector(fig, 0, 0, u[0], u[1], "u", "#1D4ED8", width=3.5)
            add_2d_vector(fig, 0, 0, v[0], v[1], "v", "#0D9488", width=3.5)
            if show_add:
                add_2d_vector(fig, 0, 0, u_plus_v[0], u_plus_v[1], "u + v", "#4F46E5", width=3)
            if show_sub:
                add_2d_vector(fig, 0, 0, u_minus_v[0], u_minus_v[1], "u − v", "#E11D48", dash="dash", width=2.5)
            if show_ku:
                add_2d_vector(fig, 0, 0, ku[0], ku[1], f"{fmt(k_val, 1)}u", "#0284C7", dash="dashdot", width=2.5)
            if show_proj and norm_v > 1e-12:
                add_2d_vector(fig, 0, 0, proj_uv[0], proj_uv[1], "projᵥ(u)", "#D97706", width=3)

            fig.update_layout(
                title="2D Vector Space Plot (ℝ²)",
                paper_bgcolor="#FFFFFF", plot_bgcolor="#F8FAFC",
                font=dict(family="Inter", color="#0F172A"),
                xaxis=dict(range=[-max_abs, max_abs], zeroline=True, zerolinecolor="#64748B", zerolinewidth=1.5, gridcolor="#E2E8F0", title="X"),
                yaxis=dict(range=[-max_abs, max_abs], zeroline=True, zerolinecolor="#64748B", zerolinewidth=1.5, gridcolor="#E2E8F0", title="Y", scaleanchor="x", scaleratio=1),
                height=470, margin=dict(l=20, r=20, t=48, b=20),
                legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="right", x=1)
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            all_pts = [np.array([0.0, 0.0, 0.0]), u, v]
            if show_add:
                all_pts.append(u_plus_v)
            if show_sub:
                all_pts.append(u_minus_v)
            if show_ku:
                all_pts.append(ku)
            if show_proj:
                all_pts.append(proj_uv)
            if show_cross:
                all_pts.append(cross_uv)
            max_abs = max(float(np.max(np.abs(np.vstack(all_pts)))), 3.0) * 1.2

            fig3d = go.Figure()
            if show_add or show_cross:
                fig3d.add_trace(go.Mesh3d(
                    x=[0.0, u[0], u_plus_v[0], v[0]],
                    y=[0.0, u[1], u_plus_v[1], v[1]],
                    z=[0.0, u[2], u_plus_v[2], v[2]],
                    i=[0, 0], j=[1, 2], k=[2, 3],
                    opacity=0.20, color="#3B82F6", name="Span Area"
                ))

            add_3d_vector(fig3d, [0, 0, 0], u, "u", "#1D4ED8", width=7)
            add_3d_vector(fig3d, [0, 0, 0], v, "v", "#0D9488", width=7)
            if show_add:
                add_3d_vector(fig3d, [0, 0, 0], u_plus_v, "u + v", "#4F46E5", width=6)
            if show_sub:
                add_3d_vector(fig3d, [0, 0, 0], u_minus_v, "u − v", "#E11D48", dash="dash", width=5)
            if show_ku:
                add_3d_vector(fig3d, [0, 0, 0], ku, f"{fmt(k_val, 1)}u", "#0284C7", dash="dash", width=5)
            if show_proj and norm_v > 1e-12:
                fig3d.add_trace(go.Scatter3d(
                    x=[u[0], proj_uv[0]], y=[u[1], proj_uv[1]], z=[u[2], proj_uv[2]],
                    mode="lines", showlegend=False,
                    line=dict(color="#D97706", width=3, dash="dash")
                ))
                add_3d_vector(fig3d, [0, 0, 0], proj_uv, "projᵥ(u)", "#D97706", width=5)
            if show_cross:
                add_3d_vector(fig3d, [0, 0, 0], cross_uv, "u × v", "#7C3AED", width=6)

            fig3d.update_layout(
                title="3D Vector Space Plot (ℝ³)",
                paper_bgcolor="#FFFFFF",
                font=dict(family="Inter", color="#0F172A"),
                scene=dict(
                    bgcolor="#F8FAFC",
                    xaxis=dict(range=[-max_abs, max_abs], title="X", gridcolor="#CBD5E1"),
                    yaxis=dict(range=[-max_abs, max_abs], title="Y", gridcolor="#CBD5E1"),
                    zaxis=dict(range=[-max_abs, max_abs], title="Z", gridcolor="#CBD5E1"),
                    aspectmode="cube"
                ),
                height=490, margin=dict(l=0, r=0, t=42, b=0)
            )
            st.plotly_chart(fig3d, use_container_width=True)

    with calc_col:
        mc1, mc2 = st.columns(2)
        mc1.metric("Dot Product (u · v)", fmt(dot_uv, 3))
        mc2.metric("Angle (θ)", f"{fmt(theta_deg, 2)}°")
        mc3, mc4 = st.columns(2)
        mc3.metric("‖u‖ & ‖v‖", f"{fmt(norm_u, 2)} | {fmt(norm_v, 2)}")
        mc4.metric("Parallelogram Area", fmt(area_para, 3))

        if abs(dot_uv) < 1e-6 and norm_u > 1e-12 and norm_v > 1e-12:
            st.success("Relationship: **Orthogonal (⊥)** — angle is 90°.")
        elif abs(abs(cos_theta) - 1.0) < 1e-6 and norm_u > 1e-12 and norm_v > 1e-12:
            st.info("Relationship: **Parallel / Collinear**.")
        else:
            st.info(f"Cosine Similarity: **cos(θ) = {fmt(cos_theta, 4)}** ({fmt(theta_rad, 3)} rad)")

        vec_str = lambda arr: "(" + ", ".join(fmt(x, 2) for x in arr) + ")"
        st.latex(rf"\mathbf{{u}} = {vec_str(u)}, \quad \mathbf{{v}} = {vec_str(v)}")
        st.latex(rf"\mathbf{{u}} + \mathbf{{v}} = {vec_str(u_plus_v)}")
        st.latex(rf"\mathbf{{u}} - \mathbf{{v}} = {vec_str(u_minus_v)} \quad (\|\mathbf{{u}}-\mathbf{{v}}\| = {fmt(dist_uv, 3)})")
        st.latex(rf"{fmt(k_val, 2)}\mathbf{{u}} = {vec_str(ku)}")
        st.latex(rf"\hat{{\mathbf{{u}}}} = {vec_str(u_unit)}")
        st.latex(rf"\text{{proj}}_{{\mathbf{{v}}}}\mathbf{{u}} = {vec_str(proj_uv)}")
        if is_3d:
            st.latex(rf"\mathbf{{u}} \times \mathbf{{v}} = {vec_str(cross_uv)}")
        else:
            st.latex(rf"\det([\mathbf{{u}}\ \mathbf{{v}}]) = {fmt(det_2d, 2)}")

    # Structured Summary Table
    st.markdown("---")
    st.subheader("Complete Vector Operations Summary")
    rows = [
        {"Operation": "Vector u", "Formula": "Input vector", "Result": f"({', '.join(fmt(x, 3) for x in u)})"},
        {"Operation": "Vector v", "Formula": "Input vector", "Result": f"({', '.join(fmt(x, 3) for x in v)})"},
        {"Operation": "Addition", "Formula": "u + v", "Result": f"({', '.join(fmt(x, 3) for x in u_plus_v)})"},
        {"Operation": "Subtraction", "Formula": "u − v", "Result": f"({', '.join(fmt(x, 3) for x in u_minus_v)})"},
        {"Operation": "Scalar Multiplication", "Formula": f"{fmt(k_val, 2)} · u", "Result": f"({', '.join(fmt(x, 3) for x in ku)})"},
        {"Operation": "Magnitude (Norm)", "Formula": "‖u‖, ‖v‖", "Result": f"‖u‖ = {fmt(norm_u, 4)},  ‖v‖ = {fmt(norm_v, 4)}"},
        {"Operation": "Unit Vectors", "Formula": "u / ‖u‖,  v / ‖v‖", "Result": f"û = ({', '.join(fmt(x, 3) for x in u_unit)}),  v̂ = ({', '.join(fmt(x, 3) for x in v_unit)})"},
        {"Operation": "Dot Product", "Formula": "u · v", "Result": fmt(dot_uv, 4)},
        {"Operation": "Angle Between Vectors", "Formula": "arccos((u·v) / (‖u‖‖v‖))", "Result": f"{fmt(theta_deg, 2)}°  ({fmt(theta_rad, 4)} rad)"},
        {"Operation": "Projection of u onto v", "Formula": "((u·v)/(v·v)) · v", "Result": f"({', '.join(fmt(x, 3) for x in proj_uv)})"},
        {"Operation": "Euclidean Distance", "Formula": "‖u − v‖", "Result": fmt(dist_uv, 4)}
    ]
    if is_3d:
        rows.append({"Operation": "Cross Product", "Formula": "u × v", "Result": f"({', '.join(fmt(x, 3) for x in cross_uv)})"})
        rows.append({"Operation": "Parallelogram Area", "Formula": "‖u × v‖", "Result": fmt(area_para, 4)})
    else:
        rows.append({"Operation": "2D Determinant / Area", "Formula": "|uₓvᵧ − uᵧvₓ|", "Result": f"det = {fmt(det_2d, 4)},  Area = {fmt(area_para, 4)}"})

    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

# ==============================================================================
# MENU 3: 2D IMAGE TRANSFORMATIONS (ROTATION, SCALING, REFLECTION, SHEARING, TRANSLATION)
# ==============================================================================
elif st.session_state.active_page == "transform":
    st.markdown("""
    <div class="hero-box">
        <div class="hero-pill">MENU 03 // 2D MATRIX IMAGE TRANSFORMATIONS</div>
        <h1 class="hero-title">Image Transformation Studio</h1>
        <p class="hero-desc">Upload any image and apply Rotation, Scaling, Reflection, Shearing, and Translation with live parameters, individual 3×3 matrices, composite matrix T, inverse T⁻¹, and basis vector visualization.</p>
    </div>
    """, unsafe_allow_html=True)

    # Top upload & preset buttons
    up_col, pre_col = st.columns([1.2, 2.2])
    with up_col:
        uploaded_img = st.file_uploader(
            "📤 Upload Photo (JPG, PNG, WEBP):",
            type=["jpg", "jpeg", "png", "webp"]
        )
    with pre_col:
        st.markdown("**⚡ Quick Presets:**")
        p1, p2, p3 = st.columns(3)
        p1.button("🔄 Identity Reset", on_click=set_tr_preset, args=(0, 1.0, 1.0, REF_OPTIONS[0], 0.0, 0.0, 0, 0), use_container_width=True)
        p2.button("🧭 Rotate 45°", on_click=set_tr_preset, args=(45, 0.85, 0.85, REF_OPTIONS[0], 0.0, 0.0, 0, 0), use_container_width=True)
        p3.button("🪞 Mirror Y-axis", on_click=set_tr_preset, args=(0, 1.0, 1.0, REF_OPTIONS[1], 0.0, 0.0, 0, 0), use_container_width=True)

        p4, p5, p6 = st.columns(3)
        p4.button("📐 Shear Slant", on_click=set_tr_preset, args=(0, 0.85, 0.85, REF_OPTIONS[0], 0.40, 0.0, 0, 0), use_container_width=True)
        p5.button("🔍 Scale & Shift", on_click=set_tr_preset, args=(0, 1.25, 1.25, REF_OPTIONS[0], 0.0, 0.0, 45, 30), use_container_width=True)
        p6.button("🌀 Full 5-Op Combo", on_click=set_tr_preset, args=(25, 0.80, 0.80, REF_OPTIONS[1], 0.25, 0.0, 30, 20), use_container_width=True)

    if uploaded_img is not None:
        src_img = Image.open(uploaded_img).convert("RGB")
        if max(src_img.size) > 700:
            src_img.thumbnail((700, 700))
    else:
        src_img = generate_sample_grid_image()

    w, h = src_img.size
    cx, cy = (w - 1) / 2.0, (h - 1) / 2.0

    # Read current parameters straight from session state so preview renders right at the top!
    angle_deg = int(st.session_state.tr_rot)
    sx = float(st.session_state.tr_sx)
    sy = float(st.session_state.tr_sy)
    ref_mode = st.session_state.tr_ref
    shx = float(st.session_state.tr_shx)
    shy = float(st.session_state.tr_shy)
    tx = int(st.session_state.tr_tx)
    ty = int(st.session_state.tr_ty)

    def build_matrices(angle_d, s_x, s_y, r_mode, sh_x, sh_y, t_x, t_y):
        rad = np.radians(angle_d)
        c_a, s_a = float(np.cos(rad)), float(np.sin(rad))
        r_x, r_y = 1.0, 1.0
        if "Horizontal" in r_mode:
            r_x = -1.0
        elif "Vertical" in r_mode:
            r_y = -1.0
        elif "Both" in r_mode:
            r_x, r_y = -1.0, -1.0

        t_rot = np.array([[c_a, -s_a, 0.0], [s_a, c_a, 0.0], [0.0, 0.0, 1.0]])
        t_scale = np.array([[s_x, 0.0, 0.0], [0.0, s_y, 0.0], [0.0, 0.0, 1.0]])
        t_ref = np.array([[r_x, 0.0, 0.0], [0.0, r_y, 0.0], [0.0, 0.0, 1.0]])
        t_shear = np.array([[1.0, sh_x, 0.0], [sh_y, 1.0, 0.0], [0.0, 0.0, 1.0]])
        t_trans = np.array([[1.0, 0.0, float(t_x)], [0.0, 1.0, float(t_y)], [0.0, 0.0, 1.0]])
        # Order (right-to-left): Reflection -> Scaling -> Shearing -> Rotation -> Translation
        t_comp = t_trans @ t_rot @ t_shear @ t_scale @ t_ref
        return t_rot, t_scale, t_ref, t_shear, t_trans, t_comp, c_a, s_a, r_x, r_y

    # Parameter controls arranged clearly in 2 rows (3 + 2), matching requested order
    # Preview placed directly above via container so Before & After are always visible on top!
    preview_placeholder = st.container()

    st.markdown("---")
    st.subheader("01 · Parameters & Individual 3×3 Transformation Matrices")

    r1c1, r1c2, r1c3 = st.columns(3)
    with r1c1:
        st.markdown("""
        <div class="op-card-header" style="border-left: 4px solid #4F46E5;">
            <span class="op-badge" style="background:#E0E7FF; color:#4338CA;">1 · ROTATION</span>
            <div class="op-title">Rotation Angle (θ)</div>
            <div class="op-sub">Counter-clockwise around center (+θ)</div>
        </div>
        """, unsafe_allow_html=True)
        angle_deg = st.slider("Angle θ (°)", min_value=-180, max_value=180, step=5, key="tr_rot")
        rot_box = st.empty()

    with r1c2:
        st.markdown("""
        <div class="op-card-header" style="border-left: 4px solid #0D9488;">
            <span class="op-badge" style="background:#CCFBF1; color:#0F766E;">2 · SCALING</span>
            <div class="op-title">Scale Factors (sₓ, sᵧ)</div>
            <div class="op-sub">Set 0 to inspect a singular matrix (det = 0)</div>
        </div>
        """, unsafe_allow_html=True)
        sx = st.slider("Scale X (sₓ)", min_value=0.0, max_value=2.5, step=0.05, key="tr_sx")
        sy = st.slider("Scale Y (sᵧ)", min_value=0.0, max_value=2.5, step=0.05, key="tr_sy")
        scale_box = st.empty()

    with r1c3:
        st.markdown("""
        <div class="op-card-header" style="border-left: 4px solid #7C3AED;">
            <span class="op-badge" style="background:#EDE9FE; color:#6D28D9;">3 · REFLECTION</span>
            <div class="op-title">Axis Mirroring (rₓ, rᵧ)</div>
            <div class="op-sub">Flips orientation (det = −1 for single flip)</div>
        </div>
        """, unsafe_allow_html=True)
        ref_mode = st.selectbox("Reflection Axis:", options=REF_OPTIONS, key="tr_ref")
        ref_box = st.empty()

    r2c1, r2c2 = st.columns(2)
    with r2c1:
        st.markdown("""
        <div class="op-card-header" style="border-left: 4px solid #0284C7;">
            <span class="op-badge" style="background:#E0F2FE; color:#0369A1;">4 · SHEARING</span>
            <div class="op-title">Shear Factors (shₓ, shᵧ)</div>
            <div class="op-sub">Slants edges linearly along X and Y axes</div>
        </div>
        """, unsafe_allow_html=True)
        sh_a, sh_b = st.columns(2)
        shx = sh_a.slider("Horizontal Shear (shₓ)", min_value=-1.2, max_value=1.2, step=0.05, key="tr_shx")
        shy = sh_b.slider("Vertical Shear (shᵧ)", min_value=-1.2, max_value=1.2, step=0.05, key="tr_shy")
        shear_box = st.empty()

    with r2c2:
        st.markdown("""
        <div class="op-card-header" style="border-left: 4px solid #2563EB;">
            <span class="op-badge" style="background:#DBEAFE; color:#1D4ED8;">5 · TRANSLATION</span>
            <div class="op-title">Shift Vector (tₓ, tᵧ)</div>
            <div class="op-sub">Right (+tₓ), Up (+tᵧ) in Cartesian pixels</div>
        </div>
        """, unsafe_allow_html=True)
        tr_a, tr_b = st.columns(2)
        tx = tr_a.slider("Shift X (tₓ px)", min_value=-200, max_value=200, step=5, key="tr_tx")
        ty = tr_b.slider("Shift Y (tᵧ px)", min_value=-200, max_value=200, step=5, key="tr_ty")
        trans_box = st.empty()

    # Build final matrices using active widget values
    T_rot, T_scale, T_ref, T_shear, T_trans, T_center, cos_a, sin_a, rx, ry = build_matrices(
        angle_deg, sx, sy, ref_mode, shx, shy, tx, ty
    )
    det_T = float(np.linalg.det(T_center[:2, :2]))

    # Render individual 3×3 matrices directly inside each card
    rot_box.latex(rf"T_{{\text{{rot}}}} = \begin{{bmatrix}} {fmt(cos_a, 3)} & {fmt(-sin_a, 3)} & 0 \\ {fmt(sin_a, 3)} & {fmt(cos_a, 3)} & 0 \\ 0 & 0 & 1 \end{{bmatrix}}")
    scale_box.latex(rf"T_{{\text{{scale}}}} = \begin{{bmatrix}} {fmt(sx, 2)} & 0 & 0 \\ 0 & {fmt(sy, 2)} & 0 \\ 0 & 0 & 1 \end{{bmatrix}}")
    ref_box.latex(rf"T_{{\text{{ref}}}} = \begin{{bmatrix}} {int(rx)} & 0 & 0 \\ 0 & {int(ry)} & 0 \\ 0 & 0 & 1 \end{{bmatrix}}")
    shear_box.latex(rf"T_{{\text{{shear}}}} = \begin{{bmatrix}} 1 & {fmt(shx, 2)} & 0 \\ {fmt(shy, 2)} & 1 & 0 \\ 0 & 0 & 1 \end{{bmatrix}}")
    trans_box.latex(rf"T_{{\text{{trans}}}} = \begin{{bmatrix}} 1 & 0 & {tx} \\ 0 & 1 & {ty} \\ 0 & 0 & 1 \end{{bmatrix}}")

    # Coordinate conversion between screen pixels (Y down) and centered Cartesian plane (Y up)
    C_to_cart = np.array([[1.0, 0.0, -cx], [0.0, -1.0, cy], [0.0, 0.0, 1.0]])
    C_to_px = np.array([[1.0, 0.0, cx], [0.0, -1.0, cy], [0.0, 0.0, 1.0]])
    M_pixel = C_to_px @ T_center @ C_to_cart

    # Render top Before / After / Basis Vector container
    with preview_placeholder:
        vis1, vis2, vis3 = st.columns([1.15, 1.15, 1.1])
        with vis1:
            st.markdown("**Original Image (Before)**")
            st.image(src_img, use_container_width=True)
            st.caption(f"Size: {w} × {h} px · Origin at center ({fmt(cx, 1)}, {fmt(cy, 1)})")

        with vis2:
            st.markdown("**Transformed Image (After)**")
            if abs(det_T) < 1e-6:
                st.error("Singular matrix detected (det = 0). Image collapses into a line/point and cannot be inverted.")
            else:
                M_inv = np.linalg.inv(M_pixel)
                coeffs = tuple(float(v) for v in M_inv[:2, :].flatten())
                out_img = src_img.transform(
                    (w, h), Image.AFFINE, coeffs,
                    resample=RESAMPLE_BICUBIC,
                    fillcolor=(241, 245, 249)
                )
                st.image(out_img, use_container_width=True)

                buf = io.BytesIO()
                out_img.save(buf, format="PNG")
                st.download_button(
                    label="⬇️ Download Result (PNG)",
                    data=buf.getvalue(),
                    file_name="vectoria_transformed.png",
                    mime="image/png",
                    use_container_width=True
                )

        with vis3:
            st.markdown("**Unit Square & Basis (î', ĵ')**")
            L2 = T_center[:2, :2]
            sq_orig = np.array([[0, 1, 1, 0, 0], [0, 0, 1, 1, 0]], dtype=float)
            sq_trans = L2 @ sq_orig
            e1_t = L2 @ np.array([1.0, 0.0])
            e2_t = L2 @ np.array([0.0, 1.0])

            fig_b = go.Figure()
            fig_b.add_trace(go.Scatter(
                x=sq_orig[0], y=sq_orig[1], mode="lines", name="Original",
                line=dict(color="#94A3B8", width=2, dash="dash")
            ))
            fig_b.add_trace(go.Scatter(
                x=sq_trans[0], y=sq_trans[1], mode="lines+markers",
                fill="toself", fillcolor="rgba(37, 99, 235, 0.14)", name="Transformed",
                line=dict(color="#2563EB", width=2.5),
                marker=dict(size=5, color="#2563EB")
            ))
            add_2d_vector(fig_b, 0, 0, e1_t[0], e1_t[1], "î' (Col 1)", "#1D4ED8", width=3.5)
            add_2d_vector(fig_b, 0, 0, e2_t[0], e2_t[1], "ĵ' (Col 2)", "#0D9488", width=3.5)

            lim = max(float(np.max(np.abs(sq_trans))), 2.2) * 1.25
            fig_b.update_layout(
                paper_bgcolor="#FFFFFF", plot_bgcolor="#F8FAFC",
                font=dict(family="Inter", size=11, color="#0F172A"),
                xaxis=dict(range=[-lim, lim], zeroline=True, zerolinecolor="#94A3B8", gridcolor="#E2E8F0"),
                yaxis=dict(range=[-lim, lim], zeroline=True, zerolinecolor="#94A3B8", gridcolor="#E2E8F0", scaleanchor="x", scaleratio=1),
                margin=dict(l=8, r=8, t=8, b=8), height=280,
                legend=dict(orientation="h", yanchor="bottom", y=-0.28, xanchor="center", x=0.5)
            )
            st.plotly_chart(fig_b, use_container_width=True)

    # Section 02: Composite Matrix, Inverse Matrix, Parameter Table & Coordinate Calculator
    st.markdown("---")
    st.subheader("02 · Composite Matrix (T), Inverse Matrix (T⁻¹) & Parameters Summary")

    st.markdown("""
    <div class="matrix-banner">
        <span style="font-family:'JetBrains Mono',monospace; font-size:0.75rem; font-weight:700; color:#1D4ED8;">MULTIPLICATION ORDER (RIGHT → LEFT):</span>
          
        <b>T = T<sub>trans</sub> · T<sub>rot</sub> · T<sub>shear</sub> · T<sub>scale</sub> · T<sub>ref</sub></b>
        <span style="color:#64748B; font-size:0.86rem;">  (Reflection → Scaling → Shearing → Rotation → Translation)</span>
    </div>
    """, unsafe_allow_html=True)

    mc_left, mc_right = st.columns([1.3, 1.0])
    with mc_left:
        st.markdown("**Composite 3×3 Homogeneous Matrix Equation ($T$):**")
        st.latex(
            rf"\begin{{bmatrix}} x' \\ y' \\ 1 \end{{bmatrix}} = "
            rf"\begin{{bmatrix}} {fmt(T_center[0,0], 3)} & {fmt(T_center[0,1], 3)} & {fmt(T_center[0,2], 1)} \\ "
            rf"{fmt(T_center[1,0], 3)} & {fmt(T_center[1,1], 3)} & {fmt(T_center[1,2], 1)} \\ "
            rf"0 & 0 & 1 \end{{bmatrix}} "
            rf"\begin{{bmatrix}} x \\ y \\ 1 \end{{bmatrix}}"
        )

        st.markdown("**Inverse Matrix ($T^{-1}$) — Used for Backward Pixel Mapping:**")
        if abs(det_T) >= 1e-6:
            T_inv = np.linalg.inv(T_center)
            st.latex(
                rf"T^{{-1}} = \begin{{bmatrix}} {fmt(T_inv[0,0], 3)} & {fmt(T_inv[0,1], 3)} & {fmt(T_inv[0,2], 1)} \\ "
                rf"{fmt(T_inv[1,0], 3)} & {fmt(T_inv[1,1], 3)} & {fmt(T_inv[1,2], 1)} \\ "
                rf"0 & 0 & 1 \end{{bmatrix}}"
            )
        else:
            st.warning("T⁻¹ does not exist because det(T₂ₓ₂) = 0.")

        st.markdown("**Active Parameters Table:**")
        param_df = pd.DataFrame([
            {"Transformation": "1. Rotation", "Parameters": f"θ = {angle_deg}°", "Matrix Entry": f"cos θ = {fmt(cos_a, 3)}, sin θ = {fmt(sin_a, 3)}"},
            {"Transformation": "2. Scaling", "Parameters": f"sₓ = {fmt(sx, 2)}, sᵧ = {fmt(sy, 2)}", "Matrix Entry": f"diag({fmt(sx, 2)}, {fmt(sy, 2)}, 1)"},
            {"Transformation": "3. Reflection", "Parameters": ref_mode, "Matrix Entry": f"diag({int(rx)}, {int(ry)}, 1)"},
            {"Transformation": "4. Shearing", "Parameters": f"shₓ = {fmt(shx, 2)}, shᵧ = {fmt(shy, 2)}", "Matrix Entry": f"off-diag({fmt(shx, 2)}, {fmt(shy, 2)})"},
            {"Transformation": "5. Translation", "Parameters": f"tₓ = {tx} px, tᵧ = {ty} px", "Matrix Entry": f"col 3 = ({tx}, {ty}, 1)"}
        ])
        st.dataframe(param_df, use_container_width=True, hide_index=True)

    with mc_right:
        st.metric("Determinant det(T₂ₓ₂) — Area Factor", fmt(det_T, 3))
        if det_T > 1e-6:
            st.success(f"Orientation **preserved** (det > 0). Area scales by **{fmt(abs(det_T), 2)}×**.")
        elif det_T < -1e-6:
            st.warning(f"Orientation **flipped** by reflection (det < 0). Area scales by **{fmt(abs(det_T), 2)}×**.")
        else:
            st.error("Singular matrix — **det = 0** (area collapsed to 0).")

        st.markdown('<div class="soft-card"><b>🎯 Test Point Mapping (Cartesian Center Origin)</b></div>', unsafe_allow_html=True)
        pt1, pt2 = st.columns(2)
        px = pt1.number_input("Input x", value=100, step=10, key="probe_x")
        py = pt2.number_input("Input y", value=50, step=10, key="probe_y")
        p_out = T_center @ np.array([float(px), float(py), 1.0])
        st.latex(
            rf"\begin{{bmatrix}} {fmt(T_center[0,0], 2)} & {fmt(T_center[0,1], 2)} & {fmt(T_center[0,2], 1)} \\ "
            rf"{fmt(T_center[1,0], 2)} & {fmt(T_center[1,1], 2)} & {fmt(T_center[1,2], 1)} \\ "
            rf"0 & 0 & 1 \end{{bmatrix}} "
            rf"\begin{{bmatrix}} {px} \\ {py} \\ 1 \end{{bmatrix}} = "
            rf"\begin{{bmatrix}} {fmt(p_out[0], 2)} \\ {fmt(p_out[1], 2)} \\ 1 \end{{bmatrix}}"
        )
        st.success(f"Result: **(x', y') = ({fmt(p_out[0], 2)}, {fmt(p_out[1], 2)})**")
        
from sound_fx import add_click_sounds
add_click_sounds()
