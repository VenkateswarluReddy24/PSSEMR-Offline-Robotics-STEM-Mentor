"""PSSEMR Tholahunse visual system.

All colors are local design tokens. No external fonts, images, CSS, JS, or
network resources are required at runtime.
"""
from __future__ import annotations

from string import Template

LIGHT = {
    "bg": "#f4f7fb",
    "bg_end": "#edf3fa",
    "surface": "#ffffff",
    "surface_alt": "#f7f9fc",
    "surface_strong": "#ffffff",
    "text": "#10213d",
    "muted": "#60728b",
    "border": "#d7e1ed",
    "border_strong": "#c5d3e3",
    "input": "#ffffff",
    "input_text": "#10213d",
    "accent": "#1d67d8",
    "accent_hover": "#1558be",
    "accent_soft": "#eaf2ff",
    "accent_soft_strong": "#dcecff",
    "success": "#16835d",
    "success_soft": "#eaf8f2",
    "warning": "#9a6300",
    "warning_soft": "#fff6df",
    "danger": "#b9363f",
    "danger_soft": "#fff0f1",
    "info": "#0d6f92",
    "info_soft": "#eaf8fc",
    "sidebar_bg": "#ffffff",
    "sidebar_text": "#10213d",
    "sidebar_muted": "#60728b",
    "sidebar_hover": "#eef4fb",
    "sidebar_active": "#e7f0ff",
    "sidebar_border": "#d7e1ed",
    "code_bg": "#0d1726",
    "code_text": "#e6f0fb",
    "shadow": "0 12px 30px rgba(24, 48, 83, 0.07)",
    "shadow_strong": "0 18px 42px rgba(24, 48, 83, 0.11)",
    "grid": "rgba(71, 118, 168, 0.05)",
}

DARK = {
    "bg": "#07111f",
    "bg_end": "#0b1728",
    "surface": "#0f1b2d",
    "surface_alt": "#0c1727",
    "surface_strong": "#132238",
    "text": "#edf4ff",
    "muted": "#a2b4cc",
    "border": "#253852",
    "border_strong": "#334c6d",
    "input": "#0c1727",
    "input_text": "#edf4ff",
    "accent": "#55a8ff",
    "accent_hover": "#78bcff",
    "accent_soft": "#102c48",
    "accent_soft_strong": "#163b5f",
    "success": "#4bd39b",
    "success_soft": "#103326",
    "warning": "#f2ba52",
    "warning_soft": "#3a2b12",
    "danger": "#ff7f87",
    "danger_soft": "#3b171c",
    "info": "#62caea",
    "info_soft": "#10303b",
    "sidebar_bg": "#081425",
    "sidebar_text": "#edf4ff",
    "sidebar_muted": "#a7bad3",
    "sidebar_hover": "#11223a",
    "sidebar_active": "#163657",
    "sidebar_border": "#243a55",
    "code_bg": "#060d17",
    "code_text": "#e8f1fb",
    "shadow": "0 15px 38px rgba(0, 0, 0, 0.25)",
    "shadow_strong": "0 22px 54px rgba(0, 0, 0, 0.34)",
    "grid": "rgba(102, 157, 209, 0.045)",
}

LEVEL_COLORS = {
    "Beginner": "#239a67",
    "Intermediate": "#c77b08",
    "Advanced": "#d14c58",
}

