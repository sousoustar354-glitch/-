import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="مساعدي الذكي", page_icon="🤖")
st.title("🤖 مساعدي الذكي")

api_key = st.secrets.get("GEMINI_API_KEY") or st.text_input(
    "أدخلي مفتاح Gemini API Key هنا:", type="password"
)

if not api_key:
    st.warning("يرجى إدخال مفتاح API للبدء.")
    st.stop()

client = genai.Client(api_key=api_key)

system_instruction = (
    "أنت مساعد ذكي ودود ومفيد. أجب بوضوح وبساطة وباللغة العربية ما لم يُطلب غير ذلك."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("اكتبي سؤالك هنا...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    history = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part.from_text(text=m["content"])],
        )
        for m in st.session_state.messages
    ]

    with st.chat_message("assistant"):
        with st.spinner("جاري التفكير..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=history,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                ),
            )
            reply = response.text or "لم أتمكن من توليد رد."
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
