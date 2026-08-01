import base64
import io
import math
import os
import subprocess
import sys
import time
import wave
from pathlib import Path

import streamlit as st

friend_name = "Bestio"
your_name = "Teju"
IMAGE_DIR = Path(__file__).resolve().parent / "images"

st.set_page_config(page_title=f"Friendship Day Gift - {friend_name}", page_icon="💖", layout="wide")

st.markdown(
    """
    <style>
        :root {
            --bg1: #1d0f2c;
            --bg2: #3b1d5f;
            --bg3: #61297a;
            --pink: #ffd6ea;
            --rose: #ff7ab6;
            --purple: #bb86fc;
            --gold: #f9d976;
            --white: #fffafc;
            --text: #fdf7ff;
            --glass: rgba(255,255,255,0.08);
            --glass-strong: rgba(255,255,255,0.14);
            --shadow: rgba(0,0,0,0.18);
        }

        html, body {
            margin: 0;
            padding: 0;
            background: linear-gradient(135deg, var(--bg1), var(--bg2), var(--bg3));
            color: var(--text);
            font-family: Arial, sans-serif;
        }

        body::before {
            content: "";
            position: fixed;
            inset: 0;
            background:
                radial-gradient(circle at 15% 20%, rgba(255, 122, 182, 0.28), transparent 18%),
                radial-gradient(circle at 80% 0%, rgba(187, 134, 252, 0.22), transparent 22%),
                radial-gradient(circle at 50% 80%, rgba(255, 214, 234, 0.18), transparent 20%);
            pointer-events: none;
        }

        .main .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            position: relative;
            z-index: 1;
        }

        h1 {
            text-align: center;
            font-size: 3.2rem;
            color: var(--pink);
            text-shadow: 0 0 20px rgba(255, 122, 182, 0.32);
        }

        .subtitle {
            text-align: center;
            font-size: 1.15rem;
            color: rgba(255,255,255,0.9);
            margin-bottom: 1.4rem;
        }

        .gift-shell {
            position: relative;
            width: min(100%, 720px);
            margin: 0 auto;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 1.3rem;
        }

        .gift-card {
            background: var(--glass);
            border: 1px solid var(--glass-strong);
            border-radius: 22px;
            padding: 1.5rem;
            box-shadow: 0 16px 26px var(--shadow);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            margin-top: 0.7rem;
        }

        .gift-card h3 {
            margin-top: 0;
            color: var(--pink);
            font-size: 1.36rem;
        }

        .letter {
            background: linear-gradient(135deg, rgba(255,255,255,0.13), rgba(255,255,255,0.04));
            border-left: 6px solid var(--gold);
            border-radius: 18px;
            padding: 1.2rem 1.4rem;
            color: rgba(255,255,255,0.96);
            line-height: 1.85;
            font-size: 1.08rem;
            box-shadow: 0 14px 24px rgba(0,0,0,0.12);
            margin: 1.4rem 0;
            overflow: hidden;
            white-space: normal;
            border-right: 2px solid rgba(255,255,255,0.75);
            width: 0;
            animation: typing 4s steps(60, end) forwards, blink 0.75s step-end infinite;
        }

        .floating-hearts {
            text-align: center;
            font-size: 2.1rem;
            margin: 0.8rem 0 1rem;
            animation: floaty 2.1s ease-in-out infinite;
        }

        .voucher {
            background: linear-gradient(135deg, rgba(249, 217, 118, 0.18), rgba(255, 122, 182, 0.2));
            border: 1px solid rgba(255,255,255,0.16);
            border-radius: 20px;
            padding: 1.2rem;
            color: #fff7dd;
            font-weight: 600;
            box-shadow: 0 16px 30px rgba(0, 0, 0, 0.08);
        }

        .love-box {
            background: linear-gradient(135deg, rgba(255, 122, 182, 0.22), rgba(255, 214, 234, 0.12));
            border: 1px solid rgba(255,255,255,0.18);
            border-radius: 20px;
            text-align: center;
            padding: 1.5rem;
            font-size: 1.35rem;
            font-weight: 800;
            margin-top: 1rem;
            color: #fff7fb;
            box-shadow: 0 18px 28px rgba(255, 122, 182, 0.12);
        }

        .why-card {
            background: linear-gradient(135deg, rgba(255,255,255,0.10), rgba(187,134,252,0.12));
            border: 1px solid rgba(255,255,255,0.14);
            border-radius: 20px;
            padding: 1.4rem;
            margin-top: 1rem;
        }

        .why-card ul {
            margin: 0.7rem 0 0 1.2rem;
            padding: 0;
            line-height: 1.9;
            color: rgba(255,255,255,0.95);
        }

        .memory-grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(120px, 1fr));
            gap: 0.8rem;
            margin-top: 0.8rem;
            max-width: 720px;
            margin-left: auto;
            margin-right: auto;
        }

        .memory-card {
            background: rgba(255,255,255,0.06);
            border: 1px solid rgba(255,255,255,0.12);
            border-radius: 16px;
            min-height: 150px;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            color: white;
            font-weight: 700;
            box-shadow: 0 10px 22px rgba(0,0,0,0.12);
            overflow: hidden;
        }

        .memory-card img {
            width: 100%;
            height: 150px;
            object-fit: cover;
            display: block;
            border-radius: 16px;
        }

        .sparkles {
            position: relative;
            width: 100%;
            height: 80px;
            overflow: hidden;
            pointer-events: none;
        }

        .sparkle {
            position: absolute;
            width: 8px;
            height: 8px;
            background: rgba(255,255,255,0.9);
            border-radius: 50%;
            animation: sparkle 2.4s ease-in-out infinite;
            box-shadow: 0 0 18px rgba(255,255,255,0.8);
        }

        .confetti-layer {
            position: fixed;
            inset: 0;
            pointer-events: none;
            overflow: hidden;
            z-index: 0;
        }

        .confetti {
            position: absolute;
            top: -20px;
            width: 12px;
            height: 22px;
            border-radius: 20%;
            animation: fall linear infinite;
            opacity: 0.9;
        }

        .fireworks-layer {
            position: fixed;
            inset: 0;
            pointer-events: none;
            overflow: hidden;
            z-index: 0;
        }

        .firework {
            position: absolute;
            width: 14px;
            height: 14px;
            border-radius: 50%;
            animation: burst 1.8s ease-out infinite;
            opacity: 0.9;
        }

        .hearts-layer {
            position: fixed;
            inset: 0;
            pointer-events: none;
            overflow: hidden;
            z-index: 0;
        }

        .heart-float {
            position: absolute;
            font-size: 1.6rem;
            opacity: 0.8;
            animation: drift linear infinite;
        }

        .countdown-box {
            text-align: center;
            margin: 1rem auto 1.5rem;
            padding: 1rem 1.5rem;
            border-radius: 18px;
            background: rgba(255,255,255,0.1);
            border: 1px solid rgba(255,255,255,0.18);
            box-shadow: 0 12px 24px rgba(0,0,0,0.12);
        }

        .countdown-number {
            font-size: 4rem;
            font-weight: 800;
            color: var(--pink);
            line-height: 1;
            text-shadow: 0 0 20px rgba(255, 122, 182, 0.35);
        }

        .certificate {
            background: linear-gradient(135deg, #fffefc, #f5e7ff);
            color: #3f2358;
            border-radius: 22px;
            border: 2px solid rgba(187,134,252,0.45);
            padding: 1.4rem;
            text-align: center;
            box-shadow: 0 18px 30px rgba(0,0,0,0.12);
            margin-top: 1.2rem;
        }

        .certificate h3 {
            color: #7a3bb7;
            margin-bottom: 0.5rem;
        }

        .certificate .names {
            font-size: 2rem;
            font-weight: 800;
            margin: 0.8rem 0;
            color: #6d2d8a;
        }

        .bottom-footer {
            text-align: center;
            font-size: 1.05rem;
            color: #ffe6f3;
            margin-top: 2rem;
            margin-bottom: 1rem;
            font-weight: 700;
        }

        .stButton > button {
            background: linear-gradient(135deg, #ffd6ea, #ff7ab6);
            color: #1d1b2f;
            border: none;
            border-radius: 12px;
            font-weight: 800;
            padding: 0.7rem 1.5rem;
            width: 100%;
            transition: transform 0.2s ease;
        }

        .stButton > button:hover {
            transform: translateY(-1px) scale(1.01);
        }

        /* --- Tappable gift box button --- */
        div[data-testid="stButton"].gift-box-wrapper {
            display: flex;
            justify-content: center;
        }

        div[data-testid="stButton"].gift-box-wrapper > button {
            width: 240px;
            height: 240px;
            border-radius: 32px;
            background: linear-gradient(135deg, rgba(255, 214, 234, 0.22), rgba(255, 122, 182, 0.9), rgba(187, 134, 252, 0.82));
            border: 1px solid rgba(255,255,255,0.2);
            box-shadow: 0 18px 40px rgba(190, 105, 210, 0.35);
            font-size: 5.2rem;
            line-height: 1;
            animation: pulse 1.9s ease-in-out infinite;
            cursor: pointer;
            margin: 1.5rem auto 1rem;
            padding: 0;
        }

        div[data-testid="stButton"].gift-box-wrapper > button:hover {
            transform: scale(1.06);
        }

        .tap-hint {
            text-align: center;
            color: rgba(255,255,255,0.75);
            font-size: 0.95rem;
            margin-top: -0.6rem;
        }

        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.08); }
        }

        @keyframes floaty {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-8px); }
        }

        @keyframes sparkle {
            0% { transform: scale(0.5); opacity: 0; }
            30% { opacity: 1; }
            100% { transform: scale(1.7); opacity: 0; }
        }

        @keyframes fall {
            0% { transform: translateY(-10vh) rotate(0deg); }
            100% { transform: translateY(110vh) rotate(540deg); }
        }

        @keyframes burst {
            0% { transform: scale(0.2); opacity: 0; }
            20% { opacity: 1; }
            100% { transform: scale(2.8); opacity: 0; }
        }

        @keyframes drift {
            0% { transform: translate3d(0, 100vh, 0) scale(0.9); opacity: 0; }
            10% { opacity: 0.8; }
            100% { transform: translate3d(var(--move-x), -20vh, 0) scale(1.3); opacity: 0; }
        }

        @keyframes typing {
            from { width: 0; }
            to { width: 100%; }
        }

        @keyframes blink {
            50% { border-color: transparent; }
        }

        @media (max-width: 768px) {
            h1 { font-size: 2.3rem; }
            div[data-testid="stButton"].gift-box-wrapper > button { width: 180px; height: 180px; font-size: 4rem; }
            .gift-card, .voucher, .love-box, .why-card { padding: 1rem; }
            .countdown-number { font-size: 2.6rem; }
            .certificate .names { font-size: 1.6rem; }
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def generate_music_data_url():
    sample_rate = 22050
    total_samples = sample_rate * 8
    frames = []
    for i in range(total_samples):
        t = i / sample_rate
        left = 0.55 * math.sin(2 * math.pi * 220 * t)
        right = 0.32 * math.sin(2 * math.pi * 330 * t)
        value = int((left + right) * 12000)
        frames.append(value.to_bytes(2, byteorder="little", signed=True))
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(b"".join(frames))
    return "data:audio/wav;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def render_confetti():
    colors = ["#ff7ab6", "#ffd6ea", "#bb86fc", "#f9d976", "#ffffff"]
    confetti_html = "".join(
        f'<span class="confetti" style="left:{(i * 13) % 100}vw; background:{colors[i % len(colors)]}; animation-delay:{i * 0.15}s; animation-duration:{4 + (i % 6)}s;"></span>'
        for i in range(30)
    )
    st.markdown(f'<div class="confetti-layer">{confetti_html}</div>', unsafe_allow_html=True)


def render_fireworks():
    colors = ["#ff7ab6", "#ffd6ea", "#bb86fc", "#f9d976", "#ffffff"]
    bursts = []
    for i in range(18):
        left = 10 + (i * 5) % 80
        top = 15 + (i * 7) % 45
        color = colors[i % len(colors)]
        bursts.append(f'<span class="firework" style="left:{left}vw; top:{top}vh; background:{color}; animation-delay:{i * 0.12}s;"></span>')
    st.markdown(f'<div class="fireworks-layer">{"".join(bursts)}</div>', unsafe_allow_html=True)


def render_hearts_background():
    hearts = []
    for i in range(18):
        x = (i * 11) % 100
        y = (i * 17) % 100
        size = 1 + (i % 4)
        delay = i * 0.7
        duration = 12 + (i % 9)
        drift_x = f"{((i % 2) * 2 - 1) * 80}px"
        hearts.append(
            f'<span class="heart-float" style="left:{x}vw; top:{y}vh; font-size:{size}rem; animation-delay:{delay}s; animation-duration:{duration}s; --move-x:{drift_x};">❤</span>'
        )
    st.markdown(f'<div class="hearts-layer">{"".join(hearts)}</div>', unsafe_allow_html=True)


def render_sparkles():
    sparkles = []
    for i in range(18):
        left = 5 + (i * 6) % 90
        top = 10 + (i * 7) % 70
        delay = i * 0.3
        sparkles.append(f'<span class="sparkle" style="left:{left}%; top:{top}%; animation-delay:{delay}s;"></span>')
    st.markdown(f'<div class="sparkles">{"".join(sparkles)}</div>', unsafe_allow_html=True)


def get_memory_photos():
    IMAGE_DIR.mkdir(exist_ok=True)
    image_extensions = (".jpg", ".jpeg", ".png", ".webp")
    photos = []
    for file in sorted(IMAGE_DIR.iterdir()):
        if file.is_file() and file.suffix.lower() in image_extensions:
            photos.append(str(file))
    return photos[:6]


if "gift_opened" not in st.session_state:
    st.session_state.gift_opened = False
if "message_index" not in st.session_state:
    st.session_state.message_index = 0
if "music_on" not in st.session_state:
    st.session_state.music_on = False
if "photo_index" not in st.session_state:
    st.session_state.photo_index = 0
if "countdown" not in st.session_state:
    st.session_state.countdown = 0
if "opening" not in st.session_state:
    st.session_state.opening = False

messages = [
    f"Bestio, every conversation with you feels like a beautiful memory I never want to end—every laugh, every little talk, every hangout, and every moment we share feels like a warm place in my heart that I wish could stay forever. Time flies when I’m with you, but the feeling stays with me even longer. 💖",
    f"Bestio, our chats never really end in my heart because every time we talk, I feel a little lighter, a little happier, and a lot more grateful. Even when time passes fast, the bond we share feels like it keeps growing stronger. ✨",
    f"Some friendships are just sweet moments, and some become the most beautiful part of life. Bestio, every time we hang out, it feels like time slips by too quickly, but the memories stay forever in my heart. 🌿",
    f"Bestio, I may not have all the words to tell you how much you mean to me, but I know this: being your friend is one of the sweetest blessings in my life, and I hope we keep making moments that feel like magic for a long, long time. 💫",
]

special_notes = [
    ("Why You’re Special", ["You make ordinary moments feel unforgettable.", "You make me feel safe, heard, and happy.", "Your laughter is comfort and your presence is peace."]),
    ("Always in My Heart", ["No matter how fast time passes, you stay close to my heart.", "Even in silence, your friendship feels warm and real.", "You are one of the sweetest people life has ever placed in my world."]),
    ("Forever Friendship", ["I hope we always keep making memories that feel like magic.", "I hope our friendship stays gentle, strong, and joyful.", "May we always have laughter, trust, and love in our bond."]),
    ("My Favorite Person", ["You are one of my favorite people to talk to.", "You make my day softer, brighter, and better.", "You are a beautiful part of my life, and I am grateful for you."]),
]

render_hearts_background()

# --- Screen 1: initial screen with tappable gift box ---
if st.session_state.opening:
    st.markdown(f"<h1>Opening surprise for {friend_name}...</h1>", unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="countdown-box">
            <div class="countdown-number">{st.session_state.countdown}</div>
            <div>Preparing your surprise...</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_fireworks()
    time.sleep(1)
    st.session_state.countdown -= 1
    if st.session_state.countdown <= 0:
        st.session_state.opening = False
        st.session_state.gift_opened = True
    st.rerun()

elif not st.session_state.gift_opened:
    st.markdown(f"<h1>Happy Friendship Day, {friend_name} 💖</h1>", unsafe_allow_html=True)
    st.markdown("<p class='subtitle'>A little surprise from my heart, just for you.</p>", unsafe_allow_html=True)
    render_sparkles()

    st.markdown('<div class="gift-shell">', unsafe_allow_html=True)
    tap_col1, tap_col2, tap_col3 = st.columns([1, 1, 1])
    with tap_col2:
        st.markdown('<div class="gift-box-wrapper">', unsafe_allow_html=True)
        tapped = st.button("🎁", key="gift_tap")
        st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<p class="tap-hint">👆 Tap the box to open your surprise</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    if tapped:
        st.session_state.opening = True
        st.session_state.countdown = 5
        st.rerun()

else:
    render_confetti()
    render_fireworks()
    st.markdown(f"<h1>Surprise for {friend_name}! 🎉</h1>", unsafe_allow_html=True)
    st.markdown('<div class="floating-hearts">💖 💖 💖</div>', unsafe_allow_html=True)
    render_sparkles()
    st.markdown(f'<div class="letter">{messages[st.session_state.message_index % len(messages)]}</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            """
            <div class="gift-card">
                <h3>💌 A Small Promise</h3>
                <ul>
                    <li>I will always cherish our talks.</li>
                    <li>I will always celebrate your smile.</li>
                    <li>I will always keep our friendship close.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="voucher">
                <h3>🎁 Friendship Coupon</h3>
                <p>Redeem anytime for:</p>
                <p>• One long coffee talk</p>
                <p>• One happy outing</p>
                <p>• One memory to treasure</p>
                <p>• Unlimited laughter and love</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    memory_photos = get_memory_photos()
    if memory_photos:
        st.markdown('<div class="gift-card"><h3>📸 Memory Wall</h3></div>', unsafe_allow_html=True)
        photos_to_show = memory_photos[:4]
        cols = st.columns(4)
        for i, photo in enumerate(photos_to_show):
            with cols[i]:
                st.image(photo, use_container_width=True)
    else:
        st.markdown(
            """
            <div class="gift-card">
                <h3>📸 Memory Wall</h3>
                <div class="memory-grid">
                    <div class="memory-card">Add photo 1</div>
                    <div class="memory-card">Add photo 2</div>
                    <div class="memory-card">Add photo 3</div>
                    <div class="memory-card">Add photo 4</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.caption("Put your photos inside the folder: frdshiplday/images")

    for title, items in special_notes:
        st.markdown(f'<div class="why-card"><h3>{title}</h3><ul>{"".join(f"<li>{item}</li>" for item in items)}</ul></div>', unsafe_allow_html=True)

    st.markdown(
        """
        <div class="love-box">
            💌 I send you love, warmth, and a thousand little smiles every day.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="certificate">
            <h3>Friendship Certificate</h3>
            <p>This certifies that</p>
            <div class="names">Bestio & Teju</div>
            <p>share a beautiful friendship full of laughter, trust, and love.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="gift-card">
            <h3>🌷 Beautiful Final Ending</h3>
            <p>Bestio, no matter how fast time flies or how long we talk, my heart always feels at peace with you in it. You are one of my favorite people, my comfort, and a beautiful chapter of my life that I will always hold close. Thank you for being my friend, my joy, and my forever smile.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="bottom-footer">Made with ❤️ especially for Bestio</div>', unsafe_allow_html=True)

    btn_col1, btn_col2 = st.columns(2)
    with btn_col1:
        if st.button("Another surprise"):
            st.session_state.message_index += 1
            st.rerun()
    with btn_col2:
        if st.button("Open again"):
            st.session_state.gift_opened = False
            st.session_state.message_index = 0
            st.session_state.photo_index = 0
            st.session_state.countdown = 0
            st.session_state.opening = False
            st.rerun()


if __name__ == "__main__":
    if not os.environ.get("STREAMLIT_SERVER_PORT") and not os.environ.get("STREAMLIT_SERVER_HEADLESS"):
        script_path = Path(__file__).resolve()
        port = "8502"
        cmd = [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            str(script_path),
            "--server.headless",
            "true",
            "--server.port",
            port,
        ]
        print(f"Starting Streamlit gift page on http://localhost:{port}")
        subprocess.Popen(cmd, cwd=str(script_path.parent.parent))
        sys.exit(0)