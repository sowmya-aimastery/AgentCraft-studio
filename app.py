"""
AI Agents for Business - Landing Page (Streamlit)

Run locally:   pip install -r requirements.txt
               streamlit run app.py
"""
import base64
import html as html_lib
from pathlib import Path

import requests
import streamlit as st

# =====================================================================
#  EDIT THESE: your brand and contact details
# =====================================================================
BRAND = "AgentCraft Studio"
TAGLINE = "AI agents that work for your business, 24/7"
OWNER = "Sowmya"
EMAIL = "hello@yourdomain.com"
PHONE = "+91 90000 00000"   # leave "" to hide it
WHATSAPP_LINK = ""   # optional, e.g. "https://wa.me/919000000000". Leave "" to hide it
LINKEDIN_LINK = "https://www.linkedin.com/"   # leave "" to hide it
LOCATION = "Hyderabad, India · Working with clients online"

# n8n webhook (Production URL). Set it in .streamlit/secrets.toml locally and in
# Streamlit Cloud > App settings > Secrets. Without it the form runs in demo mode.
def get_webhook_url() -> str:
    try:
        return st.secrets.get("N8N_WEBHOOK_URL", "")
    except Exception:  # no secrets file at all
        return ""


BASE_DIR = Path(__file__).parent
IMG_DIR = BASE_DIR / "images"

# =====================================================================
#  CONTENT
# =====================================================================
HOW_IT_WORKS = [
    ("👂", "Listens", "Reads messages, emails, forms and orders from your customers."),
    ("🧠", "Thinks", "Understands what is needed using your business rules and data."),
    ("⚡", "Acts", "Books, replies, updates sheets, sends invoices and follows up."),
    ("📈", "Learns", "Reports what happened so you can keep improving it."),
]

WHY_AGENTS = [
    ("🌙", "Always on", "Customers get answers at midnight, on Sundays and on festival days."),
    ("⏱️", "Saves hours every week", "Repetitive typing, copy-pasting and follow-ups are handled for you."),
    ("💸", "Lower running cost", "One agent covers tasks that would otherwise need extra staff hours."),
    ("🎯", "No lead left behind", "Every enquiry gets a fast reply and a follow-up, so fewer sales slip away."),
    ("😊", "Happier customers", "Instant, polite, consistent answers in the customer's own language."),
    ("📊", "Clear insights", "See what customers ask, buy and complain about, in simple reports."),
]

SMALL_BIZ = [
    "Reply to WhatsApp and Instagram DMs instantly",
    "Take bookings and orders without a receptionist",
    "Send reminders so fewer customers no-show",
    "Collect Google reviews after every visit",
    "Owner gets a daily summary on the phone",
]
BIG_BIZ = [
    "Handle thousands of support tickets across channels",
    "Qualify and route leads to the right sales team",
    "Automate reports, invoices and data entry",
    "Screen resumes and schedule interviews for HR",
    "Connect CRM, ERP, email and sheets into one flow",
]

AGENT_TYPES = [
    ("💬", "Customer Support Agent", "Answers FAQs, order status and policies on website, WhatsApp and email."),
    ("🎯", "Lead Generation Agent", "Captures enquiries, asks qualifying questions and books sales calls."),
    ("📅", "Appointment Booking Agent", "Checks availability, books slots and sends reminders automatically."),
    ("📣", "Social Media Agent", "Drafts posts, captions and replies in your brand voice."),
    ("📧", "Email & Inbox Agent", "Sorts the inbox, drafts replies and flags what needs you."),
    ("🧾", "Invoice & Finance Agent", "Creates invoices, tracks payments and chases dues politely."),
    ("⭐", "Review & Reputation Agent", "Requests reviews and drafts thoughtful replies to every one."),
    ("📦", "Inventory & Order Agent", "Tracks stock, alerts on low items and updates orders."),
    ("👥", "HR & Hiring Agent", "Screens resumes, answers candidate questions and schedules interviews."),
    ("📊", "Data & Report Agent", "Turns sheets and sales data into simple daily or weekly reports."),
]

