import urllib.parse
from pathlib import Path

import streamlit as st

BASE = Path(__file__).parent
ASSETS = BASE / "assets" if (BASE / "assets").exists() else BASE
EMAIL = "samuelayanfease@gmail.com"
DISCORD = "https://discord.gg/R5T3WWAe6r"
INDIEGUILD = "https://indieguild.dev/c/dev-realm-studios"

st.set_page_config(page_title="Dev Realm Studios", page_icon="🎮", layout="wide")

st.markdown(
    """
    <style>
    .stApp { background-color: #0a0a0c; color: #e8e8ea; }
    h1, h2, h3 { color: #ffffff; }
    .accent { color: #ff7a1a; }
    .card { background: #141417; border: 1px solid #26262b; border-radius: 12px; padding: 18px; margin-bottom: 14px; }
    .muted { color: #a7a7ad; }
    a { color: #ff7a1a; }
    </style>
    """,
    unsafe_allow_html=True,
)

logo = ASSETS / "devrealmlogo.png"
col_logo, col_head = st.columns([1, 5])
with col_logo:
    if logo.exists():
        st.image(str(logo), width=110)
with col_head:
    st.title("Dev Realm Studios")
    st.markdown(
        "Gameplay systems and UI in **Unity**, **Unreal Engine** and **Godot**. "
        "A small studio that proves fit with one contained first build, then grows from proof."
    )

st.divider()

st.header("Services")
services = [
    ("Gameplay programming", "Movement, combat, interaction, progression and the systems players feel first."),
    ("Game UI and HUD", "Menus, HUDs, inventory, equipment and management screens that read at a glance."),
    ("Systems and tools", "Gameplay systems, editor tools and pipelines that keep a team moving fast."),
    ("Level flow and design support", "Playable level flow, encounter pacing and demo finishing."),
    ("Mobile development", "Touch controls, performance work and store ready builds for PC and mobile."),
    ("Multiplayer support", "Session flow, squad systems and networked gameplay support."),
    ("Optimization and porting", "Frame time fixes, profiling and porting support across PC, mobile and web."),
    ("QA and demo finishing", "Test passes, bug fixing and the last stretch work that gets a demo out."),
]
cols = st.columns(2)
for i, (name, desc) in enumerate(services):
    with cols[i % 2]:
        st.markdown(f"<div class='card'><h3>{name}</h3><p class='muted'>{desc}</p></div>", unsafe_allow_html=True)

st.header("Selected work")
st.markdown(
    "The captures below are a display selection only. Most Dev Realm Studios work is delivered "
    "under NDA, so this page samples capability rather than listing every project. Deeper work "
    "can be discussed under NDA where appropriate."
)

st.subheader("Gameplay captures")
captures = [
    ("dev-realm-farmstead-environment.jpg", "Farmstead exploration environment."),
    ("dev-realm-snowy-town-environment.jpg", "Snowy town combat environment with a boss encounter."),
    ("dev-realm-night-racing-hud.jpg", "Night circuit racing HUD."),
]
cap_cols = st.columns(3)
for i, (fname, caption) in enumerate(captures):
    path = ASSETS / fname
    if path.exists():
        with cap_cols[i % 3]:
            st.image(str(path), caption=caption, use_container_width=True)

st.subheader("RPG interface work")
rpg = sorted(ASSETS.glob("dev-realm-rpg-ui-*.jpg"))
rpg_cols = st.columns(3)
for i, path in enumerate(rpg):
    with rpg_cols[i % 3]:
        st.image(str(path), use_container_width=True)

st.subheader("Mobile action RPG interface work")
mobile = sorted(ASSETS.glob("dev-realm-mobile-ui-*.jpg"))
mob_cols = st.columns(3)
for i, path in enumerate(mobile):
    with mob_cols[i % 3]:
        st.image(str(path), use_container_width=True)

st.header("How we work")
steps = [
    ("1. One clear brief", "You share the goal, the build and the constraints. We scope one contained first step."),
    ("2. Fixed price in writing", "Scope, price and milestones are agreed in writing before work starts. No surprise costs."),
    ("3. Playable proof", "You judge progress on builds you can play, with clear notes at each milestone you control."),
    ("4. Grow from proof", "Larger work follows once the first build earns it. The ball stays in your court at every step."),
]
step_cols = st.columns(4)
for i, (name, desc) in enumerate(steps):
    with step_cols[i]:
        st.markdown(f"<div class='card'><h3>{name}</h3><p class='muted'>{desc}</p></div>", unsafe_allow_html=True)

st.header("About")
st.markdown(
    "Dev Realm Studios is a recent startup of around half a dozen people, led by a full time game "
    "developer with five years of experience across Unreal Engine, Unity and Godot. Most of our "
    "games so far are for clients, hobby projects and friend circles, with participation in "
    "released titles including Myriad Gates. We work remote worldwide with time zone overlap for "
    "reviews and builds, and we are taking freelance work while building long term clients."
)

st.header("Questions")
faqs = [
    ("How do we start?", "With one contained first build at a fixed price agreed in writing. You judge the quality on real work before anything larger."),
    ("What does it cost?", "Tell us your budget range first and we shape scope to respect it. The exact fixed price is agreed in writing after scoping, with payment tied to milestones you control."),
    ("Can you show more work?", "Most client work sits under NDA. The captures here are a display selection, and deeper work can be discussed under NDA where appropriate."),
    ("Which platforms?", "PC and mobile, with Steam as PC distribution. Platform decisions on client work rest with the client, with our input on scope and estimates."),
]
for q, a in faqs:
    with st.expander(q):
        st.write(a)

st.header("Start a project")
st.markdown("Tell us about your game. The form prepares your brief and opens it in your mail service, addressed to the studio.")

with st.form("brief"):
    name = st.text_input("Your name")
    contact = st.text_input("Your email")
    game = st.text_input("Game or project name")
    engine = st.selectbox("Engine", ["Unity", "Unreal Engine", "Godot", "Other"])
    need = st.text_area("What do you need built or fixed?")
    budget = st.text_input("Budget range")
    timeline = st.text_input("Timeline")
    submitted = st.form_submit_button("Prepare my brief")

if submitted:
    subject = f"Project brief from {name or 'a new client'}"
    body = (
        f"Name: {name}\nEmail: {contact}\nGame: {game}\nEngine: {engine}\n"
        f"Need: {need}\nBudget: {budget}\nTimeline: {timeline}"
    )
    gmail_url = "https://mail.google.com/mail/?view=cm&fs=1&to=" + EMAIL + "&su=" + urllib.parse.quote(subject) + "&body=" + urllib.parse.quote(body)
    mailto_url = "mailto:" + EMAIL + "?subject=" + urllib.parse.quote(subject) + "&body=" + urllib.parse.quote(body)
    st.success("Your brief is ready. Send it with whichever mail service you use.")
    st.markdown(f"[Send with Gmail]({gmail_url})")
    st.markdown(f"[Open my mail app]({mailto_url})")
    st.code(body)

st.divider()
st.markdown(
    f"Email: [{EMAIL}](mailto:{EMAIL}) · Discord: [Dev Realm Studios server]({DISCORD}) · "
    f"IndieGuild: [Dev Realm Studios profile]({INDIEGUILD})"
)
st.caption("Dev Realm Studios. Gameplay systems and UI in Unity, Unreal Engine and Godot.")
