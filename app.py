
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="Roshini A - AI Interview Assistant",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "roshini_intro_played" not in st.session_state:
    st.session_state.roshini_intro_played = False

if not st.session_state.roshini_intro_played:
    st.html("""
    <style>
    #roshini-intro {
        position: fixed;
        inset: 0;
        z-index: 999999;
        background: radial-gradient(circle at center, #4a1730 0%, #1b0712 55%, #080208 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
        animation: roshiniSceneOut 1.3s ease 7.8s forwards;
    }

    .roshini-center {
        position: relative;
        z-index: 5;
        text-align: center;
        opacity: 0;
        animation: roshiniReveal 1.8s ease 2.2s forwards;
    }

    .roshini-title {
        color: #ffd0e2;
        font-family: Georgia, serif;
        font-size: clamp(30px, 6vw, 68px);
        font-weight: 700;
        letter-spacing: 4px;
        text-shadow: 0 0 18px #ff4f91, 0 0 42px #b51d5d;
    }

    .roshini-subtitle {
        color: #ffc1d8;
        font-family: Georgia, serif;
        font-size: clamp(12px, 2vw, 17px);
        letter-spacing: 4px;
        margin-top: 20px;
    }

    .roshini-flower {
        position: absolute;
        z-index: 2;
        font-size: clamp(30px, 4vw, 52px);
        filter: drop-shadow(0 0 12px #ff6fae);
        animation: roshiniBloom 4s ease-in-out infinite;
    }

    .rf1 { top: 12%; left: 14%; animation-delay: .2s; }
    .rf2 { top: 16%; right: 14%; animation-delay: 1s; }
    .rf3 { bottom: 13%; left: 17%; animation-delay: 1.5s; }
    .rf4 { bottom: 12%; right: 16%; animation-delay: .7s; }
    .rf5 { top: 43%; left: 6%; animation-delay: 2s; }
    .rf6 { top: 43%; right: 6%; animation-delay: 1.2s; }

    .roshini-petal {
        position: absolute;
        top: -50px;
        z-index: 1;
        font-size: 20px;
        opacity: .85;
        animation: roshiniPetalFall linear infinite;
    }

    .rp1 { left: 8%; animation-duration: 7s; }
    .rp2 { left: 22%; animation-duration: 9s; animation-delay: 1s; }
    .rp3 { left: 38%; animation-duration: 6.5s; animation-delay: 2s; }
    .rp4 { left: 55%; animation-duration: 8s; animation-delay: .5s; }
    .rp5 { left: 72%; animation-duration: 10s; animation-delay: 1.4s; }
    .rp6 { left: 88%; animation-duration: 7.5s; animation-delay: 2.5s; }

    .roshini-heart {
        margin-top: 24px;
        color: #ff5c9d;
        font-size: 27px;
        text-shadow: 0 0 18px #ff3d8b;
        animation: roshiniHeartBeat 1.5s ease-in-out infinite;
    }

    .roshini-cursor-flower {
        position: fixed;
        z-index: 999998;
        pointer-events: none;
        color: #ff9fc5;
        font-size: 17px;
        text-shadow: 0 0 10px #ff4f91;
        transition: opacity .8s ease, transform .8s ease;
    }

    @keyframes roshiniReveal {
        from { opacity: 0; transform: translateY(30px) scale(.72); }
        to { opacity: 1; transform: translateY(0) scale(1); }
    }

    @keyframes roshiniBloom {
        0%, 100% { transform: translateY(0) rotate(-10deg) scale(.9); }
        50% { transform: translateY(-24px) rotate(12deg) scale(1.18); }
    }

    @keyframes roshiniPetalFall {
        0% { transform: translateY(-10vh) rotate(0deg); opacity: 0; }
        15% { opacity: .9; }
        100% { transform: translateY(110vh) rotate(360deg); opacity: 0; }
    }

    @keyframes roshiniHeartBeat {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.25); }
    }

    @keyframes roshiniSceneOut {
        to { opacity: 0; visibility: hidden; pointer-events: none; }
    }
    </style>

    <div id="roshini-intro">
        <div class="roshini-flower rf1">🌸</div>
        <div class="roshini-flower rf2">🌹</div>
        <div class="roshini-flower rf3">🌺</div>
        <div class="roshini-flower rf4">🌷</div>
        <div class="roshini-flower rf5">💐</div>
        <div class="roshini-flower rf6">🌸</div>

        <div class="roshini-petal rp1">🌸</div>
        <div class="roshini-petal rp2">🌷</div>
        <div class="roshini-petal rp3">🌹</div>
        <div class="roshini-petal rp4">🌸</div>
        <div class="roshini-petal rp5">🌺</div>
        <div class="roshini-petal rp6">🌷</div>

        <div class="roshini-center">
            <div class="roshini-title">WELCOME<br>ROSHINI"S TECH WORLD</div>
            <div class="roshini-subtitle">A LITTLE WORLD BLOOMING WITH BEAUTY</div>
            <div class="roshini-heart">♥</div>
        </div>
    </div>

    <script>
    (() => {
        const doc = window.parent.document;
        if (doc.getElementById("roshini-flower-listener")) return;

        const marker = doc.createElement("div");
        marker.id = "roshini-flower-listener";
        marker.style.display = "none";
        doc.body.appendChild(marker);

        doc.addEventListener("mousemove", function(e) {
            if (Math.random() > 0.28) return;
            const flower = doc.createElement("span");
            flower.className = "roshini-cursor-flower";
            flower.textContent = ["✿", "❀", "✧", "🌸"][Math.floor(Math.random() * 4)];
            flower.style.left = e.clientX + "px";
            flower.style.top = e.clientY + "px";
            doc.body.appendChild(flower);
            requestAnimationFrame(() => {
                flower.style.opacity = "0";
                flower.style.transform = "translateY(-24px) scale(.35) rotate(35deg)";
            });
            setTimeout(() => flower.remove(), 850);
        });

        setTimeout(() => doc.getElementById("roshini-intro")?.remove(), 9200);
    })();
    </script>
    """, unsafe_allow_javascript=True)

    st.session_state.roshini_intro_played = True

