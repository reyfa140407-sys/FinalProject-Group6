"""
Linear Algebra Final Project — Group 6
Interactive Web Application (Streamlit)
Color Palette: Clean White, Soft Gray & Red

Team:
- Reyfa Nabila Putri     (SID: 004202500123)
- Bunga Gembira          (SID: 004202300037)
- Kenzie Adityawarman    (SID: 00420250008)
"""
from __future__ import annotations

import base64
import io
import math
from pathlib import Path

import numpy as np
import plotly.graph_objects as go
import streamlit as st
from PIL import Image, ImageDraw, ImageOps

st.set_page_config(
    page_title="Final Project — Group 6 | Linear Algebra",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded",
)

ROOT_DIR = Path(__file__).resolve().parent

# Clean White, Soft Gray & Red Palette
RED = "#d12c2c"
SOFT_RED = "#e05252"
DARK_RED = "#991b1b"
CHARCOAL = "#374151"
MID_GRAY = "#6b7280"
SILVER = "#9ca3af"
EPS = 1e-9

MENU_TEAM = "1. Team Profile"
MENU_VECTORS = "2. Vector Operations (2D & 3D)"
MENU_TRANSFORMS = "3. Image Transformations"
MENU_ITEMS = [
    (MENU_TEAM, "👥"),
    (MENU_VECTORS, "📊"),
    (MENU_TRANSFORMS, "🖼️"),
]

TEAM_MEMBERS = [
    {
        "full_name": "Reyfa Nabila Putri",
        "sid": "004202500123",
        "tag": "Member 1",
        "monogram": "RP",
        "ring_color": "#dc4c4c",  # refined red
        "tint_bg": "#fef2f2",
        "ink": "#b91c1c",
        "candidates": [
            "member1.jpg",
            "member1.jpeg",
            "member1.png",
            "member1.webp",
            "member1.jpg.jpeg",
            "reyfa.jpg",
            "reyfa.jpeg",
            "reyfa.png",
            "reyfa.webp",
        ],
    },
    {
        "full_name": "Bunga Gembira",
        "sid": "004202300037",
        "tag": "Member 2",
        "monogram": "BG",
        "ring_color": "#9ca3af",  # soft silver gray
        "tint_bg": "#f3f4f6",
        "ink": "#4b5563",
        "candidates": [
            "member2.jpg",
            "member2.jpeg",
            "member2.png",
            "member2.webp",
            "member2.jpg.jpeg",
            "bunga.jpg",
            "bunga.jpeg",
            "bunga.png",
            "bunga.webp",
        ],
    },
    {
        "full_name": "Kenzie Adityawarman",
        "sid": "00420250008",
        "tag": "Member 3",
        "monogram": "KA",
        "ring_color": "#64748b",  # cool slate gray
        "tint_bg": "#f1f5f9",
        "ink": "#334155",
        "candidates": [
            "member3.jpg",
            "member3.jpeg",
            "member3.png",
            "member3.webp",
            "member3.jpg.jpeg",
            "kenzie.jpg",
            "kenzie.jpeg",
            "kenzie.png",
            "kenzie.webp",
        ],
    },
]


