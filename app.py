"""
Streamlit Web Interface for Thoughtful AI Customer Support Agent
"""

import streamlit as st
from agent import ThoughtfulAIAgent
import time


# Page configuration
st.set_page_config(
    page_title="Thoughtful AI Support",
    page_icon="🤖",
    layout="centered"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .stChatMessage {
        padding: 1rem;
        border-radius: 0.5rem;
    }
    .confidence-badge {
        display: inline-block;
        padding: 0.25rem 0.5rem;
        border-radius: 0.25rem;
        font-size: 0.875rem;
        font-weight: 600;
    }
    .high-confidence {
        background-color: #d4edda;
        color: #155724;
    }
    .medium-confidence {
        background-color: #fff3cd;
        color: #856404;
    }
    .low-confidence {
        background-color: #f8d7da;
        color: #721c24;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_agent():
    """Load and cache the AI agent."""
    try:
        return ThoughtfulAIAgent()
    except Exception as e:
        st.error(f"Failed to initialize agent: {str(e)}")
        return None


def get_confidence_badge(confidence: float) -> str:
    """Generate HTML for confidence badge."""
    if confidence >= 0.7:
        badge_class = "high-confidence"
        label = "High Confidence"
    elif confidence >= 0.5:
        badge_class = "medium-confidence"
        label = "Medium Confidence"
    else:
        badge_class = "low-confidence"
        label = "Low Confidence"
    
    return f'<span class="confidence-badge {badge_class}">{label} ({confidence:.0%})</span>'


def main():
    """Main application function."""
    
    # Header
    st.markdown('<div class="main-header">🤖 Thoughtful AI Support Agent</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-header">Ask me anything about Thoughtful AI\'s automation agents!</div>',
        unsafe_allow_html=True
    )
    
    # Initialize agent
    agent = load_agent()
    
    if agent is None:
        st.error("Failed to load the support agent. Please check your setup.")
        return
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
        # Add welcome message
        st.session_state.messages.append({
            "role": "assistant",
            "content": "👋 Hello! I'm the Thoughtful AI support assistant. I can help you learn about our automation agents including EVA, CAM, and PHIL. What would you like to know?",
            "matched": True
        })
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            
            # Show confidence and matched question for assistant messages
            if message["role"] == "assistant" and "confidence" in message:
                col1, col2 = st.columns([3, 1])
                with col2:
                    st.markdown(
                        get_confidence_badge(message["confidence"]),
                        unsafe_allow_html=True
                    )
                if message.get("matched") and "matched_question" in message:
                    with st.expander("📋 Matched Question"):
                        st.caption(message["matched_question"])
    
    # Chat input
    if prompt := st.chat_input("Type your question here..."):
        # Add user message to chat
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get agent response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response_data = agent.get_response(prompt)
                time.sleep(0.3)  # Small delay for better UX
            
            st.markdown(response_data['response'])
            
            # Show confidence badge
            if 'confidence' in response_data:
                col1, col2 = st.columns([3, 1])
                with col2:
                    st.markdown(
                        get_confidence_badge(response_data['confidence']),
                        unsafe_allow_html=True
                    )
            
            # Show matched question if available
            if response_data.get('matched') and 'matched_question' in response_data:
                with st.expander("📋 Matched Question"):
                    st.caption(response_data['matched_question'])
        
        # Add assistant response to chat history
        st.session_state.messages.append({
            "role": "assistant",
            "content": response_data['response'],
            "confidence": response_data.get('confidence', 0.0),
            "matched": response_data.get('matched', False),
            "matched_question": response_data.get('matched_question', '')
        })
    
    # Sidebar with information
    with st.sidebar:
        st.header("ℹ️ About")
        st.markdown("""
        This AI agent can answer questions about:
        
        - **EVA**: Eligibility Verification Agent
        - **CAM**: Claims Processing Agent
        - **PHIL**: Payment Posting Agent
        - Benefits of Thoughtful AI's agents
        
        ### How it works
        The agent uses semantic similarity matching to find the most relevant answer from our knowledge base.
        
        ### Try asking:
        - "What does EVA do?"
        - "Tell me about CAM"
        - "How does PHIL work?"
        - "What are the benefits?"
        """)
        
        if st.button("🔄 Clear Chat History"):
            st.session_state.messages = []
            st.rerun()
        
        st.markdown("---")
        st.caption("Built with Streamlit & Sentence Transformers")


if __name__ == "__main__":
    main()

