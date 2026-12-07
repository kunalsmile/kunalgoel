import json
from datetime import date, datetime
from html import escape
from pathlib import Path

import streamlit as st
from dateutil.relativedelta import relativedelta

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESUME_PATH = BASE_DIR / "KunalGoelResume.docx"

PHOTO_URL = "https://raw.githubusercontent.com/kunalsmile/kunalgoel/0b29e507525a196591f275232c54a7113043993b/resume_image.png"
CAREER_START = date(2007, 2, 1)

EMAIL = "kunalsmile@gmail.com"
PHONE = "+919986010491"
LINKEDIN = "https://www.linkedin.com/in/goelkunal/"
GITHUB = "https://github.com/kunalsmile"

ABOUT_ME = (
    "Engineering Manager with enriched experience in developing enterprise applications and motivating "
    "individuals. Experience in frontend and backend technologies - AWS Services, Core Java, .NET, Postgres, "
    "MSSQL, NodeJS. Core strength in improving customer satisfaction through high quality software. Always "
    "looking to expand skill set and searching for new learning opportunities. Built different metrics to look "
    "for opportunities to improve."
)

SIDEBAR_BIO = (
    "A seasoned Software Development Manager with over {years} years of experience in high-quality enterprise "
    "application development and management. Specialized in ecommerce platform technologies, with a proven track "
    "record of leading and mentoring high-performing teams. Committed to delivering exceptional results and "
    "elevating engineering projects to new heights of success."
)

PAGE_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
  --accent: #0d9488;
  --accent-soft: rgba(13, 148, 136, 0.14);
  --muted: rgba(120, 120, 130, 1);
  --line: rgba(128, 128, 140, 0.22);
  --card: rgba(128, 128, 140, 0.06);
}
@media (prefers-color-scheme: dark) {
  :root { --accent: #5eead4; --accent-soft: rgba(94, 234, 212, 0.14); --muted: rgba(180, 180, 190, 1); }
}

html, body, .stApp { font-family: "Inter", "Segoe UI", system-ui, -apple-system, sans-serif; }
.block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1100px; }
footer { visibility: hidden; }
h1, h2, h3 { letter-spacing: -0.01em; }