# (image file, industry, agent name, what it does, sample tasks)
INDUSTRIES = [
    ("bakery.png", "Bakery & Cake Shop", "Order Assistant Agent",
     "Takes custom cake orders on WhatsApp, shares the menu and confirms pickup times.",
     ["Cake orders", "Menu & prices", "Pickup reminders"]),
    ("boutique.png", "Fashion Boutique", "Style & Sales Agent",
     "Suggests outfits, shares new arrivals and answers size and stock questions on Instagram.",
     ["New arrivals", "Size help", "Instagram DMs"]),
    ("clinic.png", "Clinic & Dental Care", "Patient Care Agent",
     "Books appointments, sends visit reminders and answers timing and fee questions.",
     ["Appointments", "Reminders", "Follow-ups"]),
    ("salon.png", "Salon & Spa", "Booking & Offers Agent",
     "Fills empty slots, books stylists and sends birthday and festival offers.",
     ["Slot booking", "Offers", "Reviews"]),
    ("restaurant.png", "Restaurant & Cafe", "Table & Order Agent",
     "Reserves tables, takes takeaway orders and collects feedback after every meal.",
     ["Reservations", "Takeaway", "Feedback"]),
    ("realestate.png", "Real Estate", "Property Lead Agent",
     "Qualifies buyers by budget and location, shares listings and books site visits.",
     ["Lead scoring", "Listings", "Site visits"]),
    ("gym.png", "Gym & Fitness Studio", "Member Engagement Agent",
     "Handles trial sign-ups, renewal reminders and daily workout tips for members.",
     ["Trials", "Renewals", "Check-ins"]),
    ("education.png", "Coaching & Tuition", "Admissions Agent",
     "Answers course questions, books demo classes and updates parents on progress.",
     ["Demo classes", "Fee reminders", "Parent updates"]),
    ("ecommerce.png", "Online Store", "Shopping Assistant Agent",
     "Tracks orders, recommends products and recovers abandoned carts.",
     ["Order tracking", "Returns", "Cart recovery"]),
    ("finance.png", "CA & Accounting Firm", "Document & Tax Agent",
     "Collects client documents, sends filing deadline reminders and drafts invoices.",
     ["Doc collection", "Deadlines", "Invoices"]),
    ("travel.png", "Travel Agency", "Trip Planner Agent",
     "Builds itineraries, shares package quotes and sends travel-day checklists.",
     ["Itineraries", "Quotes", "Travel alerts"]),
    ("auto.png", "Car Service Centre", "Service Reminder Agent",
     "Books service slots, sends job status updates and next-service reminders.",
     ["Service booking", "Status updates", "Reminders"]),
]

PROCESS = [
    ("01", "Discover", "A free call to understand your business and where time is being lost."),
    ("02", "Design", "We map the agent's tasks, tone of voice and the tools it connects to."),
    ("03", "Build & Test", "Your agent is built and tested on real questions before it goes live."),
    ("04", "Launch & Improve", "Go live on WhatsApp, website or email, with ongoing tuning."),
]

FAQS = [
    ("Do I need technical knowledge to use an AI agent?",
     "No. You describe how your business works and the agent is set up for you. "
     "You use it through tools you already know, like WhatsApp, email or Google Sheets."),
    ("Is an AI agent the same as a chatbot?",
     "A chatbot mostly answers questions. An AI agent can also take actions: book an appointment, "
     "update a sheet, send an invoice or follow up with a lead, all on its own."),
    ("Will it replace my staff?",
     "Agents take over repetitive work so your team can focus on customers and growth. "
     "Anything sensitive or unusual is handed over to a human."),
    ("How long does it take to set up?",
     "A simple agent such as FAQ replies or booking can often be ready in one to two weeks. "
     "Bigger workflows take longer and are planned with you step by step."),
    ("Is my business data safe?",
     "Agents only get access to the data they need, and you decide what they can see and do."),
]

# =====================================================================
#  PAGE SETUP & STYLES
# =====================================================================
st.set_page_config(page_title=f"{BRAND} | AI Agents for Business",
                   page_icon="🤖", layout="wide",
                   initial_sidebar_state="collapsed")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