# =====================================================================
# Theme Styling (Clean Airy Layout — White, Soft Gray & Red)
# =====================================================================
def inject_theme() -> None:
    st.markdown(
        """
<style>
.stApp {
    background: linear-gradient(160deg, #ffffff 0%, #f5f6f8 62%, #fcf5f5 100%);
    color: #1f2937;
}
[data-testid="stHeader"] {
    background: transparent;
}
.stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label,
[data-testid="stMarkdownContainer"],
[data-testid="stMetricValue"],
[data-testid="stMetricLabel"] {
    color: #1f2937;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2.5rem;
    max-width: 1180px;
}

/* Sidebar Shell */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f8f9fb 0%, #f2f3f6 70%, #faf3f3 100%);
    border-right: 1px solid #e5e7eb;
}
.sidebar-brand {
    font-size: 1.2rem;
    font-weight: 800;
    color: #1f2937 !important;
    letter-spacing: -0.2px;
    margin-bottom: 2px;
}
.sidebar-caption {
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.9px;
    color: #d12c2c !important;
    padding-bottom: 14px;
    margin-bottom: 16px;
    border-bottom: 1px solid #e5e7eb;
}
.sidebar-menu-label {
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: #6b7280 !important;
    margin-bottom: 8px;
}
.sidebar-footer {
    margin-top: 28px;
    padding-top: 14px;
    border-top: 1px solid #e5e7eb;
    font-size: 0.78rem;
    color: #6b7280 !important;
    line-height: 1.5;
}

/* Pill Navigation Buttons in Sidebar */
[data-testid="stSidebar"] .stButton {
    margin-bottom: 0.35rem;
}
[data-testid="stSidebar"] .stButton > button {
    border-radius: 999px !important;
    padding: 0.72rem 1.3rem !important;
    font-size: 0.93rem !important;
    font-weight: 600 !important;
    line-height: 1.3 !important;
    text-align: left !important;
    background: #ffffff !important;
    border: 1px solid #e2e5ea !important;
    box-shadow: 0 2px 8px rgba(17, 24, 39, 0.04) !important;
    transition: all 0.18s ease !important;
}
[data-testid="stSidebar"] .stButton > button,
[data-testid="stSidebar"] .stButton > button div,
[data-testid="stSidebar"] .stButton > button p,
[data-testid="stSidebar"] .stButton > button span {
    color: #374151 !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: #fef2f2 !important;
    border-color: #f3b5b5 !important;
    box-shadow: 0 4px 12px rgba(209, 44, 44, 0.10) !important;
    transform: translateX(2px);
}
[data-testid="stSidebar"] .stButton > button:hover,
[data-testid="stSidebar"] .stButton > button:hover div,
[data-testid="stSidebar"] .stButton > button:hover p,
[data-testid="stSidebar"] .stButton > button:hover span {
    color: #b91c1c !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"],
[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #d12c2c 0%, #e04f4f 100%) !important;
    border: 1px solid #c22525 !important;
    font-weight: 700 !important;
    box-shadow: 0 6px 16px rgba(209, 44, 44, 0.22) !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"],
[data-testid="stSidebar"] .stButton > button[kind="primary"] div,
[data-testid="stSidebar"] .stButton > button[kind="primary"] p,
[data-testid="stSidebar"] .stButton > button[kind="primary"] span,
[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"],
[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"] div,
[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"] p,
[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"] span {
    color: #ffffff !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"]:hover,
[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"]:hover {
    background: linear-gradient(135deg, #b91c1c 0%, #d12c2c 100%) !important;
}

/* Soft Light Hero Cover */
.hero-panel {
    background: linear-gradient(135deg, #ffffff 0%, #f3f4f6 58%, #fceeee 100%);
    border: 1px solid #e5e7eb;
    border-radius: 26px;
    padding: 36px 34px;
    box-shadow: 0 10px 30px rgba(17, 24, 39, 0.05);
    height: 100%;
}
.eyebrow-chip {
    display: inline-block;
    background: #fee2e2;
    color: #b91c1c !important;
    border: 1px solid #fecaca;
    border-radius: 999px;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
    padding: 5px 14px;
    margin-bottom: 14px;
}
.hero-heading {
    font-size: 2.15rem;
    font-weight: 800;
    color: #1f2937 !important;
    line-height: 1.2;
    margin: 0 0 14px 0;
}
.hero-copy {
    font-size: 0.99rem;
    color: #4b5563 !important;
    line-height: 1.65;
    margin: 0;
}
.snapshot-card {
    background: #ffffff;
    border: 1px solid #e5e7eb;
    border-radius: 26px;
    padding: 26px 26px 22px 26px;
    box-shadow: 0 10px 26px rgba(17, 24, 39, 0.05);
    height: 100%;
}
.snapshot-heading {
    font-size: 0.76rem;
    text-transform: uppercase;
    letter-spacing: 1.1px;
    font-weight: 750;
    color: #6b7280 !important;
    margin-bottom: 14px;
}
.snapshot-item {
    background: #f5f6f8;
    border-left: 4px solid #6b7280;
    border-radius: 14px;
    padding: 12px 15px;
    margin-bottom: 11px;
}
.snapshot-item.alt {
    background: #fef2f2;
    border-left-color: #d12c2c;
}
.snapshot-title {
    font-weight: 700;
    font-size: 0.96rem;
    color: #1f2937 !important;
    margin-bottom: 2px;
}
.snapshot-desc {
    font-size: 0.85rem;
    color: #4b5563 !important;
    margin: 0;
    line-height: 1.45;
}
.stat-strip {
    display: flex;
    gap: 10px;
    margin-top: 14px;
}
.stat-pill {
    flex: 1;
    background: #f9fafb;
    border: 1px solid #e5e7eb;
    border-radius: 14px;
    padding: 9px 8px;
    text-align: center;
}
.stat-num {
    font-weight: 800;
    font-size: 1.08rem;
    color: #d12c2c !important;
}
.stat-lbl {
    font-size: 0.7rem;
    color: #6b7280 !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-weight: 600;
}

/* Section Label */
.section-bar {
    font-size: 1.24rem;
    font-weight: 800;
    color: #1f2937 !important;
    margin: 30px 0 16px 0;
    padding-left: 12px;
    border-left: 4px solid #d12c2c;
}

/* Unified Rounded Team Cards with Circular Portraits */
.team-card {
    background: #ffffff;
    border: 1px solid #e5e7eb;
    border-radius: 26px;
    padding: 28px 20px 24px 20px;
    text-align: center;
    box-shadow: 0 10px 28px rgba(17, 24, 39, 0.055);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    height: 100%;
}
.team-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 14px 32px rgba(17, 24, 39, 0.09);
}
.member-avatar {
    width: 158px;
    height: 158px;
    border-radius: 50%;
    object-fit: cover;
    display: block;
    margin: 0 auto 16px auto;
    box-shadow: 0 8px 20px rgba(17, 24, 39, 0.10);
}
.member-avatar-fallback {
    width: 158px;
    height: 158px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 16px auto;
    font-size: 2.6rem;
    font-weight: 800;
    letter-spacing: 1.2px;
    box-shadow: 0 8px 20px rgba(17, 24, 39, 0.08);
}
.member-tag {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    padding: 4px 12px;
    border-radius: 999px;
    margin-bottom: 10px;
}
.member-fullname {
    font-size: 1.1rem;
    font-weight: 750;
    color: #1f2937 !important;
    line-height: 1.3;
    margin: 0 0 4px 0;
}
.member-sid {
    font-size: 0.87rem;
    color: #6b7280 !important;
    font-weight: 600;
    letter-spacing: 0.35px;
    margin: 0;
}

/* Status Pill & Footer */
.status-badge {
    display: inline-block;
    font-size: 0.8rem;
    font-weight: 700;
    padding: 4px 12px;
    border-radius: 999px;
    margin-top: 6px;
    border: 1px solid #e5e7eb;
}
.footer-note {
    text-align: center;
    color: #6b7280 !important;
    font-size: 0.82rem;
    font-weight: 500;
    padding-top: 18px;
    margin-top: 30px;
    border-top: 1px solid #e5e7eb;
}

/* Main Area Buttons */
section.main .stButton > button,
[data-testid="stAppViewContainer"] .stMain .stButton > button {
    border-radius: 999px !important;
    font-weight: 650 !important;
    padding: 0.48rem 1.2rem !important;
    border: 1px solid #d1d5db !important;
    background: #ffffff !important;
    color: #374151 !important;
    transition: all 0.18s ease !important;
}
section.main .stButton > button:hover,
[data-testid="stAppViewContainer"] .stMain .stButton > button:hover {
    background: #fef2f2 !important;
    border-color: #e05252 !important;
    color: #b91c1c !important;
}
section.main .stButton > button[kind="primary"],
section.main .stButton > button[data-testid="stBaseButton-primary"],
[data-testid="stAppViewContainer"] .stMain .stButton > button[kind="primary"],
[data-testid="stAppViewContainer"] .stMain .stButton > button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #d12c2c 0%, #e04f4f 100%) !important;
    border: 1px solid #c22525 !important;
    color: #ffffff !important;
}
section.main .stButton > button[kind="primary"] p,
section.main .stButton > button[data-testid="stBaseButton-primary"] p,
[data-testid="stAppViewContainer"] .stMain .stButton > button[kind="primary"] p,
[data-testid="stAppViewContainer"] .stMain .stButton > button[data-testid="stBaseButton-primary"] p {
    color: #ffffff !important;
}
.stDownloadButton > button {
    border-radius: 999px !important;
    font-weight: 650 !important;
    background: linear-gradient(135deg, #d12c2c 0%, #e04f4f 100%) !important;
    border: 1px solid #c22525 !important;
    color: #ffffff !important;
}
.stDownloadButton > button:hover {
    background: linear-gradient(135deg, #b91c1c 0%, #d12c2c 100%) !important;
    color: #ffffff !important;
}
</style>
""",
        unsafe_allow_html=True,
    )


def switch_view(target: str) -> None:
    st.session_state["active_view"] = target


def render_sidebar_nav() -> str:
    with st.sidebar:
        st.markdown(
            '<div class="sidebar-brand">📐 Linear Algebra</div>'
            '<div class="sidebar-caption">Final Project • Group 6</div>',
            unsafe_allow_html=True,
        )
        st.markdown('<div class="sidebar-menu-label">Menu</div>', unsafe_allow_html=True)
        active = st.session_state["active_view"]
        for idx, (view_name, icon) in enumerate(MENU_ITEMS):
            is_current = active == view_name
            st.button(
                f"{icon} {view_name}",
                key=f"sidebar_nav_{idx}",
                type="primary" if is_current else "secondary",
                on_click=switch_view,
                args=(view_name,),
            )
        st.markdown(
            '<div class="sidebar-footer">'
            'Built with Python, Streamlit,<br/>NumPy, Plotly & Pillow.'
            '</div>',
            unsafe_allow_html=True,
        )
    return st.session_state["active_view"]


