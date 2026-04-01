import streamlit as st
from groq import Groq

# --- 1. CONFIGURAÇÃO VISUAL ---
st.set_page_config(page_title="Horus AI", page_icon="𓂀")

st.markdown("""
    <style>
    .stApp {
        background-image: url("https://wallpapercave.com/wp/wp6602331.jpg");
        background-size: cover;
    }
    /* Moldura Egípcia nas bordas */
    [data-testid="stVerticalBlock"] > div:first-child {
        border: 10px solid #D4AF37;
        padding: 20px;
        background-color: rgba(0,0,0,0.6);
    }
    /* Bolhas de conversa */
    .user-bubble { background-color: #007bff; color: white; border-radius: 15px; padding: 10px; float: right; width: 80%; margin-bottom: 10px; }
    .horus-bubble { background-color: #f0f0f0; color: black; border-radius: 15px; padding: 10px; float: left; width: 80%; margin-bottom: 10px; }
    .avatar { font-size: 20px; font-weight: bold; margin-bottom: 5px; }
    .clearfix { clear: both; }
    </style>
""", unsafe_allow_html=True)

# --- 2. LÓGICA DO CHAT ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Substitua pela sua chave real da Groq
client = Groq(api_key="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")

# Título
st.markdown("<h1 style='text-align: center; color: gold;'>𓂀 HORUS 𓂀</h1>", unsafe_allow_html=True)

# Mostrar mensagens com os Avatares
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f'<div class="user-bubble"><div class="avatar">𓂀 Usuário</div>{msg["content"]}</div><div class="clearfix"></div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="horus-bubble"><div class="avatar">𓀚 Horus</div>{msg["content"]}</div><div class="clearfix"></div>', unsafe_allow_html=True)

# Entrada de texto
if prompt := st.chat_input("Diga algo para o Horus..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Chamada para a IA
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.1-8b-instant",
    )
    
    resposta = chat_completion.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": resposta})
    st.rerun()