else:
    st.html("""
    <script>
    (() => {
        const doc = window.parent.document;
        if (doc.getElementById("roshini-flower-listener")) return;
        const marker = doc.createElement("div");
        marker.id = "roshini-flower-listener";
        marker.style.display = "none";
        doc.body.appendChild(marker);
        doc.addEventListener("mousemove", function(e) {
            if (Math.random() > 0.28) return;
            const flower = doc.createElement("span");
            flower.textContent = ["✿", "❀", "✧"][Math.floor(Math.random() * 3)];
            flower.style.cssText = "position:fixed;z-index:999998;pointer-events:none;color:#ff9fc5;font-size:17px;text-shadow:0 0 10px #ff4f91;transition:all .8s ease;left:" + e.clientX + "px;top:" + e.clientY + "px";
            doc.body.appendChild(flower);
            requestAnimationFrame(() => { flower.style.opacity = "0"; flower.style.transform = "translateY(-24px) scale(.35) rotate(35deg)"; });
            setTimeout(() => flower.remove(), 850);
        });
    })();
    </script>
    """, unsafe_allow_javascript=True)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;600;700;800&family=Rajdhani:wght@500;600;700&display=swap');

.stApp {
    background: radial-gradient(ellipse at top, #3b1428 0%, #170811 48%, #090309 100%);
    color: #f4dce7;
    font-family: 'Rajdhani', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #2a0d1b, #10050b);
    border-right: 1px solid #71304d;
}

h1, h2, h3 {
    color: #ff8fbd !important;
    font-family: 'Orbitron', sans-serif !important;
    text-shadow: 0 0 6px #ff4f9144;
}

p, label {
    color: #f4dce7;
}

.stSelectbox {
    position: relative;
    z-index: 2;
    transition: transform .35s ease, filter .35s ease;
}

.stSelectbox:hover {
    transform: perspective(700px) translateZ(35px) scale(1.045);
    filter: brightness(1.12);
    z-index: 10;
}

.stSelectbox div[data-baseweb="select"] {
    border: 1px solid #a44770;
    border-radius: 10px;
    transition: all .35s ease;
}

.stSelectbox:hover div[data-baseweb="select"] {
    border-color: #ff6fae;
    box-shadow: 0 5px 18px #ff4f9133;
}

.stButton > button {
    background: linear-gradient(100deg, #6e173b, #a62b5d);
    color: #fff0f7 !important;
    border: 1px solid #d85c91;
    border-radius: 10px;
    font-family: 'Orbitron', sans-serif;
    font-weight: 700;
    width: 100%;
    transition: all .3s ease;
}

.stButton > button:hover {
    background: #c23d78;
    transform: scale(1.025);
    box-shadow: 0 4px 18px #ff4f9144;
}

[data-testid="stExpander"] {
    background: #2a1020;
    border: 1px solid #71304d;
    border-radius: 12px;
}

[data-testid="stRadio"] label {
    color: #ffd0e2 !important;
}

[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea {
    border: 1px solid #71304d;
    border-radius: 9px;
}

hr {
    border-color: #71304d;
}

.footer {
    text-align: center;
    color: #ffb6d2;
    font-family: 'Orbitron', sans-serif;
    letter-spacing: 2px;
    line-height: 2;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("<h1 style='text-align:center'> 🌸 ROSHINI A</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:#ff8fbd'>PROFILE SPACE</p>", unsafe_allow_html=True)
    st.markdown("---")

    with st.expander("👤 MY PROFILE", expanded=True):
        name = st.text_input("Name", "Roshini A")
        year = st.text_input("Year", "3rd Year B.Tech")
        college = st.text_input("College", "Sethu Institute of Technology")
        intro = st.text_area(
            "Self Introduction",
            "I am a student passionate about Artificial Intelligence, Machine Learning and technology."
        )

    with st.expander("💻 PROJECT DESCRIPTION", expanded=False):
        project = st.text_area(
            "Project Description",
            "Roshini A AI Interview Assistant is an AI-powered interview preparation platform that generates personalized interview questions based on job role and difficulty level."
        )

    st.markdown("---")
    st.markdown("<h3 style='text-align:center'>🌸 BLOOMING ONLINE</h3>", unsafe_allow_html=True)
    st.caption("POWERED BY GROQ AI 🌷")

st.markdown("""
<h2 style="text-align:center">
🌸 ROSHINI A AI INTERVIEW ASSISTANT 🌸
</h2>
""", unsafe_allow_html=True)

st.markdown("<p style='text-align:center'>Created for Roshini A</p>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    role = st.selectbox(
        "🎯 SELECT JOB ROLE",
        [
            "Python Developer",
            "Java Developer",
            "Data Analyst",
            "Full Stack Developer"
        ]
    )

with col2:
    difficulty = st.selectbox(
        "📊 SELECT DIFFICULTY",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

st.markdown("---")

model_choice = st.radio(
    "🤖 SELECT AI MODEL",
    [
        "OpenAI GPT-OSS 120B",
        "OpenAI GPT-OSS 20B",
        "Qwen 3 32B"
    ],
    horizontal=True
)

model_mapping = {
    "OpenAI GPT-OSS 120B": "openai/gpt-oss-120b",
    "OpenAI GPT-OSS 20B": "openai/gpt-oss-20b",
    "Qwen 3 32B": "qwen/qwen3-32b"
}

selected_model = model_mapping[model_choice]

st.markdown("---")

if st.button("🚀 GENERATE INTERVIEW QUESTIONS"):
    try:
        key = st.secrets["GROQ_API_KEY"]
        client = Groq(api_key=key)

        prompt = f"""
Candidate Name: {name}
Education: {year}
College: {college}
Self Introduction: {intro}
Project Description: {project}

Job Role: {role}
Difficulty Level: {difficulty}

Generate exactly 5 professional interview questions.

Beginner:
Ask fundamental concepts and basic technical questions.

Intermediate:
Ask practical questions, coding questions and problem-solving questions.

Advanced:
Ask complex technical concepts, system design, architecture and optimization questions.

Include technical and scenario-based questions.
Number every question clearly.
Do not provide answers.
Make all questions relevant to the selected role and difficulty.
"""

        with st.spinner("ROSHINI AI IS GENERATING YOUR QUESTIONS..."):
            response = client.chat.completions.create(
                model=selected_model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional technical interviewer with 10 years of experience."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7
            )

            output = response.choices[0].message.content

        st.success("INTERVIEW QUESTIONS GENERATED SUCCESSFULLY!")
        st.subheader("🧠 YOUR INTERVIEW QUESTIONS")
        st.markdown(output)

        st.markdown("---")
        st.write("Candidate:", name)
        st.write("Job Role:", role)
        st.write("Difficulty:", difficulty)
        st.write("Selected Model:", model_choice)

    except KeyError:
        st.error("GROQ_API_KEY is missing. Please check Streamlit Secrets.")

    except Exception as e:
        st.error(f"AI ERROR: {e}")

st.markdown("---")

st.markdown("""
<div class="footer">
🌷 ROSHINI A • AI WORLD 🌷<br>
LEARN • BLOOM • SHINE
</div>
""", unsafe_allow_html=True)