# =====================================================================
# Shared Utilities: Circular Avatars & LaTeX Formatting
# =====================================================================
def _hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _list_repo_files() -> list[Path]:
    if not ROOT_DIR.exists():
        return []
    return sorted(
        p for p in ROOT_DIR.rglob("*")
        if p.is_file() and not any(part in {".git", "__pycache__"} for part in p.parts)
    )


def _load_circular_avatar_b64(
    member: dict, idx: int, all_files: list[Path], out_size: int = 320
) -> str | None:
    ignored_ext = {
        ".py", ".txt", ".md", ".html", ".htm", ".json", ".toml", ".yml", ".yaml", ".csv"
    }
    image_candidates = [p for p in all_files if p.suffix.lower() not in ignored_ext]

    wanted_exact = {c.lower() for c in member["candidates"]}
    matched = [p for p in image_candidates if p.name.lower() in wanted_exact]

    if not matched:
        name_parts = [w.lower() for w in member["full_name"].split() if len(w) >= 3]
        keywords = [
            f"member{idx}", f"member {idx}", f"member_{idx}", f"member-{idx}"
        ] + name_parts
        matched = [
            p for p in image_candidates
            if any(k in p.name.lower() for k in keywords)
        ]

    for path in matched:
        try:
            with Image.open(path) as raw:
                rgba = ImageOps.exif_transpose(raw).convert("RGBA")
                bg = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
                bg.alpha_composite(rgba)
                cropped_src = bg.convert("RGB")

            # Draw at 2x supersampled resolution for razor-smooth circular ring
            ss = 2
            canvas_sz = out_size * ss
            ring_w = 16
            gap_w = 12
            photo_offset = ring_w + gap_w
            photo_sz = canvas_sz - 2 * photo_offset

            photo = ImageOps.fit(
                cropped_src,
                (photo_sz, photo_sz),
                method=Image.Resampling.LANCZOS,
                centering=(0.5, 0.2),
            )

            canvas = Image.new("RGBA", (canvas_sz, canvas_sz), (0, 0, 0, 0))
            draw = ImageDraw.Draw(canvas)
            draw.ellipse(
                [0, 0, canvas_sz - 1, canvas_sz - 1],
                fill=_hex_to_rgb(member["ring_color"]) + (255,),
            )
            draw.ellipse(
                [ring_w, ring_w, canvas_sz - 1 - ring_w, canvas_sz - 1 - ring_w],
                fill=(255, 255, 255, 255),
            )

            mask = Image.new("L", (photo_sz, photo_sz), 0)
            ImageDraw.Draw(mask).ellipse([0, 0, photo_sz - 1, photo_sz - 1], fill=255)
            canvas.paste(photo, (photo_offset, photo_offset), mask=mask)

            final_img = canvas.resize((out_size, out_size), Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            final_img.save(buf, format="PNG")
            return base64.b64encode(buf.getvalue()).decode("ascii")
        except Exception:
            continue

    return None


def fmt_scalar(value: float) -> str:
    val = float(value)
    if abs(val) < 1e-12:
        val = 0.0
    return f"{val:.4g}"


def fmt_vec_latex(vec: np.ndarray) -> str:
    entries = r"\\".join(fmt_scalar(c) for c in vec)
    return r"\begin{bmatrix}" + entries + r"\end{bmatrix}"


def fmt_mat_latex(mat: np.ndarray) -> str:
    rows = [" & ".join(fmt_scalar(c) for c in row) for row in mat]
    return r"\begin{bmatrix}" + r"\\".join(rows) + r"\end{bmatrix}"


# =====================================================================
# Shared Plotting Engine (Plotly 2D & 3D)
# =====================================================================
def make_vector_trace(
    label: str, tip, color: str, tail=None, dash: str = "solid", width: int = 3
) -> dict:
    tip_arr = np.asarray(tip, dtype=float)
    tail_arr = np.zeros_like(tip_arr) if tail is None else np.asarray(tail, dtype=float)
    return dict(
        label=label, tail=tail_arr, tip=tip_arr, color=color, dash=dash, width=width
    )


def hex_to_rgba(hex_color: str, alpha: float) -> str:
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{alpha})"


def compute_axis_bound(vectors, polygons, arcs) -> float:
    coords = []
    for vec in vectors:
        coords.extend([vec["tail"], vec["tip"]])
    for poly_pts, _, _ in polygons:
        coords.extend(list(poly_pts))
    for arc_pts, _, _, _ in arcs:
        coords.extend(list(arc_pts))
    peak = max((float(np.max(np.abs(pt))) for pt in coords), default=1.0)
    return max(peak, 1.5) * 1.25


def sample_angle_arc(u: np.ndarray, v: np.ndarray, radius: float, steps: int = 44):
    nu, nv = np.linalg.norm(u), np.linalg.norm(v)
    if nu < EPS or nv < EPS:
        return None
    eu, ev = u / nu, v / nv
    theta = math.acos(float(np.clip(eu @ ev, -1.0, 1.0)))
    if theta < 1e-6 or abs(theta - math.pi) < 1e-6:
        return None
    pts = [
        (math.sin((1 - s) * theta) * eu + math.sin(s * theta) * ev) / math.sin(theta)
        for s in np.linspace(0, 1, steps)
    ]
    return radius * np.array(pts)


def build_2d_figure(vectors, polygons=(), arcs=()) -> go.Figure:
    bound = compute_axis_bound(vectors, polygons, arcs)
    fig = go.Figure()
    for pts, label, color in polygons:
        closed = np.vstack([pts, pts[:1]])
        fig.add_trace(
            go.Scatter(
                x=closed[:, 0],
                y=closed[:, 1],
                mode="lines",
                fill="toself",
                fillcolor=hex_to_rgba(color, 0.12),
                line=dict(color=color, width=1.4, dash="dot"),
                name=label,
                hoverinfo="skip",
            )
        )
    for pts, label, color, dash in arcs:
        fig.add_trace(
            go.Scatter(
                x=pts[:, 0],
                y=pts[:, 1],
                mode="lines",
                line=dict(color=color, width=2.2, dash=dash),
                name=label,
                hoverinfo="skip",
            )
        )
    for vec in vectors:
        tail, tip = vec["tail"], vec["tip"]
        fig.add_trace(
            go.Scatter(
                x=[tail[0], tip[0]],
                y=[tail[1], tip[1]],
                mode="lines",
                line=dict(color=vec["color"], width=vec["width"], dash=vec["dash"]),
                name=vec["label"],
                hovertemplate=(
                    f"{vec['label']}<br>({tip[0]:.3g}, {tip[1]:.3g})<extra></extra>"
                ),
            )
        )
        if np.linalg.norm(tip - tail) > EPS:
            fig.add_annotation(
                x=tip[0],
                y=tip[1],
                ax=tail[0],
                ay=tail[1],
                xref="x",
                yref="y",
                axref="x",
                ayref="y",
                text="",
                showarrow=True,
                arrowhead=3,
                arrowsize=1.25,
                arrowwidth=max(vec["width"] - 0.5, 1.8),
                arrowcolor=vec["color"],
            )
    fig.update_layout(
        height=500,
        margin=dict(l=12, r=12, t=12, b=16),
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        font=dict(color="#1f2937"),
        xaxis=dict(
            range=[-bound, bound],
            title="x",
            gridcolor="#eaecf0",
            zeroline=True,
            zerolinecolor="#6b7280",
            zerolinewidth=1.4,
        ),
        yaxis=dict(
            range=[-bound, bound],
            title="y",
            gridcolor="#eaecf0",
            scaleanchor="x",
            scaleratio=1,
            zeroline=True,
            zerolinecolor="#6b7280",
            zerolinewidth=1.4,
        ),
        legend=dict(orientation="h", yanchor="top", y=-0.12, x=0),
    )
    return fig


