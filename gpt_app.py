import streamlit as st
import g4f

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Free AI Terminal (G4F)",
    page_icon="🤖",
    layout="centered"
)

# --- DARK THEME STYLING ---
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    h1 { color: #58a6ff; text-align: center; }
    .stChatMessage { border-radius: 10px; }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1>🤖 Free AI Terminal (Powered by G4F)</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #8b949e;'>Termux & Streamlit Local AI Chatbot</p>", unsafe_allow_html=True)

# --- MODEL SELECTION ---
model_option = st.sidebar.selectbox(
    "Choose AI Model",
    ["gpt-4o", "gpt-4", "claude-3-sonnet", "llama-3-70b", "deepseek-coder"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 💡 Instructions:")
st.sidebar.write("1. Model select karo.\n2. Niche box me apna sawal likho.\n3. Free me unlimited chat karo!")

# --- CHAT HISTORY INITIALIZATION ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- USER INPUT ---
if prompt := st.chat_input("Apna sawal yahan type karo..."):
    # Add user message to state
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate Response from G4F
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown("⏳ *Thinking...*")
        
        try:
            # Preparing messages format for g4f
            formatted_messages = [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages]
            
            # Requesting response using g4f client
            response = g4f.ChatCompletion.create(
                model=model_option,
                messages=formatted_messages,
            )
            
            if response:
                message_placeholder.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
            else:
                message_placeholder.markdown("⚠️ Error: Model se response nahi mila. Dusra model try karein.")
                
        except Exception as e:
            error_msg = f"❌ Error: {str(e)}"
            message_placeholder.markdown(error_msg)