/* Hero */
.hero {
  position: relative; overflow: hidden; border-radius: 22px; padding: 2.4rem 2.6rem; margin-bottom: 1.25rem;
  background: linear-gradient(135deg, #0b3b4a 0%, #0f766e 55%, #14b8a6 100%);
  color: #fff; box-shadow: 0 14px 40px rgba(15, 118, 110, 0.28);
}
.hero::after {
  content: ""; position: absolute; right: -90px; top: -110px; width: 320px; height: 320px;
  border-radius: 50%; background: rgba(255, 255, 255, 0.08);
}
.hero .eyebrow {
  text-transform: uppercase; letter-spacing: 0.16em; font-size: 0.74rem; font-weight: 700; opacity: 0.85;
}
.hero h1 { color: #fff !important; font-size: 2.8rem; font-weight: 800; margin: 0.4rem 0 0.2rem; line-height: 1.1; }
.hero .tagline { font-size: 1.12rem; opacity: 0.93; margin: 0 0 0.4rem; }
.hero .location { font-size: 0.95rem; opacity: 0.8; margin: 0 0 1.2rem; }
.chip-link {
  display: inline-flex; align-items: center; gap: 0.35rem; padding: 0.42rem 0.9rem; margin: 0.2rem 0.35rem 0.2rem 0;
  border-radius: 999px; background: rgba(255, 255, 255, 0.14); border: 1px solid rgba(255, 255, 255, 0.3);
  color: #fff !important; text-decoration: none !important; font-size: 0.9rem; font-weight: 500;
  transition: background 0.2s ease;
}
.chip-link:hover { background: rgba(255, 255, 255, 0.26); }

/* Stats */
.stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; margin-bottom: 0.5rem; }
.stat { padding: 1.1rem 1.3rem; border-radius: 16px; border: 1px solid var(--line); background: var(--card); }
.stat .num { font-size: 2rem; font-weight: 800; color: var(--accent); line-height: 1.1; }
.stat .label { font-size: 0.88rem; color: var(--muted); margin-top: 0.2rem; }

/* Section headers */
.section-head { display: flex; align-items: center; gap: 0.8rem; margin: 2.2rem 0 0.9rem; }
.section-head h2 { margin: 0; font-size: 1.5rem; font-weight: 750; }
.section-head p { margin: 0.1rem 0 0; color: var(--muted); font-size: 0.92rem; }
.section-icon {
  width: 42px; height: 42px; border-radius: 12px; display: grid; place-items: center;
  background: var(--accent-soft); font-size: 1.25rem; flex-shrink: 0;
}
.sub-head { font-size: 1rem; font-weight: 650; margin: 1rem 0 0.6rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.08em; }

/* Cards */
.card { padding: 1.4rem 1.6rem; border-radius: 16px; border: 1px solid var(--line); background: var(--card); line-height: 1.7; }
.card p { margin: 0; font-size: 1.02rem; }
.card ul { margin: 0; padding-left: 1.1rem; }
.card li { margin-bottom: 0.45rem; }
.card li::marker { color: var(--accent); }

/* Skills */
.skill-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(140px, 1fr)); gap: 0.8rem; }
.skill-card {
  border: 1px solid var(--line); border-radius: 14px; padding: 1rem 0.7rem 0.9rem; text-align: center;
  background: var(--card); transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.skill-card:hover { transform: translateY(-3px); box-shadow: 0 8px 22px rgba(0, 0, 0, 0.1); }
.skill-card img { height: 44px; max-width: 100%; object-fit: contain; margin-bottom: 0.55rem; }
.skill-name { font-weight: 600; font-size: 0.9rem; margin-bottom: 0.5rem; }
.dots { white-space: nowrap; }
.dot { display: inline-block; width: 8px; height: 8px; border-radius: 50%; background: var(--line); margin: 0 2px; }
.dot.on { background: var(--accent); }

.chip {
  display: inline-block; padding: 0.42rem 0.95rem; margin: 0.2rem; border-radius: 999px;
  background: var(--accent-soft); border: 1px solid rgba(13, 148, 136, 0.35); font-weight: 600; font-size: 0.9rem;
}

/* Timeline (reverse chronological) */
.tl { position: relative; padding-left: 1.6rem; margin-top: 0.5rem; }
.tl::before {
  content: ""; position: absolute; left: 0.375rem; top: 0.6rem; bottom: 0.6rem; width: 2px; background: var(--line);
}
.tl-item { position: relative; margin-bottom: 1rem; }
.tl-dot {
  position: absolute; left: -1.6rem; top: 1.2rem; width: 12px; height: 12px; border-radius: 50%;
  background: var(--accent); box-shadow: 0 0 0 4px var(--card);
}
.tl-card { padding: 1rem 1.25rem; border-radius: 14px; border: 1px solid var(--line); background: var(--card); }
.tl-date { font-size: 0.78rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; color: var(--accent); }
.tl-title { font-size: 1.08rem; font-weight: 700; margin: 0.3rem 0 0.4rem; line-height: 1.35; }
.tl-body { font-size: 0.95rem; line-height: 1.6; }
.tl-body p { margin: 0.3rem 0; }
.tl-media { width: 120px !important; max-width: 40% !important; height: auto; margin-top: 0.6rem; border-radius: 8px; }

/* Sidebar */
.side-name { font-size: 1.25rem; font-weight: 750; margin: 0.6rem 0 0; }
.side-role { color: var(--muted); font-size: 0.9rem; margin: 0.1rem 0 0.8rem; }
[data-testid="stSidebar"] img { border-radius: 14px; }

@media (max-width: 720px) {
  .hero { padding: 1.5rem 1.4rem; }
  .hero h1 { font-size: 2.1rem; }
  .stats { grid-template-columns: 1fr; }
  .card { padding: 1.1rem 1.15rem; }
}
</style>
"""


@st.cache_data
def load_json(name):
    with open(DATA_DIR / name, "r", encoding="utf-8") as f:
        return json.load(f)


@st.cache_data
def load_html(name):
    with open(DATA_DIR / name, "r", encoding="utf-8") as f:
        return f.read()


@st.cache_data
def load_resume_bytes():
    with open(RESUME_PATH, "rb") as f:
        return f.read()


def years_of_experience(today):
    difference = relativedelta(today, CAREER_START)
    years = difference.years
    if difference.months >= 10:
        years += 1
    return years


def section(title, icon, subtitle=""):
    sub = f"<p>{escape(subtitle)}</p>" if subtitle else ""
    st.markdown(
        f'<div class="section-head"><div class="section-icon">{icon}</div>'
        f"<div><h2>{escape(title)}</h2>{sub}</div></div>",
        unsafe_allow_html=True,
    )


def skill_card(item):
    level = int(item.get("level", 0))
    dots = "".join(f'<span class="dot{" on" if i < level else ""}"></span>' for i in range(5))
    return (
        f'<div class="skill-card">'
        f'<img src="{escape(item["imageUrl"])}" alt="{escape(item["skill"])} logo" loading="lazy"/>'
        f'<div class="skill-name">{escape(item["skill"])}</div>'
        f'<div class="dots" title="Proficiency {level} of 5">{dots}</div>'
        f"</div>"
    )


def render_hero(years, roles, tech_count):
    chips = [
        (f"mailto:{EMAIL}", "✉ Email"),
        (f"tel:{PHONE}", "☎ Call"),
        (LINKEDIN, "in LinkedIn"),
        (GITHUB, "⌂ GitHub"),
    ]
    chips_html = "".join(f'<a class="chip-link" href="{h}" target="_blank">{t}</a>' for h, t in chips)
    st.markdown(
        '<div class="hero">'
        '<div class="eyebrow">Resume &amp; Portfolio</div>'
        '<h1>Kunal Goel</h1>'
        '<p class="tagline">Software Development Manager · Enterprise Applications · Ecommerce Platforms</p>'
        '<p class="location">Bangalore, Karnataka, India</p>'
        f'<div>{chips_html}</div>'
        "</div>"
        '<div class="stats">'
        f'<div class="stat"><div class="num">{years}+</div><div class="label">Years of experience</div></div>'
        f'<div class="stat"><div class="num">{roles}</div><div class="label">Roles held</div></div>'
        f'<div class="stat"><div class="num">{tech_count}</div><div class="label">Technologies &amp; tools</div></div>'
        "</div>",
        unsafe_allow_html=True,
    )


def render_about():
    section("About me", "👤")
    st.markdown(f'<div class="card"><p>{escape(ABOUT_ME)}</p></div>', unsafe_allow_html=True)


def render_highlights():
    section("Key Highlights", "⭐", "Impact across product, people and engineering")
    st.markdown(f'<div class="card">{load_html("highlights.html")}</div>', unsafe_allow_html=True)


def render_skills(skills):
    section("Skills", "⚒️", "Proficiency shown on a 5-dot scale")
    st.markdown('<div class="sub-head">Languages &amp; Platforms</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="skill-grid">' + "".join(skill_card(s) for s in skills["languages"]) + "</div>",
        unsafe_allow_html=True,
    )
    st.markdown('<div class="sub-head">Tools</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="skill-grid">' + "".join(skill_card(t) for t in skills["tools"]) + "</div>",
        unsafe_allow_html=True,
    )
    st.markdown('<div class="sub-head">Methodologies</div>', unsafe_allow_html=True)
    chips = "".join(f'<span class="chip">{escape(m["skill"])}</span>' for m in skills["methodologies"])
    st.markdown(f"<div>{chips}</div>", unsafe_allow_html=True)


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def format_month_year(part):
    year, month = int(part["year"]), int(part.get("month") or 0)
    if 1 <= month <= 12:
        return f"{MONTHS[month - 1]} {year}"
    return str(year)


def timeline_item(event):
    start = event["start_date"]
    end = event.get("end_date", {})
    end_label = "Present" if int(end.get("year") or 0) == 0 else format_month_year(end)
    text = event.get("text", {})
    media = event.get("media", {})
    media_html = ""
    if media.get("url"):
        media_html = (
            f'<img class="tl-media" src="{escape(media["url"])}" '
            f'alt="{escape(media.get("caption", ""))}" loading="lazy"/>'
        )
    return (
        '<div class="tl-item"><div class="tl-dot"></div><div class="tl-card">'
        f'<div class="tl-date">{format_month_year(start)} – {end_label}</div>'
        f'<div class="tl-title">{text.get("headline", "")}</div>'
        f'<div class="tl-body">{text.get("text", "")}</div>'
        f"{media_html}</div></div>"
    )


def render_timeline(title, icon, data):
    section(title, icon, "Most recent first")
    events = sorted(
        data["events"],
        key=lambda e: (int(e["start_date"]["year"]), int(e["start_date"].get("month") or 0)),
        reverse=True,
    )
    st.markdown(
        '<div class="tl">' + "".join(timeline_item(e) for e in events) + "</div>",
        unsafe_allow_html=True,
    )


def render_professional_timeline(today):
    render_timeline("Professional Timeline", "💼", load_json("professional_timeline.json"))


def render_educational_timeline():
    render_timeline("Educational Timeline", "🎓", load_json("educational_timeline.json"))


def render_sidebar(years):
    with st.sidebar:
        st.image(PHOTO_URL, use_container_width=True)
        st.markdown(
            '<div class="side-name">Kunal Goel</div>'
            '<div class="side-role">Software Development Manager</div>',
            unsafe_allow_html=True,
        )
        st.write(SIDEBAR_BIO.format(years=years))
        st.markdown(
            f"- :material/mail: [{EMAIL}](mailto:{EMAIL})\n"
            f"- :material/call: {PHONE}\n"
            f"- :material/work: [LinkedIn]({LINKEDIN})\n"
            f"- :material/code: [GitHub]({GITHUB})"
        )
        st.download_button(
            label="Download resume (.docx)",
            data=load_resume_bytes(),
            file_name="KunalGoel.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            icon=":material/download:",
            use_container_width=True,
            type="primary",
        )


def main():
    st.set_page_config(
        page_title="Kunal Goel | Software Development Manager",
        page_icon=PHOTO_URL,
        layout="wide",
        initial_sidebar_state="auto",  # expanded on desktop, collapsed on phones
    )
    st.markdown(PAGE_CSS, unsafe_allow_html=True)

    today = datetime.today()
    years = years_of_experience(today)
    skills = load_json("skills.json")
    roles = len(load_json("professional_timeline.json")["events"])
    tech_count = len(skills["languages"]) + len(skills["tools"])

    render_sidebar(years)
    render_hero(years, roles, tech_count)
    render_about()
    render_highlights()
    render_skills(skills)
    render_professional_timeline(today)
    render_educational_timeline()

    st.markdown(
        '<p style="text-align:center;color:var(--muted);font-size:0.85rem;margin-top:2.5rem;">'
        "© Kunal Goel · Built with Streamlit</p>",
        unsafe_allow_html=True,
    )


main()