def build_3d_figure(vectors, polygons=(), arcs=()) -> go.Figure:
    bound = compute_axis_bound(vectors, polygons, arcs)
    fig = go.Figure()
    for pts, label, color in polygons:
        count = len(pts)
        fig.add_trace(
            go.Mesh3d(
                x=pts[:, 0],
                y=pts[:, 1],
                z=pts[:, 2],
                i=[0] * (count - 2),
                j=list(range(1, count - 1)),
                k=list(range(2, count)),
                color=color,
                opacity=0.18,
                name=label,
                showlegend=True,
                hoverinfo="skip",
            )
        )
        closed = np.vstack([pts, pts[:1]])
        fig.add_trace(
            go.Scatter3d(
                x=closed[:, 0],
                y=closed[:, 1],
                z=closed[:, 2],
                mode="lines",
                line=dict(color=color, width=2, dash="dot"),
                showlegend=False,
                hoverinfo="skip",
            )
        )
    for pts, label, color, dash in arcs:
        fig.add_trace(
            go.Scatter3d(
                x=pts[:, 0],
                y=pts[:, 1],
                z=pts[:, 2],
                mode="lines",
                line=dict(color=color, width=4, dash=dash),
                name=label,
                hoverinfo="skip",
            )
        )
    for vec in vectors:
        tail, tip = vec["tail"], vec["tip"]
        fig.add_trace(
            go.Scatter3d(
                x=[tail[0], tip[0]],
                y=[tail[1], tip[1]],
                z=[tail[2], tip[2]],
                mode="lines",
                line=dict(
                    color=vec["color"], width=max(vec["width"] + 3, 5), dash=vec["dash"]
                ),
                name=vec["label"],
                hovertemplate=(
                    f"{vec['label']}<br>({tip[0]:.3g}, {tip[1]:.3g}, {tip[2]:.3g})"
                    "<extra></extra>"
                ),
            )
        )
        delta = tip - tail
        length = np.linalg.norm(delta)
        if length > EPS:
            unit = delta / length
            fig.add_trace(
                go.Cone(
                    x=[tip[0]],
                    y=[tip[1]],
                    z=[tip[2]],
                    u=[unit[0]],
                    v=[unit[1]],
                    w=[unit[2]],
                    anchor="tip",
                    sizemode="absolute",
                    sizeref=bound * 0.11,
                    showscale=False,
                    colorscale=[[0, vec["color"]], [1, vec["color"]]],
                    showlegend=False,
                    hoverinfo="skip",
                )
            )
    axis_cfg = dict(
        range=[-bound, bound],
        showbackground=True,
        backgroundcolor="#f8f9fb",
        gridcolor="#d8dce3",
        zerolinecolor="#6b7280",
    )
    fig.update_layout(
        height=540,
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="#ffffff",
        font=dict(color="#1f2937"),
        scene=dict(
            xaxis=dict(title="x", **axis_cfg),
            yaxis=dict(title="y", **axis_cfg),
            zaxis=dict(title="z", **axis_cfg),
            aspectmode="cube",
        ),
        legend=dict(orientation="h", yanchor="top", y=-0.02, x=0),
    )
    return fig


# =====================================================================
# MENU 1: Team Profile
# =====================================================================
def render_team_profile() -> None:
    hero_col, snap_col = st.columns([1.32, 1], gap="large")
    with hero_col:
        hero_html = (
            '<div class="hero-panel">'
            '<div class="eyebrow-chip">Linear Algebra • Group 6</div>'
            '<div class="hero-heading">Final Project: Interactive Linear Algebra App</div>'
            '<p class="hero-copy">'
            'Explore core Linear Algebra concepts through live computation and graphics. '
            'Perform 2D and 3D vector operations with step-by-step LaTeX solutions, '
            'or transform uploaded images with 3×3 homogeneous matrices, determinants, '
            'and inverse matrix verification.'
            '</p>'
            '</div>'
        )
        st.markdown(hero_html, unsafe_allow_html=True)
        st.markdown('<div style="height:12px;"></div>', unsafe_allow_html=True)
        btn_a, btn_b, _ = st.columns([1.15, 1.15, 0.65])
        with btn_a:
            st.button(
                "📊 Open Vector Operations",
                type="primary",
                on_click=switch_view,
                args=(MENU_VECTORS,),
                key="hero_vec_btn",
            )
        with btn_b:
            st.button(
                "🖼️ Open Transformations",
                on_click=switch_view,
                args=(MENU_TRANSFORMS,),
                key="hero_mat_btn",
            )

    with snap_col:
        snap_html = (
            '<div class="snapshot-card">'
            '<div class="snapshot-heading">Workspace Modules</div>'
            '<div class="snapshot-item">'
            '<div class="snapshot-title">📊 Vector Operations (2D & 3D)</div>'
            '<p class="snapshot-desc">Addition, subtraction, scalar multiplication, dot & cross product, magnitude, angle, and projection with basis toggles.</p>'
            '</div>'
            '<div class="snapshot-item alt">'
            '<div class="snapshot-title">🖼️ Image Transformations</div>'
            '<p class="snapshot-desc">Rotation, scaling, reflection, shearing, and translation with symbolic & numeric matrices, inverse M⁻¹, and PNG/JPEG export.</p>'
            '</div>'
            '<div class="stat-strip">'
            '<div class="stat-pill"><div class="stat-num">8</div><div class="stat-lbl">Vector Ops</div></div>'
            '<div class="stat-pill"><div class="stat-num">5</div><div class="stat-lbl">Transforms</div></div>'
            '<div class="stat-pill"><div class="stat-num">3</div><div class="stat-lbl">Members</div></div>'
            '</div>'
            '</div>'
        )
        st.markdown(snap_html, unsafe_allow_html=True)

    st.markdown('<div class="section-bar">Group 6 Team Members</div>', unsafe_allow_html=True)
    all_files = _list_repo_files()
    cols = st.columns(3, gap="medium")

    for idx, (col, member) in enumerate(zip(cols, TEAM_MEMBERS), start=1):
        avatar_b64 = _load_circular_avatar_b64(member, idx, all_files)
        with col:
            if avatar_b64 is not None:
                avatar_html = (
                    f'<img class="member-avatar" '
                    f'src="data:image/png;base64,{avatar_b64}" '
                    f'alt="{member["full_name"]}"/>'
                )
            else:
                avatar_html = (
                    f'<div class="member-avatar-fallback" '
                    f'style="background:{member["tint_bg"]};'
                    f'color:{member["ink"]};'
                    f'border:4px solid {member["ring_color"]};">'
                    f'{member["monogram"]}'
                    f'</div>'
                )

            card_html = (
                f'<div class="team-card">'
                f'{avatar_html}'
                f'<div class="member-tag" style="background:{member["tint_bg"]};color:{member["ink"]};border:1px solid {member["ring_color"]};">{member["tag"]}</div>'
                f'<div class="member-fullname">{member["full_name"]}</div>'
                f'<div class="member-sid">SID: {member["sid"]}</div>'
                f'</div>'
            )
            st.markdown(card_html, unsafe_allow_html=True)


