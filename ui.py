from youtube import build_agent
import streamlit as st

agent = build_agent()

st.set_page_config(
    page_title="Youtube Video Analysis",
    page_icon="📺",
    layout="centered",
    initial_sidebar_state="auto"
)
st.title("Youtube Video Analysis")

@st.cache_resource
def get_agent():
    return agent

video=st.text_input("Enter the youtube video url")
button=st.button("Analyze")
if button and video:
    with st.spinner("Analyzing the video..."):
        agent_response=agent.run(f"Analyze this video {video}")
        st.write(agent_response.content)
        

    
