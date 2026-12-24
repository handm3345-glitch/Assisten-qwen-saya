import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Asisten Qwen", page_icon="✨", layout="centered")
st.title("✨ Asisten Pribadi Qwen")

# Ganti teks di bawah ini dengan API Key yang sudah kamu salin
API_KEY = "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" 

client = OpenAI(
    api_key=API_KEY,
    base_url="https://dashscope-intl.aliyuncs.com/compatible-mode/v1"
)

# Memori percakapan
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "Kamu adalah asisten pribadi yang ramah dan cerdas. Jawab selalu dalam bahasa Indonesia yang santai."}
    ]

# Menampilkan riwayat chat
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# Input dari pengguna
if prompt := st.chat_input("Ketik pesanmu di sini..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Respons dari AI
    with st.chat_message("assistant"):
        response = client.chat.completions.create(
            model="qwen-plus", 
            messages=st.session_state.messages,
            stream=True
        )
        full_response = st.write_stream(response)
        
    st.session_state.messages.append({"role": "assistant", "content": full_response})