# =====================================================================
# MENU 2: Vector Operations (2D & 3D)
# =====================================================================
OP_ADD = "Addition (a + b)"
OP_SUB = "Subtraction (a − b)"
OP_SCALE = "Scalar Multiplication (k · a)"
OP_DOT = "Dot Product (a · b)"
OP_CROSS = "Cross Product (a × b) — 3D"
OP_NORM = "Magnitude & Unit Vector (‖a‖)"
OP_ANGLE = "Angle Between Vectors (θ)"
OP_PROJ = "Vector Projection (proj_b a)"

VECTOR_OPS = [OP_ADD, OP_SUB, OP_SCALE, OP_DOT, OP_CROSS, OP_NORM, OP_ANGLE, OP_PROJ]
NEEDS_SECOND_VECTOR = {OP_ADD, OP_SUB, OP_DOT, OP_CROSS, OP_ANGLE, OP_PROJ}


def input_vector_row(label: str, dim: int, defaults: list[float]) -> np.ndarray:
    st.markdown(f"**Vector {label}**")
    axes = ["x", "y", "z"]
    cols = st.columns(dim)
    values = [
        cols[i].number_input(
            f"{label}_{axes[i]}",
            value=float(defaults[i]),
            step=0.5,
            key=f"vec_input_{label}_{i}",
        )
        for i in range(dim)
    ]
    return np.array(values, dtype=float)


