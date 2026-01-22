import streamlit as st
import requests
from streamlit_mic_recorder import speech_to_text

st.set_page_config(page_title="EchoFlow AI Coach", page_icon="🎤")
st.title("🎤 EchoFlow English Coach")

st.markdown("""
1. **Listen** to your daily topic on Discord.
2. **Record** your response below.
3. **Analyze** your performance immediately.
""")

# The "Recorder" Button
text = speech_to_text(
    language='en', 
    start_prompt="Record Response", 
    stop_prompt="Stop & Analyze", 
    key='STT'
)

if text:
    st.info(f"**What you said:** {text}")
    
    # Updated to your local n8n Webhook URL
    WEBHOOK_URL = "http://localhost:5678/webhook-test/english-feedback"
    
    with st.spinner("AI is grading your performance..."):
        try:
            response = requests.post(WEBHOOK_URL, json={"transcript": text})
            if response.status_code == 200:
                data = response.json()
                
                # Robust check: if n8n sends a list, we take the first item
                # No [0] needed anymore because n8n is doing it for you
                result = data.get('text', 'No feedback received.')
                
                st.success("### AI Feedback")
                st.write(result)
            else:
                st.error(f"Error: {response.status_code}")
        except Exception as e:
            st.error(f"Connection failed: {str(e)}")

st.divider()
st.caption("Developed by a CS Student | Powered by n8n & Groq")