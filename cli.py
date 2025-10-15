"""
CLI Interface for Thoughtful AI Customer Support Agent
Simple command-line alternative to the Streamlit web interface
"""

from agent import ThoughtfulAIAgent
import sys


def print_banner():
    """Print welcome banner."""
    print("=" * 60)
    print("🤖 Thoughtful AI Customer Support Agent".center(60))
    print("=" * 60)
    print("\nAsk me questions about Thoughtful AI's automation agents!")
    print("Type 'quit' or 'exit' to end the conversation.\n")


def print_response(response_data: dict):
    """Print agent response with formatting."""
    print("\n" + "─" * 60)
    print("🤖 Agent:", response_data['response'])
    
    if 'confidence' in response_data:
        confidence = response_data['confidence']
        confidence_str = f"{confidence:.1%}"
        
        if confidence >= 0.7:
            emoji = "✅"
            level = "High"
        elif confidence >= 0.5:
            emoji = "⚠️"
            level = "Medium"
        else:
            emoji = "❌"
            level = "Low"
        
        print(f"\n{emoji} Confidence: {level} ({confidence_str})")
        
        if response_data.get('matched') and 'matched_question' in response_data:
            print(f"📋 Matched: \"{response_data['matched_question']}\"")
    
    print("─" * 60 + "\n")


def main():
    """Main CLI loop."""
    print_banner()
    
    # Initialize agent
    try:
        print("Loading AI agent...")
        agent = ThoughtfulAIAgent()
        print("✓ Agent ready!\n")
    except Exception as e:
        print(f"❌ Error initializing agent: {str(e)}")
        sys.exit(1)
    
    # Main conversation loop
    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()
            
            # Check for exit commands
            if user_input.lower() in ['quit', 'exit', 'bye', 'goodbye']:
                print("\n👋 Thank you for using Thoughtful AI Support! Goodbye!\n")
                break
            
            # Skip empty input
            if not user_input:
                continue
            
            # Get and display response
            response_data = agent.get_response(user_input)
            print_response(response_data)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!\n")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")


if __name__ == "__main__":
    main()