def render_vector_operations() -> None:
    st.markdown("### 📊 Vector Operations (2D & 3D)")
    st.caption(
        "Adjust vector components, toggle standard basis vectors, and review exact LaTeX derivations alongside the interactive plot."
    )

    ctrl1, ctrl2, ctrl3 = st.columns([2, 1.1, 1.1])
    with ctrl1:
        operation = st.selectbox("Select Operation", VECTOR_OPS)
    two_vecs = operation in NEEDS_SECOND_VECTOR

    with ctrl2:
        if operation == OP_CROSS:
            dim = 3
            st.markdown("**Dimension**")
            st.caption("Locked to 3D (ℝ³) for cross product.")
        else:
            dim_choice = st.radio(
                "Dimension", ["2D Space", "3D Space"], horizontal=True
            )
            dim = 3 if dim_choice == "3D Space" else 2
    with ctrl3:
        st.markdown("**Canvas Aids**")
        show_basis = st.checkbox("Show basis (î, ĵ, k̂)", value=True)

    in_left, in_right = st.columns(2, gap="large")
    with in_left:
        a = input_vector_row("a", dim, [3.0, 2.0, 1.0])
    with in_right:
        if two_vecs:
            b = input_vector_row("b", dim, [1.0, 4.0, 2.0])
            k_val = None
        elif operation == OP_SCALE:
            b = None
            st.markdown("**Scalar Multiplier**")
            k_val = st.number_input("Scalar k", value=2.0, step=0.5)
        else:
            b = None
            k_val = None
            st.info("Single-vector operation: adjust components of vector **a** on the left.")

    st.divider()

    plot_col, calc_col = st.columns([1.42, 1.05], gap="large")
    vectors: list[dict] = []
    polygons: list[tuple] = []
    arcs: list[tuple] = []

    if show_basis:
        basis_defs = [("î", [1, 0, 0], SILVER), ("ĵ", [0, 1, 0], SILVER)]
        if dim == 3:
            basis_defs.append(("k̂", [0, 0, 1], SILVER))
        for b_label, b_raw, b_col in basis_defs:
            vectors.append(
                make_vector_trace(
                    b_label, b_raw[:dim], b_col, dash="dot", width=2
                )
            )

    with calc_col:
        st.subheader("Step-by-Step Solution")
        warning_text = None

        if operation == OP_ADD:
            res = a + b
            st.latex(
                r"\mathbf{a}+\mathbf{b}="
                + fmt_vec_latex(a)
                + "+"
                + fmt_vec_latex(b)
                + "="
                + fmt_vec_latex(res)
            )
            m1, m2 = st.columns(2)
            m1.metric("‖a + b‖", fmt_scalar(np.linalg.norm(res)))
            m2.metric("‖a‖ + ‖b‖", fmt_scalar(np.linalg.norm(a) + np.linalg.norm(b)))
            st.caption("Parallelogram rule: tip-to-tail addition gives the main diagonal.")
            vectors.extend(
                [
                    make_vector_trace("a", a, CHARCOAL),
                    make_vector_trace("b", b, MID_GRAY),
                    make_vector_trace("b (shifted)", b, MID_GRAY, tail=a, dash="dash", width=2),
                    make_vector_trace("a (shifted)", a, CHARCOAL, tail=b, dash="dash", width=2),
                    make_vector_trace("a + b", res, RED, width=4),
                ]
            )
            polygons.append(
                (np.array([np.zeros(dim), a, res, b]), "Parallelogram Span", RED)
            )

        elif operation == OP_SUB:
            res = a - b
            st.latex(
                r"\mathbf{a}-\mathbf{b}="
                + fmt_vec_latex(a)
                + "-"
                + fmt_vec_latex(b)
                + "="
                + fmt_vec_latex(res)
            )
            st.metric("Distance ‖a − b‖", fmt_scalar(np.linalg.norm(res)))
            st.caption("Geometrically, a − b points from the tip of b to the tip of a.")
            vectors.extend(
                [
                    make_vector_trace("a", a, CHARCOAL),
                    make_vector_trace("b", b, MID_GRAY),
                    make_vector_trace("a − b (origin)", res, RED, width=4),
                    make_vector_trace("a − b (b → a)", res, RED, tail=b, dash="dash", width=3),
                ]
            )

        elif operation == OP_SCALE:
            res = k_val * a
            st.latex(
                r"k\mathbf{a}="
                + fmt_scalar(k_val)
                + fmt_vec_latex(a)
                + "="
                + fmt_vec_latex(res)
            )
            m1, m2 = st.columns(2)
            m1.metric("‖a‖", fmt_scalar(np.linalg.norm(a)))
            m2.metric("‖k·a‖", fmt_scalar(np.linalg.norm(res)))
            if abs(k_val) < EPS:
                st.caption("Multiplying by zero collapses the vector to the origin.")
            else:
                direction = "same direction" if k_val > 0 else "opposite direction"
                stretch = (
                    "stretched"
                    if abs(k_val) > 1
                    else ("compressed" if abs(k_val) < 1 else "unchanged length")
                )
                st.caption(
                    f"Result keeps the {direction} and is {stretch} (scale factor |k| = {fmt_scalar(abs(k_val))})."
                )
            vectors.extend(
                [
                    make_vector_trace("a", a, CHARCOAL),
                    make_vector_trace(f"{fmt_scalar(k_val)}·a", res, RED, width=4),
                ]
            )

        elif operation == OP_DOT:
            dot_val = float(a @ b)
            terms = " + ".join(f"({fmt_scalar(x)})({fmt_scalar(y)})" for x, y in zip(a, b))
            st.latex(r"\mathbf{a}\cdot\mathbf{b}=" + terms + "=" + fmt_scalar(dot_val))
            st.metric("Scalar Product (a · b)", fmt_scalar(dot_val))
            if abs(dot_val) < 1e-9:
                badge_bg, badge_fg, badge_txt = "#f3f4f6", CHARCOAL, "Orthogonal (90°)"
            elif dot_val > 0:
                badge_bg, badge_fg, badge_txt = "#fef2f2", RED, "Acute Angle (< 90°)"
            else:
                badge_bg, badge_fg, badge_txt = "#f9e5e5", DARK_RED, "Obtuse Angle (> 90°)"
            st.markdown(
                f'<span class="status-badge" style="background:{badge_bg};color:{badge_fg};">'
                f'{badge_txt}</span>',
                unsafe_allow_html=True,
            )
            vectors.extend(
                [make_vector_trace("a", a, RED), make_vector_trace("b", b, CHARCOAL)]
            )
            if np.linalg.norm(b) > EPS:
                proj = (dot_val / float(b @ b)) * b
                vectors.append(
                    make_vector_trace("proj_b(a)", proj, DARK_RED, dash="dash", width=3)
                )
                arc_pts = sample_angle_arc(
                    a, b, 0.32 * min(np.linalg.norm(a), np.linalg.norm(b))
                )
                if arc_pts is not None:
                    arcs.append((arc_pts, "Angle θ", MID_GRAY, "solid"))

        elif operation == OP_CROSS:
            res = np.cross(a, b)
            det_rows = [
                r"\mathbf{i}&\mathbf{j}&\mathbf{k}",
                " & ".join(fmt_scalar(x) for x in a),
                " & ".join(fmt_scalar(x) for x in b),
            ]
            det_tex = r"\begin{vmatrix}" + r"\\".join(det_rows) + r"\end{vmatrix}"
            st.latex(r"\mathbf{a}\times\mathbf{b}=" + det_tex + "=" + fmt_vec_latex(res))
            m1, m2 = st.columns(2)
            m1.metric("Parallelogram Area ‖a×b‖", fmt_scalar(np.linalg.norm(res)))
            m2.metric("Check (a×b)·a ; ·b", f"{fmt_scalar(res @ a)} ; {fmt_scalar(res @ b)}")
            if np.linalg.norm(res) < EPS:
                st.caption("Zero vector result: a and b are parallel (or one is zero).")
            else:
                st.caption(
                    "Normal vector follows the right-hand rule and is perpendicular to both a and b."
                )
            vectors.extend(
                [
                    make_vector_trace("a", a, CHARCOAL),
                    make_vector_trace("b", b, MID_GRAY),
                    make_vector_trace("a × b", res, RED, width=4),
                ]
            )
            polygons.append(
                (np.array([np.zeros(3), a, a + b, b]), "Spanned Plane", SILVER)
            )

        elif operation == OP_NORM:
            mag = float(np.linalg.norm(a))
            sq_terms = " + ".join(f"({fmt_scalar(x)})^2" for x in a)
            st.latex(r"\|\mathbf{a}\|=\sqrt{" + sq_terms + "}=" + fmt_scalar(mag))
            st.metric("Euclidean Length ‖a‖", fmt_scalar(mag))
            vectors.append(make_vector_trace("a", a, CHARCOAL, width=4))
            if mag > EPS:
                unit_a = a / mag
                st.latex(
                    r"\hat{\mathbf{a}}=\frac{\mathbf{a}}{\|\mathbf{a}\|}="
                    + fmt_vec_latex(unit_a)
                )
                vectors.append(
                    make_vector_trace("unit vector â", unit_a, RED, dash="dash", width=3)
                )
                if dim == 2:
                    t = np.linspace(0, 2 * math.pi, 180)
                    circle = np.column_stack([mag * np.cos(t), mag * np.sin(t)])
                    arcs.append((circle, "Radius ‖a‖", SILVER, "dot"))
            else:
                st.caption("Zero vector has no defined unit direction.")

        elif operation == OP_ANGLE:
            na, nb = float(np.linalg.norm(a)), float(np.linalg.norm(b))
            vectors.extend(
                [make_vector_trace("a", a, RED), make_vector_trace("b", b, CHARCOAL)]
            )
            if na < EPS or nb < EPS:
                warning_text = "Angle is undefined when either vector is the zero vector."
            else:
                dot_val = float(a @ b)
                cos_val = float(np.clip(dot_val / (na * nb), -1.0, 1.0))
                theta = math.acos(cos_val)
                st.latex(
                    r"\cos\theta=\frac{\mathbf{a}\cdot\mathbf{b}}{\|\mathbf{a}\|\,\|\mathbf{b}\|}=\frac{"
                    + fmt_scalar(dot_val)
                    + "}{"
                    + fmt_scalar(na)
                    + r"\cdot "
                    + fmt_scalar(nb)
                    + f"}}={cos_val:.4f}"
                )
                st.latex(
                    rf"\theta=\arccos({cos_val:.4f})={math.degrees(theta):.2f}^\circ"
                )
                m1, m2 = st.columns(2)
                m1.metric("Angle (Degrees)", f"{math.degrees(theta):.2f}°")
                m2.metric("Angle (Radians)", f"{theta:.4f}")
                arc_pts = sample_angle_arc(a, b, 0.36 * min(na, nb))
                if arc_pts is not None:
                    arcs.append((arc_pts, "Angle θ", SOFT_RED, "solid"))

        elif operation == OP_PROJ:
            vectors.extend(
                [make_vector_trace("a", a, CHARCOAL), make_vector_trace("b", b, MID_GRAY)]
            )
            bb = float(b @ b)
            if bb < EPS:
                warning_text = "Projection onto the zero vector is undefined."
            else:
                dot_val = float(a @ b)
                proj = (dot_val / bb) * b
                perp = a - proj
                st.latex(
                    r"\mathrm{proj}_{\mathbf{b}}\mathbf{a}=\frac{\mathbf{a}\cdot\mathbf{b}}{\mathbf{b}\cdot\mathbf{b}}\mathbf{b}=\frac{"
                    + fmt_scalar(dot_val)
                    + "}{"
                    + fmt_scalar(bb)
                    + "}"
                    + fmt_vec_latex(b)
                    + "="
                    + fmt_vec_latex(proj)
                )
                st.metric("Scalar Component comp_b(a)", fmt_scalar(dot_val / math.sqrt(bb)))
                st.latex(
                    r"\mathbf{a}_{\perp}=\mathbf{a}-\mathrm{proj}_{\mathbf{b}}\mathbf{a}="
                    + fmt_vec_latex(perp)
                )
                vectors.extend(
                    [
                        make_vector_trace("proj_b(a)", proj, RED, width=4),
                        make_vector_trace("orthogonal a⊥", perp, DARK_RED, tail=proj, dash="dash", width=3),
                    ]
                )

        if warning_text:
            st.warning(warning_text)

    with plot_col:
        st.subheader(f"Interactive {dim}D Plot")
        fig = (
            build_2d_figure(vectors, polygons, arcs)
            if dim == 2
            else build_3d_figure(vectors, polygons, arcs)
        )
        st.plotly_chart(fig, theme=None)
        if dim == 3:
            st.caption("Drag to orbit, scroll to zoom, and double-click to reset view.")


