# quiz.py
import time
import base64
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# ---------- App setup ----------
st.set_page_config(page_title="Totally Legit Personality Quiz", page_icon="🧠", layout="centered")
st.title("🧠 The Totally Legit, 100% Scientific Personality Quiz")
st.caption("Answer honestly. Your destiny awaits...")

# ---------- Assets ----------
ASSETS = Path(__file__).parent / "assets"
GIF_PATH = ASSETS / "rick.gif"
MP3_PATH = ASSETS / "rickroll.mp3"

def to_b64(path: Path) -> str | None:
    try:
        return base64.b64encode(path.read_bytes()).decode("utf-8")
    except Exception:
        return None

def rickroll():
    """Show GIF and autoplay MP3 using an HTML5 audio tag (no popups, no external sites)."""
    gif64 = to_b64(GIF_PATH)
    mp364 = to_b64(MP3_PATH)

    if not gif64 and not mp364:
        st.error("Missing assets. Put 'rick.gif' and 'rickroll.mp3' inside the 'assets' folder.")
        return

    html = "<div style='text-align:center'>"
    if gif64:
        html += (
            f"<img src='data:image/gif;base64,{gif64}' "
            "style='max-width:560px;width:100%;border-radius:12px;display:block;margin:0 auto 12px'/>"
        )
    else:
        html += "<p>(rick.gif missing)</p>"

    if mp364:
        html += (
            f"<audio id='rr' src='data:audio/mp3;base64,{mp364}' autoplay "
            "style='width:100%;margin-top:8px' controls></audio>"
            "<script>document.getElementById('rr')?.play?.()</script>"
        )
    else:
        html += "<p>(rickroll.mp3 missing)</p>"

    html += "</div>"
    components.html(html, height=450 if gif64 else 100)

    # Fallback native player (user can click if autoplay is blocked)
    if mp364:
        st.caption("If autoplay is blocked, press play below 👇")
        st.audio(MP3_PATH.read_bytes(), format="audio/mp3")

# ---------- Quiz data ----------
questions = [
    {
        "id": "q1",
        "text": "When you walk into a room, what’s the first thing you do?",
        "choices": [
            "Scan for the nearest snack table (survival first)",
            "Pretend to check my phone to avoid eye contact",
            "Mentally rank everyone by potential threat level",
            "Announce my arrival like a medieval herald",
        ],
    },
    {
        "id": "q2",
        "text": "Pick the morning soundtrack that matches your soul:",
        "choices": [
            "Gregorian chants in Latin",
            "One slightly out-of-tune violin note",
            "The Taco Bell bong sound",
            "Seagulls crying over a foggy pier",
        ],
    },
    {
        "id": "q3",
        "text": "Someone drops a clearly fake ‘fun fact’. You…",
        "choices": [
            "Smile, nod, and add it to my arsenal of lies",
            "Challenge them to a duel at dawn",
            "Pretend I didn’t hear and back away slowly",
            "Google it immediately and present evidence",
        ],
    },
    # --- Foreshadowing question ---
    {
        "id": "q4",
        "text": "If you could promise to *never* do one of the following, what would it be?",
        "choices": [
            "Give you up",
            "Let you down",
            "Run around and desert you",
            "Make you cry",
        ],
    },
]

# ---------- State ----------
if "step" not in st.session_state:
    st.session_state.step = 0
if "answers" not in st.session_state:
    st.session_state.answers = {}

# ---------- UI ----------
st.progress(st.session_state.step / len(questions))

if st.session_state.step < len(questions):
    q = questions[st.session_state.step]
    st.subheader(f"Question {st.session_state.step + 1}")
    st.radio(q["text"], q["choices"], key=f"choice_{q['id']}")
    c1, c2 = st.columns(2)
    with c1:
        if st.session_state.step > 0 and st.button("⬅️ Back"):
            st.session_state.step -= 1
            st.rerun()
    with c2:
        if st.button("Next ➡️"):
            # save answer and go forward
            st.session_state.answers[q["id"]] = st.session_state.get(f"choice_{q['id']}")
            st.session_state.step += 1
            st.rerun()

# ---------- Results ----------
if st.session_state.step >= len(questions):
    st.subheader("🧮 Calculating results…")
    bar = st.progress(0)
    status = st.empty()
    for i in range(101):
        bar.progress(i)
        status.write(f"{i}% complete")
        time.sleep(0.015)
    status.empty()
    bar.empty()

    st.success("✅ Your Result: Rick Astley 🎤")
    st.write("According to our *rigorous* methodology, your true personality is… **Rick Astley**.")
    rickroll()

    if st.button("🔁 Take it again"):
        st.session_state.step = 0
        st.session_state.answers = {}
        for q in questions:
            st.session_state.pop(f"choice_{q['id']}", None)
        st.rerun()
