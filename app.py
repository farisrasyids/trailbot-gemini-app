import streamlit as st
import google.generativeai as genai


st.set_page_config(page_title="TrailBot - Asisten Lari Trail", page_icon="⛰️", layout="wide")

st.markdown("""
    <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        /* Mengatur desain judul seperti di gambar */
        .main-title {
            font-size: 45px;
            font-weight: 800;
            text-align: center;
            margin-bottom: 5px;
            font-family: sans-serif;
        }
        .sub-title {
            text-align: center;
            color: #888888;
            margin-bottom: 40px;
            font-size: 16px;
        }
    </style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.subheader("⛰️ TrailBot")
    st.markdown("💬 **AI Chat**")
    st.markdown("📁 **Projects**")
    st.markdown("⚙️ **Settings**")
    st.divider()
    st.caption("Dalam Pengembangan -F")

st.markdown("<div class='main-title'>Welcome to TrailBot</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Teman ngobrol santai seputar trail running, gear, sampai event lari favoritmu!</div>", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    btn1 = st.button("⛰️ Rekomendasi Gunung", use_container_width=True)
    btn2 = st.button("🎒 Persiapan Gear", use_container_width=True)
with col2:
    btn3 = st.button("👟 Tips Sepatu", use_container_width=True)
    btn4 = st.button("🏃 Latihan Elevasi", use_container_width=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

if btn1: st.session_state.messages.append({"role": "user", "content": "Rekomendasi gunung dengan view bagus untuk trail running dong!"})
if btn2: st.session_state.messages.append({"role": "user", "content": "Apa saja perlengkapan wajib yang harus dibawa saat lari trail?"})
if btn3: st.session_state.messages.append({"role": "user", "content": "Gimana cara memilih sepatu trail running yang bagus?"})
if btn4: st.session_state.messages.append({"role": "user", "content": "Gimana sih cara latihan yang benar untuk rute tanjakan?"})

for msg in st.session_state.messages:
    avatar_icon = "🧗‍♂️" if msg["role"] == "user" else "🤖"
    with st.chat_message(msg["role"], avatar=avatar_icon):
        st.markdown(msg["content"])

user_input = st.chat_input("Tanya apa saja seputar lari di gunung...")

input_aktif = user_input or (btn1 or btn2 or btn3 or btn4)

if input_aktif:
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user", avatar="🧗‍♂️"):
            st.markdown(user_input)
    
    genai.configure(api_key="ISI_API_KEY_KAMU_DISINI")
    system_instruction = """
    Kamu adalah TrailBot, asisten virtual ahli lari trail (trail running). 
    Gaya bahasamu santai, energik, dan penuh semangat (gunakan emoji). 
    Kamu sangat paham tentang teknik lari elevasi, keindahan pemandangan gunung, 
    perlengkapan lari, hingga info event lokal seperti Siksorogo Ring of Lawu 
    (yang memiliki kategori jarak 5, 10, 21, dan 100), maupun event internasional. 
    Berikan jawaban yang suportif dan memotivasi pelari!
    """
    model = genai.GenerativeModel(model_name="gemini-2.5-flash", system_instruction=system_instruction)

    with st.chat_message("assistant", avatar="🤖"):
        try:
            history = [{"role": "user" if m["role"] == "user" else "model", "parts": [m["content"]]} for m in st.session_state.messages[:-1]]
            chat = model.start_chat(history=history)
            
            pesan_terakhir = st.session_state.messages[-1]["content"]
            response = chat.send_message(pesan_terakhir)
            
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
            
            if not user_input:
                st.rerun()
                
        except Exception as e:
            st.error(f"Waduh, ada error nih. Detail error: {e}")



#_Punya_FARIS_RASYID_S_@2026-------ygy