# =====================================================================
# MENU 3: Image Transformations
# =====================================================================
def generate_sample_image(width: int = 440, height: int = 320) -> Image.Image:
    """Create a clean white, soft gray, and red asymmetric sample image."""
    canvas = Image.new("RGBA", (width, height), (247, 248, 250, 255))
    draw = ImageDraw.Draw(canvas)

    for gx in range(0, width, 40):
        draw.line([(gx, 0), (gx, height)], fill=(226, 229, 234, 255), width=1)
    for gy in range(0, height, 40):
        draw.line([(0, gy), (width, gy)], fill=(226, 229, 234, 255), width=1)

    draw.rectangle([155, 56, 200, 260], fill=(75, 85, 99, 255))
    draw.rectangle([155, 56, 330, 102], fill=(209, 44, 44, 255))
    draw.rectangle([155, 138, 286, 180], fill=(156, 163, 175, 255))

    draw.ellipse([22, 22, 58, 58], fill=(209, 44, 44, 255))
    draw.rectangle([0, 0, width - 1, height - 1], outline=(156, 163, 175, 255), width=4)
    draw.text((22, height - 28), "SAMPLE", fill=(55, 65, 81, 255))
    return canvas


def build_transform_matrix(kind: str, w: int, h: int):
    """Render parameter controls and return (3x3 matrix, summary dict, symbolic LaTeX)."""
    if kind == "Rotation":
        angle = st.slider("Rotation Angle θ (degrees, CCW)", -360, 360, 40)
        rad = math.radians(angle)
        cos_a, sin_a = math.cos(rad), math.sin(rad)
        mat = np.array([[cos_a, -sin_a, 0.0], [sin_a, cos_a, 0.0], [0.0, 0.0, 1.0]])
        sym = r"\begin{bmatrix}\cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1\end{bmatrix}"
        return mat, {"Angle θ": f"{angle}°"}, sym

    if kind == "Scaling":
        lock_ratio = st.checkbox("Lock aspect ratio (sx = sy)", value=True)
        sx = st.slider("Horizontal Scale (sx)", 0.2, 3.0, 1.4, 0.1)
        sy = sx if lock_ratio else st.slider("Vertical Scale (sy)", 0.2, 3.0, 1.0, 0.1)
        mat = np.array([[sx, 0.0, 0.0], [0.0, sy, 0.0], [0.0, 0.0, 1.0]])
        sym = r"\begin{bmatrix}s_x & 0 & 0 \\ 0 & s_y & 0 \\ 0 & 0 & 1\end{bmatrix}"
        return mat, {"sx": sx, "sy": sy}, sym

    if kind == "Reflection":
        axes_map = {
            "Across X-axis (y → −y)": (
                np.array([[1.0, 0.0], [0.0, -1.0]]),
                r"\begin{bmatrix}1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 1\end{bmatrix}",
            ),
            "Across Y-axis (x → −x)": (
                np.array([[-1.0, 0.0], [0.0, 1.0]]),
                r"\begin{bmatrix}-1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}",
            ),
            "Across line y = x": (
                np.array([[0.0, 1.0], [1.0, 0.0]]),
                r"\begin{bmatrix}0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1\end{bmatrix}",
            ),
            "Across line y = −x": (
                np.array([[0.0, -1.0], [-1.0, 0.0]]),
                r"\begin{bmatrix}0 & -1 & 0 \\ -1 & 0 & 0 \\ 0 & 0 & 1\end{bmatrix}",
            ),
            "Through Center Origin": (
                np.array([[-1.0, 0.0], [0.0, -1.0]]),
                r"\begin{bmatrix}-1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 1\end{bmatrix}",
            ),
            "Across Custom Line at Angle α": (
                None,
                r"\begin{bmatrix}\cos 2\alpha & \sin 2\alpha & 0 \\ \sin 2\alpha & -\cos 2\alpha & 0 \\ 0 & 0 & 1\end{bmatrix}",
            ),
        }
        chosen = st.selectbox("Reflection Axis", list(axes_map.keys()))
        linear_block, sym = axes_map[chosen]
        meta = {"Axis": chosen}
        if linear_block is None:
            alpha = st.slider("Line Angle α (degrees)", -180, 180, 30)
            t = math.radians(2 * alpha)
            linear_block = np.array(
                [[math.cos(t), math.sin(t)], [math.sin(t), -math.cos(t)]]
            )
            meta["α"] = f"{alpha}°"
        mat = np.eye(3)
        mat[:2, :2] = linear_block
        return mat, meta, sym

    if kind == "Shearing":
        mode = st.radio(
            "Shear Direction",
            ["Horizontal (x' = x + kx·y)", "Vertical (y' = y + ky·x)", "Combined"],
            horizontal=True,
        )
        kx = ky = 0.0
        if mode.startswith("Horizontal") or mode == "Combined":
            kx = st.slider("Horizontal Shear Factor (kx)", -1.5, 1.5, 0.45, 0.05)
        if mode.startswith("Vertical") or mode == "Combined":
            ky = st.slider("Vertical Shear Factor (ky)", -1.5, 1.5, 0.35, 0.05)
        mat = np.array([[1.0, kx, 0.0], [ky, 1.0, 0.0], [0.0, 0.0, 1.0]])
        sym = r"\begin{bmatrix}1 & k_x & 0 \\ k_y & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}"
        return mat, {"kx": kx, "ky": ky}, sym

    tx = st.slider("Horizontal Shift tx (px, + right)", -w, w, 55, 5)
    ty = st.slider("Vertical Shift ty (px, + up)", -h, h, 30, 5)
    mat = np.array([[1.0, 0.0, float(tx)], [0.0, 1.0, float(ty)], [0.0, 0.0, 1.0]])
    sym = r"\begin{bmatrix}1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1\end{bmatrix}"
    return mat, {"tx": f"{tx} px", "ty": f"{ty} px"}, sym


def corners_homogeneous(w: int, h: int) -> np.ndarray:
    """Return image corners in centered Cartesian coordinates (+y up)."""
    return np.array(
        [
            [-w / 2, -h / 2, 1.0],
            [w / 2, -h / 2, 1.0],
            [w / 2, h / 2, 1.0],
            [-w / 2, h / 2, 1.0],
        ]
    ).T


