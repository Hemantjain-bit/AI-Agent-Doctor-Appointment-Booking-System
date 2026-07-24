import streamlit as st
import pandas as pd
import os
from langchain_core.messages import HumanMessage, AIMessage
from appointment_agent import compiled_app 

# --- Page Config ---
st.set_page_config(
    page_title="Dr. AI | Appointment System", 
    page_icon="👨‍⚕️", 
    layout="wide"
)

# --- Custom CSS for "Premium" Feel ---
st.markdown("""
<style>
    .stChatMessage {
        border-radius: 10px;
        padding: 10px;
    }
    .stButton button {
        border-radius: 20px;
        width: 100%;
    }
    h1 {
        color: #2e86de;
    }
</style>
""", unsafe_allow_html=True)

# --- Sidebar: Admin Dashboard ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3304/3304567.png", width=100)
    st.title("Admin Panel")
    st.markdown("---")
    
    st.subheader("📊 Live Bookings")
    
    file_path = 'patient_bookings.csv'
    if os.path.exists(file_path):
        try:
            df = pd.read_csv(file_path)
            st.dataframe(df, hide_index=True, use_container_width=True)
            
            # Download Button
            with open(file_path, "rb") as file:
                st.download_button(
                    label="📥 Download CSV",
                    data=file,
                    file_name="patient_bookings.csv",
                    mime="text/csv"
                )
            st.success(f"Total Bookings: {len(df)}")
        except Exception as e:
            st.error(f"Error loading data: {e}")
    else:
        st.info("No bookings yet.")

    st.markdown("---")
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

# --- Main Chat Interface ---
st.title("💬 Book Your Appointment")
st.markdown("Welcome! Please tell me your **Name**, **Date**, and **Time** to get started.")

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append(AIMessage(content="Hello! I am Dr. AI's assistant. How can I help you today?"))

# Display Messages
for message in st.session_state.messages:
    if message.content:
        role = "user" if isinstance(message, HumanMessage) else "assistant"
        with st.chat_message(role):
            st.markdown(message.content)

# Chat Input
if prompt := st.chat_input("Type here..."):
    
    # 1. User Message
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Agent Processing
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown("🧠 *Thinking...*")
        
        try:
            # Run LangGraph
            stream_output = compiled_app.stream({"messages": st.session_state.messages})
            final_response = None
            
            for step in stream_output:
                if step.get('agent'):
                    final_response = step['agent']['messages'][-1]
                if step.get('execute_tool_and_end'):
                    final_response = step['execute_tool_and_end']['messages'][-1]

            if final_response:
                message_placeholder.markdown(final_response.content)
                st.session_state.messages.append(final_response)
                
                # Check for success to trigger confetti
                if "Booking Confirmed" in final_response.content:
                    st.balloons()
                    st.toast("Appointment Saved successfully!", icon="✅")

        except Exception as e:
            message_placeholder.error(f"An error occurred: {e}")