:root {
  --bg: #0b1020; --bg2: #111833; --card: rgba(255,255,255,.05);
  --line: rgba(255,255,255,.10); --text: #e2e8f0; --muted: #94a3b8;
  --violet: #8b5cf6; --cyan: #22d3ee; --pink: #f472b6;
}
html, body, .stApp, [class*="css"] { font-family: 'Poppins', 'Segoe UI', system-ui, sans-serif; }
.stApp {
  background:
    radial-gradient(1100px 600px at 85% -10%, rgba(139,92,246,.25), transparent 60%),
    radial-gradient(900px 500px at -10% 30%, rgba(34,211,238,.12), transparent 60%),
    var(--bg);
  color: var(--text);
}
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] { display: none !important; }
header[data-testid="stHeader"] { background: transparent; height: 0; }
.block-container { max-width: 1200px; padding-top: 1rem; padding-bottom: 2rem; }
a { text-decoration: none !important; }
h1, h2, h3, h4 { color: #fff; }
[data-testid="stHeaderActionElements"], .stMarkdown a[href^="#"] svg { display: none !important; }

/* ---------- Navbar ---------- */
.nav {
  display: flex; align-items: center; justify-content: space-between;
  padding: 14px 22px; border-radius: 18px; margin-bottom: 10px;
  background: rgba(255,255,255,.04); border: 1px solid var(--line);
  backdrop-filter: blur(12px);
}
.brand { font-weight: 800; font-size: 1.25rem; color: #fff; }
.brand span { background: linear-gradient(90deg, var(--violet), var(--cyan));
  -webkit-background-clip: text; background-clip: text; color: transparent; }
.nav-links a { color: var(--muted) !important; margin-left: 22px; font-size: .92rem; font-weight: 500; }
.nav-links a:hover { color: #fff !important; }
.nav-links a.nav-cta { padding: 8px 16px; border-radius: 999px; color: #fff !important; white-space: nowrap;
  background: linear-gradient(90deg, var(--violet), #6366f1); }

/* ---------- Hero ---------- */
.hero { display: flex; align-items: center; gap: 30px; padding: 40px 6px 20px; }
.hero-left { flex: 1.1; }
.hero-right { flex: 1; text-align: center; }
.hero-right img { width: 100%; max-width: 520px; animation: float 6s ease-in-out infinite; }
@keyframes float { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-14px); } }
.badge { display: inline-block; padding: 6px 14px; border-radius: 999px; font-size: .82rem;
  font-weight: 600; color: #c4b5fd; background: rgba(139,92,246,.15);
  border: 1px solid rgba(139,92,246,.4); }
.hero h1 { font-size: 3.1rem; line-height: 1.15; font-weight: 800; margin: 18px 0 14px; padding: 0; }
.grad { background: linear-gradient(90deg, #a78bfa, #22d3ee 55%, #f472b6);
  -webkit-background-clip: text; background-clip: text; color: transparent; }
.hero p.lead { font-size: 1.12rem; color: #cbd5e1; max-width: 560px; line-height: 1.7; }
.btns { margin-top: 26px; display: flex; gap: 14px; flex-wrap: wrap; }
.btn { display: inline-block; padding: 13px 26px; border-radius: 14px; font-weight: 600; font-size: 1rem; transition: all .2s ease; }
.btn-primary { color: #fff !important; background: linear-gradient(90deg, var(--violet), #6366f1);
  box-shadow: 0 10px 30px rgba(139,92,246,.45); }
.btn-primary:hover { transform: translateY(-2px); box-shadow: 0 14px 36px rgba(139,92,246,.6); }
.btn-ghost { color: #fff !important; border: 1px solid rgba(255,255,255,.25); background: rgba(255,255,255,.04); }
.btn-ghost:hover { background: rgba(255,255,255,.10); }
.trust { margin-top: 24px; color: var(--muted); font-size: .9rem; }
.trust b { color: #e2e8f0; }

/* ---------- Ticker ---------- */
.ticker { overflow: hidden; white-space: nowrap; border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line); padding: 12px 0; margin: 18px 0 8px; }
.ticker-track { display: inline-block; animation: ticker 40s linear infinite; }
.ticker span { color: #cbd5e1; font-weight: 500; margin: 0 26px; font-size: .95rem; }
.ticker span:before { content: "✦"; color: var(--violet); margin-right: 10px; }
@keyframes ticker { from { transform: translateX(0); } to { transform: translateX(-50%); } }

/* ---------- Sections ---------- */
.section { padding: 56px 0 10px; }
.eyebrow { color: var(--cyan); font-weight: 700; letter-spacing: .14em; font-size: .8rem; text-transform: uppercase; }
.section h2 { font-size: 2.2rem; font-weight: 800; margin: 8px 0 10px; padding: 0; }
.section p.sub { color: var(--muted); font-size: 1.04rem; max-width: 720px; margin-bottom: 26px; }
.center { text-align: center; }
.center p.sub { margin-left: auto; margin-right: auto; }

.grid { display: grid; gap: 18px; }
.g4 { grid-template-columns: repeat(4, 1fr); }
.g3 { grid-template-columns: repeat(3, 1fr); }
.g2 { grid-template-columns: repeat(2, 1fr); }
.g5 { grid-template-columns: repeat(5, 1fr); }

.card { background: var(--card); border: 1px solid var(--line); border-radius: 20px;
  padding: 24px; transition: all .25s ease; height: 100%; }
.card:hover { transform: translateY(-5px); border-color: rgba(139,92,246,.55);
  box-shadow: 0 16px 40px rgba(139,92,246,.18); }
.card .ic { font-size: 1.7rem; width: 54px; height: 54px; display: flex; align-items: center;
  justify-content: center; border-radius: 16px; margin-bottom: 14px;
  background: linear-gradient(135deg, rgba(139,92,246,.25), rgba(34,211,238,.18)); }
.card h4 { margin: 0 0 6px; font-size: 1.08rem; font-weight: 700; padding: 0; }
.card p { color: var(--muted); font-size: .93rem; margin: 0; line-height: 1.6; }
.step-no { font-size: .8rem; font-weight: 700; color: var(--cyan); letter-spacing: .1em; }

.compare { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-bottom: 24px; }
.cmp { border-radius: 18px; padding: 20px 24px; border: 1px solid var(--line); }
.cmp.bot { background: rgba(255,255,255,.03); }
.cmp.agent { background: linear-gradient(135deg, rgba(139,92,246,.18), rgba(34,211,238,.10));
  border-color: rgba(139,92,246,.5); }
.cmp h4 { margin: 0 0 6px; padding: 0; }
.cmp p { color: #cbd5e1; margin: 0; font-size: .95rem; }

/* ---------- Small vs Big ---------- */
.panel { border-radius: 24px; padding: 30px; height: 100%; }
.panel.small { background: linear-gradient(135deg, #ff8a65 0%, #f472b6 100%); }
.panel.big { background: linear-gradient(135deg, #6366f1 0%, #06b6d4 100%); }
.panel h3 { margin: 0 0 4px; font-size: 1.5rem; font-weight: 800; padding: 0; }
.panel .who { color: rgba(255,255,255,.9); margin-bottom: 14px; font-size: .95rem; }
.panel ul { list-style: none; padding: 0; margin: 0; }
.panel li { color: #fff; padding: 9px 0; border-bottom: 1px solid rgba(255,255,255,.22); font-weight: 500; }
.panel li:last-child { border-bottom: none; }
.panel li:before { content: "✔"; margin-right: 10px; }

/* ---------- Industries: horizontal scroll ---------- */
.hscroll { display: flex; gap: 20px; overflow-x: auto; padding: 8px 4px 22px;
  scroll-snap-type: x mandatory; scrollbar-width: thin; scrollbar-color: var(--violet) transparent; }
.hscroll::-webkit-scrollbar { height: 8px; }
.hscroll::-webkit-scrollbar-thumb { background: linear-gradient(90deg, var(--violet), var(--cyan)); border-radius: 99px; }
.ind { flex: 0 0 300px; scroll-snap-align: start; background: var(--bg2);
  border: 1px solid var(--line); border-radius: 22px; overflow: hidden; transition: all .25s ease; }
.ind:hover { transform: translateY(-6px); border-color: rgba(34,211,238,.6);
  box-shadow: 0 18px 40px rgba(34,211,238,.15); }
.ind img { width: 100%; height: 170px; object-fit: cover; display: block; }
.ind .body { padding: 18px 20px 20px; }
.ind .tag { font-size: .75rem; color: var(--cyan); font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }
.ind h4 { margin: 4px 0 4px; font-size: 1.12rem; padding: 0; }
.ind .agent { color: #c4b5fd; font-weight: 600; font-size: .92rem; margin-bottom: 8px; }
.ind p { color: var(--muted); font-size: .88rem; line-height: 1.55; margin: 0 0 12px; min-height: 68px; }
.chip { display: inline-block; font-size: .74rem; padding: 4px 10px; border-radius: 999px; margin: 0 6px 6px 0;
  color: #e0e7ff; background: rgba(139,92,246,.18); border: 1px solid rgba(139,92,246,.35); }
.scroll-hint { color: var(--muted); font-size: .88rem; text-align: right; margin-top: -14px; margin-bottom: 6px; }

/* ---------- CTA banner ---------- */
.cta { margin-top: 56px; border-radius: 28px; padding: 46px 40px; text-align: center;
  background: linear-gradient(120deg, #7c3aed, #6366f1 45%, #06b6d4);
  box-shadow: 0 24px 60px rgba(99,102,241,.35); }
.cta h2 { font-size: 2.2rem; font-weight: 800; margin: 0 0 10px; padding: 0; }
.cta p { color: #eef2ff; font-size: 1.08rem; margin: 0 auto 24px; max-width: 640px; }
.btn-white { color: #4c1d95 !important; background: #fff; box-shadow: 0 10px 26px rgba(0,0,0,.2); }
.btn-white:hover { transform: translateY(-2px); }

/* ---------- Contact ---------- */
.contact-card { background: var(--card); border: 1px solid var(--line); border-radius: 22px; padding: 28px; }
.contact-card h3 { margin: 0 0 6px; padding: 0; }
.contact-row { display: flex; align-items: center; gap: 14px; padding: 12px 0; border-bottom: 1px solid var(--line); }
.contact-row:last-child { border-bottom: none; }
.contact-row .ci { width: 44px; height: 44px; border-radius: 12px; display: flex; align-items: center;
  justify-content: center; font-size: 1.2rem; background: rgba(139,92,246,.2); }
.contact-row .k { color: var(--muted); font-size: .8rem; }
.contact-row .v, .contact-row .v a { color: #fff !important; font-weight: 600; }

[data-testid="stForm"] { background: var(--card); border: 1px solid var(--line) !important; border-radius: 22px; padding: 26px; }
[data-testid="stForm"] label p { color: #cbd5e1 !important; font-weight: 500; }
.stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] > div {
  background: rgba(255,255,255,.06) !important; border-radius: 12px !important; color: #fff !important; }
div.stFormSubmitButton > button, div.stButton > button {
  width: 100%; border: none; border-radius: 14px; padding: .8rem 1rem; font-weight: 600; font-size: 1.02rem;
  color: #fff; background: linear-gradient(90deg, var(--violet), #6366f1);
  box-shadow: 0 10px 26px rgba(139,92,246,.4); transition: all .2s ease; }
div.stFormSubmitButton > button:hover, div.stButton > button:hover { transform: translateY(-2px); color: #fff; }

/* ---------- AI ideas result ---------- */
.ideas-box { margin-top: 18px; border-radius: 22px; padding: 24px;
  background: linear-gradient(135deg, rgba(139,92,246,.22), rgba(34,211,238,.12));
  border: 1px solid rgba(139,92,246,.55); }
.ideas-box h3 { margin: 0 0 6px; padding: 0; font-size: 1.25rem; }
.ideas-sub { color: #cbd5e1; font-size: .92rem; margin: 0 0 12px; }
.idea { background: rgba(11,16,32,.55); border: 1px solid var(--line); border-radius: 16px; padding: 16px 18px; margin-bottom: 12px; }
.idea-no { font-size: .74rem; font-weight: 700; color: var(--cyan); letter-spacing: .1em; }
.idea h4 { margin: 4px 0 4px; padding: 0; font-size: 1.05rem; }
.idea p { color: #cbd5e1; font-size: .9rem; margin: 0 0 10px; }

/* ---------- FAQ ---------- */
[data-testid="stExpander"] { background: var(--card); border: 1px solid var(--line) !important; border-radius: 16px !important; margin-bottom: 10px; }
[data-testid="stExpander"] summary p { color: #fff !important; font-weight: 600; font-size: 1rem; }
[data-testid="stExpander"] [data-testid="stMarkdownContainer"] p { color: #cbd5e1; }

/* ---------- Footer ---------- */
.footer { margin-top: 60px; padding: 26px 0 10px; border-top: 1px solid var(--line);
  display: flex; justify-content: space-between; flex-wrap: wrap; gap: 10px; color: var(--muted); font-size: .88rem; }
.footer a { color: #c4b5fd !important; margin-left: 16px; }

/* ---------- Mobile ---------- */
@media (max-width: 900px) {
  .hero { flex-direction: column-reverse; padding-top: 10px; }
  .hero h1 { font-size: 2.2rem; }
  .g4, .g3, .g5 { grid-template-columns: repeat(2, 1fr); }
  .g2, .compare { grid-template-columns: 1fr; }
  .nav-links a:not(.nav-cta) { display: none; }
  .brand { font-size: 1.05rem; }
  .nav { padding: 12px 14px; }
}
@media (max-width: 560px) {
  .g4, .g3, .g5 { grid-template-columns: 1fr; }
  .section h2, .cta h2 { font-size: 1.7rem; }
  .ind { flex-basis: 260px; }
}
</style>
"""
st.markdown("\n".join(l.strip() for l in CSS.splitlines() if l.strip()), unsafe_allow_html=True)


# =====================================================================
#  HELPERS
# =====================================================================
@st.cache_data
def img_src(filename: str) -> str:
    """Turn an image in images/ into a data URI so it can be used inside HTML."""
    data = (IMG_DIR / filename).read_bytes()
    return "data:image/png;base64," + base64.b64encode(data).decode()


def html(block: str) -> None:
    """Render HTML. Lines are stripped so Markdown never treats them as code blocks."""
    clean = "\n".join(line.strip() for line in block.splitlines() if line.strip())
    st.markdown(clean, unsafe_allow_html=True)


def render_ideas(name: str, result: dict) -> None:
    """Show the AI agent ideas that the n8n agent sent back."""
    esc = html_lib.escape
    cards = ""
    for i, idea in enumerate(result.get("agent_ideas", [])[:3], start=1):
        cards += (f'<div class="idea"><div class="idea-no">IDEA {i}</div>'
                  f'<h4>{esc(str(idea.get("name", "")))}</h4>'
                  f'<p>{esc(str(idea.get("what_it_does", "")))}</p>'
                  f'<span class="chip">⏱️ Saves {esc(str(idea.get("time_saved", "")))}</span></div>')
    note = ("We've also emailed these ideas to you." if result.get("email_sent")
            else "I'll contact you shortly to talk them through.")
    html(f"""
    <div class="ideas-box">
      <h3>✨ {esc(name.split()[0])}, here are 3 AI agent ideas for you</h3>
      <p class="ideas-sub">{esc(str(result.get("business_summary", "")))}</p>
      {cards}
      <p class="ideas-sub">{note} Ready to build one? Book your free call.</p>
    </div>
    """)


def section_head(eyebrow: str, title: str, sub: str, center: bool = False, anchor: str = "") -> str:
    cls = "section center" if center else "section"
    return (f'<div class="{cls}" id="{anchor}"><div class="eyebrow">{eyebrow}</div>'
            f'<h2>{title}</h2><p class="sub">{sub}</p></div>')


def icon_cards(items, cols: str) -> str:
    cards = "".join(
        f'<div class="card"><div class="ic">{ic}</div><h4>{t}</h4><p>{d}</p></div>'
        for ic, t, d in items
    )
    return f'<div class="grid {cols}">{cards}</div>'


# =====================================================================
#  NAVBAR + HERO
# =====================================================================
html(f"""
<div class="nav">
  <div class="brand">🤖 <span>{BRAND}</span></div>
  <div class="nav-links">
    <a href="#why">Why agents</a>
    <a href="#agents">Agents</a>
    <a href="#industries">Industries</a>
    <a href="#faq">FAQ</a>
    <a class="nav-cta" href="#contact">Book a free call</a>
  </div>
</div>
<div class="hero">
  <div class="hero-left">
    <span class="badge">🚀 Agentic AI for small &amp; big businesses</span>
    <h1>Your business,<br><span class="grad">running 24/7</span><br>with AI agents</h1>
    <p class="lead">I design and build smart AI agents that answer customers, book appointments,
    follow up on leads and handle the busywork, so you can focus on growing your business.</p>
    <div class="btns">
      <a class="btn btn-primary" href="#contact">Get my free AI agent idea →</a>
      <a class="btn btn-ghost" href="#industries">See agents by industry</a>
    </div>
    <div class="trust">✅ <b>No tech skills needed</b> &nbsp;·&nbsp; 💬 <b>WhatsApp, website &amp; email</b> &nbsp;·&nbsp; 🔒 <b>You stay in control</b></div>
  </div>
  <div class="hero-right"><img src="{img_src('hero.png')}" alt="AI agent connected to chat, bookings, orders, email and reports"></div>
</div>
""")

ticker_items = "".join(f"<span>{ind[1]}</span>" for ind in INDUSTRIES)
html(f'<div class="ticker"><div class="ticker-track">{ticker_items}{ticker_items}</div></div>')

# =====================================================================
#  WHAT IS AN AI AGENT
# =====================================================================
html(section_head("What is an AI agent?", "More than a chatbot. A digital team member.",
                  "An AI agent understands a goal and takes the steps to complete it, using your tools, "
                  "your data and your rules. Think of it as an assistant that never sleeps.",
                  anchor="what"))
html("""
<div class="compare">
  <div class="cmp bot"><h4>🤖 A regular chatbot</h4><p>Answers a question from a fixed script, then stops. You still do the follow-up work.</p></div>
  <div class="cmp agent"><h4>✨ An AI agent</h4><p>Answers, then <b>acts</b>: books the slot, updates your sheet, sends the invoice and reminds the customer.</p></div>
</div>
""")
html(icon_cards(HOW_IT_WORKS, "g4"))

# =====================================================================
#  WHY BUSINESSES NEED AGENTS
# =====================================================================
html(section_head("Why it matters", "Why every business needs AI agents now",
                  "Customers expect instant replies. Owners are stretched thin. "
                  "AI agents close that gap without adding headcount.", anchor="why"))
html(icon_cards(WHY_AGENTS, "g3"))

# =====================================================================
#  SMALL VS BIG
# =====================================================================
html(section_head("For every size", "Small shop or large company, agents fit",
                  "Start with one agent for one job, then add more as you grow.", center=True))
small = "".join(f"<li>{x}</li>" for x in SMALL_BIZ)
big = "".join(f"<li>{x}</li>" for x in BIG_BIZ)
html(f"""
<div class="grid g2">
  <div class="panel small"><h3>🏪 Small businesses</h3>
    <div class="who">Bakeries, boutiques, salons, clinics, home businesses</div><ul>{small}</ul></div>
  <div class="panel big"><h3>🏢 Growing &amp; large businesses</h3>
    <div class="who">Multi-branch brands, agencies, enterprises, D2C companies</div><ul>{big}</ul></div>
</div>
""")

# =====================================================================
#  AGENT TYPES
# =====================================================================
html(section_head("What I build", "AI agents I can create for you",
                  "Each agent is tailored to your business, your tone of voice and the tools you already use.",
                  anchor="agents"))
html(icon_cards(AGENT_TYPES, "g5"))

# =====================================================================
#  PROCESS
# =====================================================================
html(section_head("How it works", "From idea to live agent in 4 simple steps",
                  "A clear, friendly process with no jargon.", center=True))
html('<div class="grid g4">' + "".join(
    f'<div class="card"><div class="step-no">STEP {n}</div><h4 style="margin-top:6px">{t}</h4><p>{d}</p></div>'
    for n, t, d in PROCESS) + "</div>")

# =====================================================================
#  INDUSTRIES (HORIZONTAL SCROLL)
# =====================================================================
html(section_head("Industries", "An AI agent for every kind of business",
                  "Here is what an agent could do for businesses like yours. Scroll sideways to explore.",
                  anchor="industries"))
cards = ""
for img, name, agent, desc, tasks in INDUSTRIES:
    chips = "".join(f'<span class="chip">{t}</span>' for t in tasks)
    cards += (f'<div class="ind"><img src="{img_src(img)}" alt="{name}"><div class="body">'
              f'<div class="tag">{name}</div><h4>{agent}</h4>'
              f'<p>{desc}</p>{chips}</div></div>')
html('<div class="scroll-hint">Scroll → or swipe</div>')
html(f'<div class="hscroll">{cards}</div>')

# =====================================================================
#  CTA BANNER
# =====================================================================
html("""
<div class="cta">
  <h2>Ready to give your business its first AI employee?</h2>
  <p>Book a free 20-minute call. You will leave with at least one AI agent idea you can use in your business right away.</p>
  <a class="btn btn-white" href="#contact">Book my free call →</a>
</div>
""")

# =====================================================================
#  FAQ
# =====================================================================
html(section_head("FAQ", "Questions business owners ask", "", anchor="faq"))
for q, a in FAQS:
    with st.expander(q):
        st.write(a)

# =====================================================================
#  CONTACT
# =====================================================================
html(section_head("Contact", "Let's build your AI agent",
                  "Tell me a little about your business and I will get back to you within one working day.",
                  anchor="contact"))

left, right = st.columns([1, 1.25], gap="large")
with left:
    optional_rows = ""
    if PHONE:
        optional_rows += f'<div class="contact-row"><div class="ci">📱</div><div><div class="k">Phone</div><div class="v">{PHONE}</div></div></div>'
    if WHATSAPP_LINK:
        optional_rows += f'<div class="contact-row"><div class="ci">💬</div><div><div class="k">WhatsApp</div><div class="v"><a href="{WHATSAPP_LINK}" target="_blank">Chat on WhatsApp</a></div></div></div>'
    if LINKEDIN_LINK:
        optional_rows += f'<div class="contact-row"><div class="ci">🔗</div><div><div class="k">LinkedIn</div><div class="v"><a href="{LINKEDIN_LINK}" target="_blank">Connect with me</a></div></div></div>'
    html(f"""
    <div class="contact-card">
      <h3>Talk to {OWNER}</h3>
      <p style="color:#94a3b8;margin:0 0 10px">AI agent builder · Agentic AI</p>
      <div class="contact-row"><div class="ci">📧</div><div><div class="k">Email</div><div class="v"><a href="mailto:{EMAIL}">{EMAIL}</a></div></div></div>
      {optional_rows}
      <div class="contact-row"><div class="ci">📍</div><div><div class="k">Location</div><div class="v">{LOCATION}</div></div></div>
    </div>
    """)

with right:
    with st.form("contact_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        name = c1.text_input("Your name *", placeholder="e.g. Priya")
        business = c2.text_input("Business name", placeholder="e.g. Sweet Crumbs Bakery")
        c3, c4 = st.columns(2)
        email = c3.text_input("Email or phone *", placeholder="you@example.com")
        industry = c4.selectbox("Industry", [i[1] for i in INDUSTRIES] + ["Other"])
        need = st.multiselect("Which agents interest you?", [a[1] for a in AGENT_TYPES])
        message = st.text_area("What takes up most of your time today?",
                               placeholder="e.g. Answering the same WhatsApp questions all day...")
        submitted = st.form_submit_button("🚀 Send my request")

    if submitted:
        if not name.strip() or not email.strip():
            st.error("Please add your name and email or phone so I can reach you.")
        else:
            payload = {
                "name": name.strip(),
                "contact": email.strip(),
                "business": business.strip(),
                "industry": industry,
                "interests": need,
                "message": message.strip(),
                "source": "landing-page",
            }
            webhook = get_webhook_url()
            if not webhook:
                st.success(f"Thank you, {name.strip()}! Your request is in. I'll reach out within one working day.")
                st.info("Demo mode: add N8N_WEBHOOK_URL to your Streamlit secrets to switch on the AI agent.")
            else:
                result = None
                with st.spinner("🤖 Our AI agent is designing ideas for your business..."):
                    try:
                        r = requests.post(webhook, json=payload, timeout=90)
                        r.raise_for_status()
                        result = r.json()
                    except Exception:
                        result = None
                if result and result.get("agent_ideas"):
                    render_ideas(name.strip(), result)
                    st.balloons()
                else:
                    st.success(f"Thank you, {name.strip()}! Your request is in. "
                               "I'll reach out within one working day.")

# =====================================================================
#  FOOTER
# =====================================================================
html(f"""
<div class="footer">
  <div>© 2026 {BRAND} · {TAGLINE}</div>
  <div><a href="#why">Why agents</a><a href="#industries">Industries</a><a href="#contact">Contact</a></div>
</div>
""")