def warp_image(img: Image.Image, M: np.ndarray, max_dim: int = 3000) -> Image.Image:
    w, h = img.size
    warped_corners = M @ corners_homogeneous(w, h)
    out_w = int(min(max(math.ceil(2 * np.max(np.abs(warped_corners[0]))), 1), max_dim))
    out_h = int(min(max(math.ceil(2 * np.max(np.abs(warped_corners[1]))), 1), max_dim))

    px_to_math_out = np.array(
        [[1.0, 0.0, -out_w / 2], [0.0, -1.0, out_h / 2], [0.0, 0.0, 1.0]]
    )
    math_to_px_in = np.array(
        [[1.0, 0.0, w / 2], [0.0, -1.0, h / 2], [0.0, 0.0, 1.0]]
    )
    affine_map = math_to_px_in @ np.linalg.inv(M) @ px_to_math_out
    coeffs = tuple(affine_map[:2, :].ravel())
    return img.transform(
        (out_w, out_h),
        Image.Transform.AFFINE,
        coeffs,
        resample=Image.Resampling.BILINEAR,
        fillcolor=(0, 0, 0, 0),
    )


def render_image_transformations() -> None:
    st.markdown("### 🖼️ Image Transformations")
    st.caption(
        "Apply 2D homogeneous transformations relative to the image center (+y axis pointing upward)."
    )

    top_up, top_kind = st.columns([1.3, 1], gap="large")
    with top_up:
        uploaded = st.file_uploader(
            "Upload Image (PNG, JPG, JPEG, WEBP, BMP)",
            type=["png", "jpg", "jpeg", "webp", "bmp"],
        )
    with top_kind:
        transform_kind = st.selectbox(
            "Transformation Type",
            ["Rotation", "Scaling", "Reflection", "Shearing", "Translation"],
        )

    if uploaded is not None:
        try:
            src_img = ImageOps.exif_transpose(Image.open(uploaded)).convert("RGBA")
            src_img.thumbnail((720, 720))
        except Exception:
            st.error("Unable to read that image file. Please try another format.")
            return
    else:
        src_img = generate_sample_image()
        st.info(
            "Using the built-in sample image. Upload your own photo above to transform custom images."
        )

    w, h = src_img.size

    p_left, p_right = st.columns([1.55, 1], gap="large")
    with p_left:
        M, params_dict, sym_latex = build_transform_matrix(transform_kind, w, h)
    with p_right:
        transparent_bg = st.checkbox("Transparent canvas (PNG)", value=False)
        bg_hex = "#FFFFFF" if transparent_bg else st.color_picker("Canvas Fill", "#FFFFFF")
        export_fmt = st.radio("Download Format", ["PNG", "JPEG"], horizontal=True)

    det_val = float(np.linalg.det(M[:2, :2]))
    st.divider()

    if abs(det_val) < 1e-6:
        st.error(
            "Singular matrix detected (determinant ≈ 0). Adjust the parameters so the transformation stays invertible."
        )
        return

    transformed = warp_image(src_img, M)
    if not transparent_bg:
        fill_layer = Image.new("RGBA", transformed.size, bg_hex)
        fill_layer.alpha_composite(transformed)
        preview_img = fill_layer
    else:
        preview_img = transformed

    out_buffer = io.BytesIO()
    if export_fmt == "JPEG":
        rgb_layer = Image.new("RGBA", preview_img.size, bg_hex)
        rgb_layer.alpha_composite(preview_img)
        rgb_layer.convert("RGB").save(out_buffer, format="JPEG", quality=92)
        mime_type, ext = "image/jpeg", "jpg"
    else:
        preview_img.save(out_buffer, format="PNG")
        mime_type, ext = "image/png", "png"

    g_before, g_after = st.columns(2, gap="large")
    with g_before:
        st.subheader("Original Image")
        st.image(src_img, caption=f"{w} × {h} px")
    with g_after:
        st.subheader(f"Transformed ({transform_kind})")
        st.image(preview_img, caption=f"{preview_img.size[0]} × {preview_img.size[1]} px")
        st.download_button(
            f"⬇️ Download Result ({export_fmt})",
            data=out_buffer.getvalue(),
            file_name=f"transformed_{transform_kind.lower()}.{ext}",
            mime=mime_type,
        )

    st.divider()

    m_col, frame_col = st.columns([1.05, 1.2], gap="large")
    with m_col:
        st.subheader("Matrix Inspector")
        summary_str = " · ".join(
            f"**{k}:** {fmt_scalar(v) if isinstance(v, (int, float, np.floating)) else v}"
            for k, v in params_dict.items()
        )
        st.markdown(summary_str)
        st.latex(r"M_{\text{symbolic}} = " + sym_latex)
        st.latex(r"M = " + fmt_mat_latex(M))
        st.latex(
            r"\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix} = M \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}"
        )

        orient_label = (
            "Orientation Preserved"
            if det_val > 0
            else "Orientation Reversed (Reflection)"
        )
        orient_bg = "#f3f4f6" if det_val > 0 else "#fef2f2"
        orient_fg = CHARCOAL if det_val > 0 else RED
        st.metric("Determinant det(M₂ₓ₂) — Area Factor", fmt_scalar(det_val))
        st.markdown(
            f'<span class="status-badge" style="background:{orient_bg};color:{orient_fg};">'
            f'{orient_label}</span>',
            unsafe_allow_html=True,
        )

        with st.expander("View Inverse Matrix (M⁻¹)"):
            st.latex(r"M^{-1} = " + fmt_mat_latex(np.linalg.inv(M)))
            st.caption("Applying M⁻¹ maps transformed coordinates back to the original image.")

    with frame_col:
        st.subheader("Frame & Basis Deformation")
        orig_corners = corners_homogeneous(w, h)[:2].T
        new_corners = (M @ corners_homogeneous(w, h))[:2].T
        scale_len = 0.35 * min(w, h)
        origin_t = (M @ np.array([0.0, 0.0, 1.0]))[:2]
        e1_t = (M @ np.array([scale_len, 0.0, 1.0]))[:2]
        e2_t = (M @ np.array([0.0, scale_len, 1.0]))[:2]

        frame_vecs = [
            make_vector_trace("e₁ (original)", [scale_len, 0.0], SILVER, dash="dot", width=2),
            make_vector_trace("e₂ (original)", [0.0, scale_len], SILVER, dash="dot", width=2),
            make_vector_trace("M·e₁ (transformed)", e1_t, RED, tail=origin_t, width=3),
            make_vector_trace("M·e₂ (transformed)", e2_t, CHARCOAL, tail=origin_t, width=3),
        ]
        frame_polys = [
            (orig_corners, "Original Frame", MID_GRAY),
            (new_corners, "Transformed Frame", RED),
        ]
        st.plotly_chart(build_2d_figure(frame_vecs, frame_polys), theme=None)


# =====================================================================
# Entry Point
# =====================================================================
def main() -> None:
    inject_theme()
    if "active_view" not in st.session_state:
        st.session_state["active_view"] = MENU_TEAM

    current = render_sidebar_nav()
    if current == MENU_TEAM:
        render_team_profile()
    elif current == MENU_VECTORS:
        render_vector_operations()
    else:
        render_image_transformations()

    st.markdown(
        '<div class="footer-note">'
        'Final Project — Group 6 • Reyfa Nabila Putri (004202500123) · '
        'Bunga Gembira (004202300037) · '
        'Kenzie Adityawarman (00420250008)'
        '</div>',
        unsafe_allow_html=True,
    )


main()

from sound_fx import add_click_sounds
add_click_sounds()