_CSS = Template(
r"""
<style>
:root {
  --bg: $bg;
  --bg-end: $bg_end;
  --surface: $surface;
  --surface-alt: $surface_alt;
  --surface-strong: $surface_strong;
  --text: $text;
  --muted: $muted;
  --border: $border;
  --border-strong: $border_strong;
  --input: $input;
  --input-text: $input_text;
  --accent: $accent;
  --accent-hover: $accent_hover;
  --accent-soft: $accent_soft;
  --accent-soft-strong: $accent_soft_strong;
  --success: $success;
  --success-soft: $success_soft;
  --warning: $warning;
  --warning-soft: $warning_soft;
  --danger: $danger;
  --danger-soft: $danger_soft;
  --info: $info;
  --info-soft: $info_soft;
  --sidebar-bg: $sidebar_bg;
  --sidebar-text: $sidebar_text;
  --sidebar-muted: $sidebar_muted;
  --sidebar-hover: $sidebar_hover;
  --sidebar-active: $sidebar_active;
  --sidebar-border: $sidebar_border;
  --code-bg: $code_bg;
  --code-text: $code_text;
  --shadow: $shadow;
  --shadow-strong: $shadow_strong;
  --grid: $grid;
  --radius-sm: 10px;
  --radius-md: 14px;
  --radius-lg: 18px;
  --radius-xl: 22px;
}

html, body, .stApp, .stApp button, .stApp input, .stApp textarea,
.stApp select, .stApp [role="button"] {
  font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont,
    "Segoe UI", sans-serif;
}

html, body, .stApp, [data-testid="stAppViewContainer"] {
  overflow-x: hidden !important;
  background: var(--bg) !important;
}

.stApp {
  min-height: 100vh;
  color: var(--text);
  background:
    radial-gradient(760px 330px at 0% 0%, rgba(61, 144, 230, .09), transparent 70%),
    radial-gradient(700px 320px at 100% 0%, rgba(38, 104, 194, .07), transparent 72%),
    linear-gradient(180deg, var(--bg), var(--bg-end));
}

.stApp::before {
  content: "";
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 0;
  background-image:
    linear-gradient(var(--grid) 1px, transparent 1px),
    linear-gradient(90deg, var(--grid) 1px, transparent 1px);
  background-size: 48px 48px;
  mask-image: linear-gradient(to bottom, black 0%, transparent 62%);
  -webkit-mask-image: linear-gradient(to bottom, black 0%, transparent 62%);
}

header, [data-testid="stHeader"], [data-testid="stToolbar"], #MainMenu, footer {
  display: none !important;
  height: 0 !important;
  min-height: 0 !important;
}

[data-testid="stAppViewContainer"] > .main,
[data-testid="stAppViewContainer"] .main {
  background: transparent !important;
}

[data-testid="stAppViewContainer"] .main .block-container {
  position: relative;
  z-index: 1;
  width: 100%;
  max-width: 1480px !important;
  margin: 0 auto;
  padding: .6rem clamp(1rem, 2vw, 1.8rem) 7.75rem !important;
}

.stMarkdown, [data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p, [data-testid="stMarkdownContainer"] li {
  color: var(--text);
}

[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p,
.stCaption {
  color: var(--muted) !important;
}

[data-testid="stVerticalBlock"] { min-width: 0; }

a { color: var(--accent); }
a:focus-visible, button:focus-visible, input:focus-visible,
textarea:focus-visible, select:focus-visible, [role="button"]:focus-visible {
  outline: 3px solid color-mix(in srgb, var(--accent) 38%, transparent);
  outline-offset: 2px;
}

/* ============================== SIDEBAR ============================== */
section[data-testid="stSidebar"] {
  background: var(--sidebar-bg) !important;
  border-right: 1px solid var(--sidebar-border) !important;
}
section[data-testid="stSidebar"] > div:first-child { padding: 16px 14px 14px; }
section[data-testid="stSidebar"] * { color: var(--sidebar-text); }
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
  color: var(--sidebar-muted) !important;
}
section[data-testid="stSidebar"] hr {
  border-color: var(--sidebar-border) !important;
  margin: 14px 0;
}
.brand {
  display: flex !important;
  flex-direction: column !important;
  align-items: stretch !important;
  gap: 8px !important;
  padding: 0 0 13px !important;
}
.school-logo-sidebar {
  display: block !important;
  width: min(100%, 184px) !important;
  height: auto !important;
  aspect-ratio: 366 / 123 !important;
  object-fit: contain !important;
  object-position: center !important;
  background: #fff !important;
  border: 0 !important;
  border-radius: 10px !important;
  padding: 5px !important;
  box-sizing: border-box !important;
  box-shadow: var(--shadow) !important;
}
.brand-copy { min-width: 0 !important; padding-left: 2px !important; }
.brand-copy span {
  display: block !important;
  margin: 0 !important;
  color: var(--sidebar-muted) !important;
  font-size: 10.5px !important;
  line-height: 1.35 !important;
  letter-spacing: .06em !important;
  text-transform: uppercase !important;
}
section[data-testid="stSidebar"] [data-testid="stRadio"] > label { display: none; }
section[data-testid="stSidebar"] [role="radiogroup"] { gap: 5px; }
section[data-testid="stSidebar"] [role="radiogroup"] label {
  min-height: 42px;
  box-sizing: border-box;
  padding: 7px 10px !important;
  margin: 0 !important;
  border: 1px solid transparent !important;
  border-radius: 12px !important;
  background: transparent !important;
  color: var(--sidebar-text) !important;
  transition: background .16s ease, border-color .16s ease, transform .16s ease;
}
section[data-testid="stSidebar"] [role="radiogroup"] label span { color: inherit !important; }
section[data-testid="stSidebar"] [role="radiogroup"] label:hover {
  background: var(--sidebar-hover) !important;
  border-color: var(--sidebar-border) !important;
  transform: translateX(2px);
}
section[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
  background: var(--sidebar-active) !important;
  border-color: color-mix(in srgb, var(--accent) 35%, var(--sidebar-border)) !important;
  box-shadow: inset 3px 0 0 var(--accent);
}
section[data-testid="stSidebar"] .stButton > button,
section[data-testid="stSidebar"] .stDownloadButton > button {
  min-height: 40px;
  background: transparent !important;
  border: 1px solid var(--sidebar-border) !important;
  color: var(--sidebar-text) !important;
  box-shadow: none !important;
}
section[data-testid="stSidebar"] .stButton > button:hover,
section[data-testid="stSidebar"] .stDownloadButton > button:hover {
  background: var(--sidebar-hover) !important;
  border-color: var(--accent) !important;
  color: var(--sidebar-text) !important;
}
.side-note {
  margin-top: 11px;
  padding: 11px 12px;
  border-radius: 13px;
  background: color-mix(in srgb, var(--success) 8%, transparent);
  border: 1px solid color-mix(in srgb, var(--success) 20%, var(--sidebar-border));
  color: var(--sidebar-text);
  font-size: 10.5px;
  line-height: 1.45;
}
.side-note code { color: var(--sidebar-text); }
.live-dot {
  display: inline-block;
  width: 7px;
  height: 7px;
  margin-right: 6px;
  border-radius: 50%;
  background: #35c68e;
  box-shadow: 0 0 0 0 rgba(53,198,142,.35);
  animation: livePulse 2.6s infinite;
}
@keyframes livePulse { 65%, 100% { box-shadow: 0 0 0 7px rgba(53,198,142,0); } }

/* ============================== MASTHEAD ============================== */
.masthead {
  display: grid !important;
  grid-template-columns: minmax(150px, 235px) minmax(0, 1fr) auto !important;
  align-items: center !important;
  column-gap: 17px !important;
  min-height: 82px !important;
  margin: 0 0 11px !important;
  padding: 9px 15px 9px 18px !important;
  box-sizing: border-box;
  border: 1px solid var(--border) !important;
  border-radius: 18px !important;
  background: linear-gradient(90deg, rgba(213,58,50,.05), transparent 26%), var(--surface-strong) !important;
  box-shadow: var(--shadow) !important;
  position: relative;
}
.masthead::before {
  content: "";
  position: absolute;
  left: -1px;
  top: -1px;
  bottom: -1px;
  width: 4px;
  border-radius: 18px 0 0 18px;
  background: linear-gradient(180deg, #d33a31 0%, #e4a01b 52%, #278f5f 100%);
}
.mast-logo-wrap { min-width: 0; display: flex; align-items: center; }
.school-logo-main {
  display: block !important;
  width: min(100%, 225px) !important;
  height: auto !important;
  aspect-ratio: 366 / 123 !important;
  object-fit: contain !important;
  object-position: center left !important;
  background: #fff !important;
  border: 0 !important;
  border-radius: 9px !important;
  padding: 5px !important;
  box-sizing: border-box !important;
  box-shadow: 0 7px 20px rgba(18,35,61,.10) !important;
}
.school-logo-fallback {
  display: flex !important;
  flex-direction: column !important;
  align-items: flex-start !important;
  justify-content: center !important;
  min-width: 150px !important;
  min-height: 54px !important;
  padding: 8px 14px !important;
  box-sizing: border-box !important;
  border-radius: 9px !important;
  background: linear-gradient(135deg, var(--surface-alt), var(--surface-strong)) !important;
  border: 1px solid var(--border) !important;
  color: var(--text) !important;
  box-shadow: var(--shadow) !important;
}
.school-logo-fallback strong {
  color: var(--text) !important;
  font-size: 15px !important;
  line-height: 1 !important;
  font-weight: 900 !important;
  letter-spacing: .08em !important;
}
.school-logo-fallback span {
  margin-top: 4px !important;
  color: var(--muted) !important;
  font-size: 9px !important;
  line-height: 1.1 !important;
  font-weight: 750 !important;
  letter-spacing: .04em !important;
}
.sidebar-fallback {
  width: min(100%, 184px) !important;
  min-width: 0 !important;
  min-height: 76px !important;
}
.sidebar-fallback strong { font-size: 17px !important; }
.sidebar-fallback span { font-size: 9.5px !important; }
.mast-text { min-width: 0; align-self: center; }
.mast-kicker {
  margin-bottom: 5px !important;
  color: var(--accent) !important;
  font-size: 10px !important;
  line-height: 1 !important;
  font-weight: 850 !important;
  letter-spacing: .15em !important;
  text-transform: uppercase !important;
}
.mast-sub {
  color: var(--muted) !important;
  font-size: clamp(10.5px, 1vw, 13px) !important;
  line-height: 1.4 !important;
  font-weight: 680 !important;
}
.mast-tag {
  justify-self: end !important;
  white-space: nowrap !important;
  padding: 7px 11px !important;
  border: 1px solid color-mix(in srgb, var(--accent) 28%, var(--border)) !important;
  border-radius: 999px !important;
  background: var(--accent-soft) !important;
  color: var(--accent) !important;
  font-size: 10px !important;
  font-weight: 820 !important;
}

/* ============================== HERO ============================== */
.card {
  box-sizing: border-box;
  border: 1px solid var(--border);
  border-radius: var(--radius-xl);
  background: var(--surface);
  box-shadow: var(--shadow);
}
.hero {
  position: relative;
  overflow: hidden;
  padding: 21px 24px !important;
  margin-bottom: 11px;
  background:
    radial-gradient(440px 190px at 91% 50%, color-mix(in srgb, var(--accent) 10%, transparent), transparent 70%),
    var(--surface);
}
.hero-grid {
  position: relative;
  z-index: 2;
  display: grid;
  grid-template-columns: minmax(0, 1.55fr) minmax(175px, .45fr);
  gap: 21px;
  align-items: center;
}
.eyebrow {
  display: inline-flex;
  align-items: center;
  min-height: 27px;
  padding: 5px 10px;
  box-sizing: border-box;
  border: 1px solid var(--border);
  border-radius: 999px;
  background: var(--accent-soft);
  color: var(--accent);
  font-size: 9.8px;
  line-height: 1.2;
  font-weight: 850;
  letter-spacing: .09em;
  text-transform: uppercase;
}
.hero h1 {
  max-width: 760px;
  margin: 10px 0 8px;
  color: var(--text);
  font-size: clamp(31px, 3.4vw, 47px);
  line-height: 1.03;
  letter-spacing: -.045em;
  font-weight: 900;
}
.hero h1 em { font-style: normal; color: var(--accent); }
.hero p { max-width: 700px; margin: 0; color: var(--muted); font-size: 13.5px; line-height: 1.55; }
.pill-row { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 14px; }
.pill {
  padding: 6px 9px;
  border: 1px solid var(--border);
  border-radius: 999px;
  background: var(--surface-alt);
  color: var(--text);
  font-size: 10.8px;
  line-height: 1.1;
  font-weight: 760;
}
/* ============================== HERO ============================== */
.card {
  box-sizing: border-box;
  border: 1px solid var(--border);
  border-radius: var(--radius-xl);
  background: var(--surface);
  box-shadow: var(--shadow);
}

.hero {
  position: relative;
  overflow: hidden;
  padding: 21px 24px !important;
  margin-bottom: 11px;
  background:
    radial-gradient(
      440px 190px at 91% 50%,
      color-mix(in srgb, var(--accent) 10%, transparent),
      transparent 70%
    ),
    var(--surface);
}

.hero-grid {
  position: relative;
  z-index: 2;
  display: grid;
  grid-template-columns: minmax(0, 1.55fr) minmax(175px, .45fr);
  gap: 21px;
  align-items: center;
}

.eyebrow {
  display: inline-flex;
  align-items: center;
  min-height: 27px;
  padding: 5px 10px;
  box-sizing: border-box;
  border: 1px solid var(--border);
  border-radius: 999px;
  background: var(--accent-soft);
  color: var(--accent);
  font-size: 9.8px;
  line-height: 1.2;
  font-weight: 850;
  letter-spacing: .09em;
  text-transform: uppercase;
}

.hero h1 {
  max-width: 760px;
  margin: 10px 0 8px;
  color: var(--text);
  font-size: clamp(31px, 3.4vw, 47px);
  line-height: 1.03;
  letter-spacing: -.045em;
  font-weight: 900;
}

.hero h1 em {
  font-style: normal;
  color: var(--accent);
}

.hero p {
  max-width: 700px;
  margin: 0;
  color: var(--muted);
  font-size: 13.5px;
  line-height: 1.55;
}

.pill-row {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
  margin-top: 14px;
}

.pill {
  padding: 6px 9px;
  border: 1px solid var(--border);
  border-radius: 999px;
  background: var(--surface-alt);
  color: var(--text);
  font-size: 10.8px;
  line-height: 1.1;
  font-weight: 760;
}

/* ================================================================
   PREMIUM RECEPTION-STYLE ROBOT
   Uses the EXISTING HTML in app.py:
   .robot > .robot-face > .robot-eye + .robot-mouth + .robot-base
   No app.py changes are required.
   ================================================================ */

.robot-wrap {
  position: relative;
  min-height: 168px;
  display: grid;
  place-items: center;
  overflow: visible;
}

/* Soft atmospheric glow behind the character */
.robot-wrap::before {
  content: "";
  position: absolute;
  width: 165px;
  height: 110px;
  left: 50%;
  top: 40%;
  transform: translate(-50%, -50%);
  border-radius: 50%;
  background: radial-gradient(
    circle,
    color-mix(in srgb, var(--accent) 14%, transparent),
    transparent 68%
  );
  filter: blur(5px);
  pointer-events: none;
}

/* Robot head/body silhouette */
.robot {
  position: relative;
  width: 150px;
  height: 150px;
  border-radius: 42px 42px 36px 36px;
  background:
    linear-gradient(
      145deg,
      #ffffff 0%,
      #f7fbff 42%,
      #d9eafb 100%
    );
  border: 1px solid rgba(255,255,255,.96);
  box-shadow:
    0 22px 44px rgba(39, 90, 150, .20),
    inset 0 2px 6px rgba(255,255,255,.98),
    inset 0 -10px 20px rgba(88, 143, 201, .08);
  animation: psRobotFloat 5.2s ease-in-out infinite;
}

/* Antenna stem */
.robot::before {
  content: "";
  position: absolute;
  left: 50%;
  top: -19px;
  width: 4px;
  height: 20px;
  transform: translateX(-50%);
  border-radius: 999px;
  background: linear-gradient(
    180deg,
    #7bd6ff 0%,
    #3488ed 100%
  );
  z-index: 1;
}

/* Antenna light */
.robot::after {
  content: "";
  position: absolute;
  left: 50%;
  top: -30px;
  width: 12px;
  height: 12px;
  transform: translateX(-50%);
  border-radius: 50%;
  background: #51def0;
  box-shadow:
    0 0 8px rgba(81, 222, 240, .90),
    0 0 22px rgba(81, 222, 240, .42);
  animation: psAntennaPulse 2.4s ease-in-out infinite;
  z-index: 2;
}

/* Left + right ear modules */
.robot-face::before,
.robot-face::after {
  content: "";
  position: absolute;
  top: 38px;
  width: 10px;
  height: 31px;
  border-radius: 999px;
  background: linear-gradient(
    180deg,
    #e5f3ff,
    #adceeb
  );
  border: 1px solid rgba(112,157,202,.42);
  box-shadow:
    0 5px 11px rgba(33,79,130,.10);
  z-index: 1;
}

.robot-face::before {
  left: -24px;
}

.robot-face::after {
  right: -24px;
}

/* Main face display / visor */
.robot-face {
  position: absolute;
  inset: 24px 17px 46px;
  border-radius: 28px;
  background:
    radial-gradient(
      circle at 50% 8%,
      rgba(72,132,195,.16),
      transparent 50%
    ),
    linear-gradient(
      145deg,
      #06101d 0%,
      #11243b 53%,
      #06101c 100%
    );
  border: 2px solid rgba(31,61,95,.62);
  box-shadow:
    inset 0 0 22px rgba(71,151,226,.12),
    0 7px 18px rgba(4,16,29,.25);
  overflow: hidden;
}

/* Digital scan-line texture */
.robot-face > .robot-eye,
.robot-face > .robot-mouth {
  z-index: 4;
}

.robot-face::marker {
  display: none;
}

/* Expressive eyes */
.robot-eye {
  position: absolute;
  top: 22px;
  width: 26px;
  height: 30px;
  border-radius: 50%;
  background:
    radial-gradient(
      circle at 35% 28%,
      #ffffff 0 9%,
      #d4fbff 10% 22%,
      #5ce1ef 23% 60%,
      #20b8d8 61% 100%
    );
  box-shadow:
    0 0 7px rgba(88,225,240,.88),
    0 0 17px rgba(54,197,226,.42);
  transform-origin: center;
  animation:
    psBlink 4.6s ease-in-out infinite,
    psEyeBreathe 3.2s ease-in-out infinite;
}

/* Existing .left / .right classes from app.py */
.robot-eye.left {
  left: 16px;
}

.robot-eye.right {
  right: 16px;
  animation-delay: .08s, .25s;
}

/* Eye shine */
.robot-eye::before {
  content: "";
  position: absolute;
  left: 5px;
  top: 5px;
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: #ffffff;
  box-shadow: 0 0 4px rgba(255,255,255,.9);
}

/* Digital pupils */
.robot-eye::after {
  content: "";
  position: absolute;
  left: 50%;
  top: 52%;
  width: 9px;
  height: 13px;
  transform: translate(-50%, -50%);
  border-radius: 50%;
  background: #06111d;
  animation: psPupilLook 7s ease-in-out infinite;
}

/* Smile */
.robot-mouth {
  position: absolute;
  left: 50%;
  bottom: 7px;
  width: 31px;
  height: 14px;
  transform: translateX(-50%);
  border-bottom: 4px solid #5bdfef;
  border-radius: 0 0 22px 22px;
  background: transparent;
  box-shadow:
    0 0 7px rgba(79,217,237,.42);
  animation: psSmile 5.8s ease-in-out infinite;
}

/* Lower chest / neck module */
.robot-base {
  position: absolute;
  left: 50%;
  bottom: 14px;
  width: 58px;
  height: 21px;
  transform: translateX(-50%);
  border-radius: 12px 12px 18px 18px;
  background:
    linear-gradient(
      180deg,
      #dcecfb,
      #b7d1e9
    );
  border: 1px solid rgba(115,156,197,.35);
  box-shadow:
    0 8px 16px rgba(38,92,148,.13),
    inset 0 2px 4px rgba(255,255,255,.9);
}

/* Chest energy/core detail */
.robot-base::before {
  content: "";
  position: absolute;
  left: 50%;
  top: 5px;
  width: 11px;
  height: 11px;
  transform: translateX(-50%);
  border-radius: 50%;
  background:
    radial-gradient(
      circle,
      #ffffff 0 18%,
      #5ce0f0 19% 52%,
      #278dde 53% 100%
    );
  box-shadow:
    0 0 8px rgba(77,214,236,.65);
  animation: psCorePulse 2.5s ease-in-out infinite;
}

/* Decorative side light on the chest */
.robot-base::after {
  content: "";
  position: absolute;
  left: 8px;
  right: 8px;
  bottom: 4px;
  height: 2px;
  border-radius: 99px;
  background: linear-gradient(
    90deg,
    transparent,
    #70c6f3,
    transparent
  );
  opacity: .65;
}

/* ================================================================
   ROBOT ANIMATIONS
   ================================================================ */

@keyframes psRobotFloat {
  0%, 100% {
    transform: translateY(0);
  }

  50% {
    transform: translateY(-5px);
  }
}

/* Natural eye blink */
@keyframes psBlink {
  0%, 43%, 48%, 100% {
    transform: scaleY(1);
  }

  45%, 46.5% {
    transform: scaleY(.08);
  }
}

/* Gentle eye breathing */
@keyframes psEyeBreathe {
  0%, 100% {
    filter: brightness(1);
  }

  50% {
    filter: brightness(1.08);
  }
}

/* Pupils subtly look around */
@keyframes psPupilLook {
  0%, 17% {
    transform: translate(-50%, -50%);
  }

  25% {
    transform: translate(-15%, -50%);
  }

  37% {
    transform: translate(-85%, -50%);
  }

  50%, 68% {
    transform: translate(-50%, -50%);
  }

  76% {
    transform: translate(-28%, -50%);
  }

  88%, 100% {
    transform: translate(-50%, -50%);
  }
}

@keyframes psSmile {
  0%, 100% {
    transform: translateX(-50%) scaleX(1);
  }

  50% {
    transform: translateX(-50%) scaleX(1.10);
  }
}

@keyframes psAntennaPulse {
  0%, 100% {
    transform: translateX(-50%) scale(1);
    opacity: .82;
  }

  50% {
    transform: translateX(-50%) scale(1.25);
    opacity: 1;
  }
}

@keyframes psCorePulse {
  0%, 100% {
    transform: translateX(-50%) scale(1);
    opacity: .82;
  }

  50% {
    transform: translateX(-50%) scale(1.12);
    opacity: 1;
  }
}

/* ============================== STATS ============================== */
.stats { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:9px; margin-bottom:12px; }
.stat { min-height:69px; padding:10px 12px; border:1px solid var(--border); border-radius:15px; background:var(--surface); box-shadow:var(--shadow); }
.stat .ico { font-size:16px; line-height:1; }
.stat span { display:block; margin-top:4px; color:var(--muted); font-size:9px; line-height:1.2; letter-spacing:.065em; text-transform:uppercase; }
.stat strong { display:block; margin-top:2px; color:var(--text); font-size:22px; line-height:1; font-weight:900; }

/* ============================== SECTION HEADINGS ============================== */
.sec { display:flex; align-items:flex-end; justify-content:space-between; gap:12px; margin:5px 0 9px; }
.sec h2 { margin:0; color:var(--text); font-size:19px; line-height:1.15; font-weight:850; }
.sec p { margin:4px 0 0; color:var(--muted); font-size:11.5px; line-height:1.4; }
.badge { padding:5px 9px; border:1px solid var(--border); border-radius:999px; background:var(--accent-soft); color:var(--accent); font-size:9.5px; font-weight:800; white-space:nowrap; }

/* ============================== LEARNING CARD ============================== */
.lesson-card {
  margin: 8px 0 8px;
  padding: 0 0 2px;
  border-bottom: 1px solid var(--border);
}
.lesson-head { display:flex; align-items:flex-start; justify-content:space-between; gap:14px; }
.lesson-head-main { min-width:0; }
.lesson-kicker { color:var(--muted); font-size:10px; font-weight:800; letter-spacing:.06em; text-transform:uppercase; }
.lesson-head h3 { margin:5px 0 7px; color:var(--text); font-size:clamp(18px,2vw,23px); line-height:1.22; font-weight:880; letter-spacing:-.02em; }
.lesson-tags { display:flex; flex-wrap:wrap; justify-content:flex-end; gap:5px; }
.tag { display:inline-flex; align-items:center; min-height:23px; padding:4px 8px; border-radius:999px; color:#fff !important; font-size:9.5px; line-height:1; font-weight:800; }
.tag-accent { background:var(--accent) !important; }
.level-beginner { background:#239a67 !important; }
.level-intermediate { background:#c77b08 !important; }
.level-advanced { background:#d14c58 !important; }
.lesson-heading { margin:14px 0 6px; color:var(--text); font-size:12px; line-height:1.2; font-weight:850; }
.lesson-section { box-sizing:border-box; margin:8px 0; padding:11px 13px; border:1px solid var(--border); border-left:4px solid var(--accent); border-radius:12px; background:var(--surface-alt); color:var(--text); font-size:12px; line-height:1.55; }
.lesson-section p:last-child, .lesson-section ul:last-child { margin-bottom:0; }
.section-simple { border-left-color:var(--info); background:var(--info-soft); }
.section-real { border-left-color:var(--success); background:var(--success-soft); }
.section-lab { border-left-color:var(--warning); background:var(--warning-soft); }
.section-outcomes { border-left-color:var(--accent); background:var(--accent-soft); }
.section-fun { border-left-color:var(--warning); background:var(--warning-soft); }
.section-label { margin-bottom:5px; color:var(--text); font-size:10px; font-weight:850; letter-spacing:.06em; text-transform:uppercase; }
.section-outcomes ul { margin:5px 0 0; padding-left:19px; }
.section-outcomes li { margin:3px 0; }
.keyword-row { display:flex; flex-wrap:wrap; gap:5px; margin:9px 0 2px; }
.keyword-chip { display:inline-flex; padding:4px 7px; border:1px solid var(--border); border-radius:999px; background:var(--surface-alt); color:var(--muted); font-size:9px; font-weight:700; }
.continue-title { margin:13px 0 6px; color:var(--text); font-size:11px; font-weight:850; letter-spacing:.02em; }
.match-note { margin:7px 0 9px; padding:8px 10px; border:1px solid color-mix(in srgb, var(--accent) 28%, var(--border)); border-radius:10px; background:var(--accent-soft); color:var(--accent); font-size:10.5px; line-height:1.45; }

/* ============================== GENERIC CALLOUTS/TILES ============================== */
.callout { margin:8px 0; padding:10px 12px; border:1px solid var(--border); border-left:4px solid var(--accent); border-radius:12px; background:var(--surface-alt); color:var(--text); font-size:11.5px; line-height:1.5; }
.callout b { display:block; margin-bottom:3px; color:var(--text); font-size:10px; letter-spacing:.05em; text-transform:uppercase; }
.callout.mint { border-left-color:var(--success); background:var(--success-soft); }
.callout.amber { border-left-color:var(--warning); background:var(--warning-soft); }
.callout.sky { border-left-color:var(--info); background:var(--info-soft); }
.tile { height:100%; box-sizing:border-box; margin-bottom:10px; padding:14px; border:1px solid var(--border); border-radius:16px; background:var(--surface); box-shadow:var(--shadow); }
.track-top { display:flex; align-items:center; justify-content:space-between; gap:8px; }
.tile .ico { font-size:22px; line-height:1; }
.tile h4 { margin:7px 0 4px; color:var(--text); font-size:15px; line-height:1.2; font-weight:850; }
.tile p { margin:0; color:var(--muted); font-size:11px; line-height:1.5; }
.track-count { color:var(--muted); font-size:9.5px; font-weight:800; }
.track-progress { margin-top:7px !important; }
.tile .bar { height:6px; margin-top:11px; border-radius:999px; background:var(--accent-soft-strong); overflow:hidden; }
.tile .bar i { display:block; height:100%; border-radius:inherit; background:var(--accent); }
.empty-state { margin:12px 0; padding:22px; border:1px dashed var(--border-strong); border-radius:15px; background:var(--surface-alt); color:var(--muted); text-align:center; font-size:12px; line-height:1.5; }

/* ============================== LIBRARY ============================== */
.library-row { display:flex; align-items:center; min-width:0; margin:6px 0; padding:10px 12px; border:1px solid var(--border); border-radius:13px; background:var(--surface); box-shadow:0 4px 14px rgba(18,45,80,.035); }
.library-title { color:var(--text); font-size:12.5px; line-height:1.35; font-weight:800; }
.library-meta { margin-top:3px; color:var(--muted); font-size:9.5px; line-height:1.3; }
.library-score { margin-left:6px; color:var(--accent); font-weight:850; }
.library-summary { margin-top:4px; color:var(--muted); font-size:10.5px; line-height:1.45; }

/* ============================== QUIZ/DASHBOARD ============================== */
.quiz-q { margin:3px 0 12px; color:var(--text); font-size:18px; line-height:1.3; font-weight:850; }
.score { display:inline-flex; align-items:baseline; gap:6px; color:var(--accent); font-size:34px; line-height:1; font-weight:900; letter-spacing:-.03em; }
.score small { color:var(--muted); font-size:12px; font-weight:700; }
.barrow { display:grid; grid-template-columns:minmax(95px,155px) minmax(0,1fr) 32px; align-items:center; gap:10px; margin:8px 0; }
.barlabel { min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; color:var(--text); font-size:11px; font-weight:750; }
.bartrack { height:9px; border-radius:999px; background:var(--accent-soft-strong); overflow:hidden; }
.barfill { display:block; height:100%; border-radius:inherit; background:var(--accent); }
.barvalue { color:var(--muted); font-size:11px; font-weight:800; text-align:right; }
.studio-heading { margin:15px 0 8px; padding-bottom:5px; border-bottom:1px solid var(--border); color:var(--accent); font-size:10px; font-weight:900; letter-spacing:.08em; text-transform:uppercase; }
.footer { margin-top:15px; padding:11px 15px; border:1px solid var(--border); border-radius:14px; background:var(--surface); color:var(--muted); font-size:10.5px; line-height:1.4; text-align:center; }
.footer b { color:var(--text); }

/* ============================== NATIVE STREAMLIT CONTROLS ============================== */
.stButton > button, .stDownloadButton > button,
button[data-testid="baseButton-secondary"], button[data-testid="baseButton-primary"] {
  min-height:41px;
  box-sizing:border-box;
  border-radius:11px !important;
  font-size:12px !important;
  font-weight:740 !important;
  transition:background .15s ease, border-color .15s ease, color .15s ease, transform .15s ease;
}
.stButton > button, .stDownloadButton > button, button[data-testid="baseButton-secondary"] {
  border:1px solid var(--border) !important;
  background:var(--surface-strong) !important;
  color:var(--text) !important;
  box-shadow:none !important;
}
.stButton > button:hover, .stDownloadButton > button:hover, button[data-testid="baseButton-secondary"]:hover {
  border-color:var(--accent) !important;
  background:var(--accent-soft) !important;
  color:var(--text) !important;
  transform:translateY(-1px);
}
.stButton > button[kind="primary"], button[data-testid="baseButton-primary"] { background:var(--accent) !important; border-color:var(--accent) !important; color:#fff !important; }
.stButton > button[kind="primary"]:hover, button[data-testid="baseButton-primary"]:hover { background:var(--accent-hover) !important; color:#fff !important; }

input, textarea, div[data-baseweb="input"] input, div[data-baseweb="textarea"] textarea {
  color:var(--input-text) !important;
  background:var(--input) !important;
  -webkit-text-fill-color:var(--input-text) !important;
}
input::placeholder, textarea::placeholder { color:var(--muted) !important; opacity:1 !important; }
div[data-baseweb="input"] > div, div[data-baseweb="textarea"] > div {
  background:var(--input) !important; border-color:var(--border) !important; box-shadow:none !important;
}
div[data-baseweb="input"]:focus-within > div, div[data-baseweb="textarea"]:focus-within > div { border-color:var(--accent) !important; box-shadow:0 0 0 1px var(--accent) !important; }

[data-testid="stTextInput"] label, [data-testid="stTextArea"] label,
[data-testid="stSelectbox"] label, [data-testid="stRadio"] > label,
[data-testid="stNumberInput"] label, [data-testid="stFileUploader"] label {
  color:var(--text) !important; font-weight:700 !important;
}

div[data-baseweb="select"] > div { min-height:41px; background:var(--input) !important; border-color:var(--border) !important; color:var(--input-text) !important; box-shadow:none !important; }
div[data-baseweb="select"] * { color:var(--input-text) !important; }
div[data-baseweb="select"] > div:focus-within { border-color:var(--accent) !important; box-shadow:0 0 0 1px var(--accent) !important; }
div[data-baseweb="popover"] [role="option"], div[data-baseweb="popover"] [role="listbox"] { color:var(--input-text) !important; background:var(--surface-strong) !important; }
div[data-baseweb="popover"] [role="option"]:hover, div[data-baseweb="popover"] [role="option"][aria-selected="true"] { background:var(--accent-soft) !important; color:var(--text) !important; }

[data-testid="stRadio"] label, [data-testid="stCheckbox"] label,
[data-testid="stCheckbox"] label span, [data-testid="stToggle"] label,
[data-testid="stToggle"] label span { color:var(--text) !important; }
[data-testid="stRadio"] [role="radio"] { border-color:var(--border-strong) !important; }

.stTabs [data-baseweb="tab-list"] { gap:4px; border-bottom:1px solid var(--border) !important; }
.stTabs [data-baseweb="tab"] { min-height:36px; padding:6px 10px !important; border-radius:9px 9px 0 0; color:var(--muted) !important; font-size:11.5px !important; font-weight:750 !important; }
.stTabs [data-baseweb="tab"] p, .stTabs [data-baseweb="tab"] span { color:inherit !important; }
.stTabs [aria-selected="true"] { color:var(--accent) !important; box-shadow:inset 0 -2px 0 var(--accent); }

details, [data-testid="stExpander"] { border-color:var(--border) !important; background:var(--surface) !important; border-radius:12px !important; }
[data-testid="stExpander"] summary, [data-testid="stExpander"] summary * { color:var(--text) !important; }

div[data-testid="stAlert"], [role="alert"] { border-radius:12px !important; color:var(--text) !important; }
div[data-testid="stAlert"] p, [role="alert"] p { color:inherit !important; }

section[data-testid="stFileUploaderDropzone"] { background:var(--surface-alt) !important; border:1px dashed var(--border-strong) !important; border-radius:13px !important; }
section[data-testid="stFileUploaderDropzone"] * { color:var(--text) !important; }

div[data-testid="stProgressBar"] > div { background:var(--accent-soft-strong) !important; border-radius:99px !important; }
div[data-testid="stProgressBar"] > div > div { background:var(--accent) !important; }

div[data-testid="stCodeBlock"] pre, pre { color:var(--code-text) !important; background:var(--code-bg) !important; border:1px solid var(--border) !important; border-radius:12px !important; }

/* ============================== CHAT ============================== */
div[data-testid="stChatMessage"] { margin:7px 0; padding:11px 14px; border:1px solid var(--border); border-radius:15px; background:var(--surface); color:var(--text); }
div[data-testid="stChatMessage"] p, div[data-testid="stChatMessage"] span { color:inherit; }
[data-testid="stBottomBlockContainer"] {
  background: var(--bg) !important;
  background-image: linear-gradient(180deg, transparent 0%, var(--bg) 18%) !important;
}
[data-testid="stBottomBlockContainer"] > div { background: transparent !important; }
div[data-testid="stChatInput"] { left:auto !important; right:0 !important; bottom:10px !important; z-index:80 !important; padding:0 16px !important; }
div[data-testid="stChatInput"] > div { width:min(900px,100%) !important; margin:0 auto !important; min-height:54px !important; border:1px solid var(--border-strong) !important; border-radius:17px !important; background:var(--surface-strong) !important; box-shadow:var(--shadow-strong) !important; }
div[data-testid="stChatInput"] textarea { min-height:21px !important; color:var(--input-text) !important; background:transparent !important; -webkit-text-fill-color:var(--input-text) !important; font-size:13.5px !important; }
div[data-testid="stChatInput"] textarea::placeholder { color:var(--muted) !important; opacity:1 !important; }
div[data-testid="stChatInput"] button { color:var(--accent) !important; }

/* ============================== MOTION ACCESSIBILITY ============================== */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { scroll-behavior:auto !important; animation-duration:.001ms !important; animation-iteration-count:1 !important; transition-duration:.001ms !important; }
}

/* ============================== RESPONSIVE ============================== */
@media (max-width: 1080px) {
  .stats { grid-template-columns:repeat(2,minmax(0,1fr)); }
  .masthead { grid-template-columns:minmax(145px,205px) minmax(0,1fr) auto !important; }
  .school-logo-main { width:min(100%,195px) !important; }
}

@media (max-width: 820px) {
  [data-testid="stAppViewContainer"] .main .block-container { padding-left:1rem !important; padding-right:1rem !important; }
  .masthead { grid-template-columns:125px minmax(0,1fr) !important; min-height:65px !important; padding:8px 10px 8px 13px !important; }
  .school-logo-main { width:115px !important; }
  .mast-tag { display:none !important; }
  .mast-kicker { font-size:8.5px !important; }
  .mast-sub { font-size:10px !important; }
  .hero-grid { grid-template-columns:1fr; }
  .robot-wrap { display:none; }
  .hero { padding:18px !important; }
  .lesson-head { flex-direction:column; }
  .lesson-tags { justify-content:flex-start; }
}

@media (max-width: 600px) {
  .stats { grid-template-columns:1fr 1fr; gap:7px; }
  .stat { min-height:62px; padding:9px 10px; }
  .stat strong { font-size:20px; }
  .masthead { grid-template-columns:100px minmax(0,1fr) !important; min-height:57px !important; }
  .school-logo-main { width:92px !important; }
  .mast-kicker { display:none !important; }
  .mast-sub { font-size:9px !important; line-height:1.3 !important; }
  .hero { padding:14px !important; }
  .hero h1 { font-size:28px !important; }
  .hero p { font-size:12px !important; }
  .pill { font-size:9.5px; padding:5px 8px; }
  .library-summary { display:none; }
  .barrow { grid-template-columns:minmax(82px,110px) minmax(0,1fr) 30px; gap:7px; }
  div[data-testid="stChatInput"] { padding:0 8px !important; bottom:7px !important; }
}

@media (min-width: 900px) and (max-height: 790px) {
  [data-testid="stAppViewContainer"] .main .block-container { padding-top:.25rem !important; padding-bottom:7.2rem !important; }
  .masthead { min-height:67px !important; margin-bottom:8px !important; padding:7px 12px 7px 15px !important; }
  .school-logo-main { width:166px !important; }
  .masthead { grid-template-columns:178px minmax(0,1fr) auto !important; }
  .mast-kicker { font-size:8px !important; margin-bottom:3px !important; }
  .mast-sub { font-size:10px !important; }
  .mast-tag { font-size:9px !important; padding:6px 8px !important; }
  .hero { padding:16px 18px !important; margin-bottom:8px; }
  .hero h1 { font-size:clamp(28px,3vw,38px) !important; margin:7px 0 6px !important; }
  .hero p { font-size:11.8px !important; line-height:1.42 !important; }
  .pill-row { margin-top:10px !important; }
  .pill { font-size:9px !important; padding:5px 8px; }
  .robot-wrap { min-height:112px; }
  .robot { width:118px; height:118px; }
  .robot-face { inset:19px 14px 36px; }
  .robot-eye { top:18px; width:22px; height:25px; }
  .robot-eye.left { left:14px; }
  .robot-eye.right { right:14px; }
  .robot-mouth { width:27px; height:12px; bottom:6px; }
  .robot-base { width:49px; height:18px; bottom:11px; }
  .stats { margin-bottom:8px; }
  .stat { min-height:54px; padding:8px 9px; }
  .stat strong { font-size:18px; }
  .sec { margin:4px 0 7px; }
  .sec h2 { font-size:17px; }
  .sec p { font-size:10px; }
}

@media (min-width: 900px) and (max-height: 735px) {
  [data-testid="stAppViewContainer"] .main .block-container { padding-bottom:6.9rem !important; }
  .masthead { grid-template-columns:150px minmax(0,1fr) auto !important; min-height:58px !important; }
  .school-logo-main { width:138px !important; }
  .hero { padding:12px 15px !important; }
  .hero h1 { font-size:clamp(25px,2.8vw,33px) !important; }
  .hero p { font-size:10.8px !important; }
  .robot { width:102px; height:102px; }
  .robot-face { inset:16px 12px 31px; }
  .robot-eye { top:15px; width:19px; height:22px; }
  .robot-eye.left { left:11px; }
  .robot-eye.right { right:11px; }
  .robot-mouth { width:23px; height:10px; }
  .robot-base { width:44px; height:16px; bottom:9px; }
  .stat { min-height:50px; padding:7px 8px; }
}
</style>
""")


def build_css(dark_mode: bool) -> str:
    """Return the complete local CSS for the requested theme."""
    return _CSS.substitute(DARK if dark_mode else LIGHT)
