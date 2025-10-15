"""
Test script for Thoughtful AI Customer Support Agent
Validates core functionality and error handling
"""

from agent import ThoughtfulAIAgent
import json


def print_test_header(test_name: str):
    """Print test section header."""
    print("\n" + "=" * 70)
    print(f"TEST: {test_name}")
    print("=" * 70)


def print_result(passed: bool, message: str):
    """Print test result."""
    status = "✅ PASS" if passed else "❌ FAIL"
    print(f"{status}: {message}")


def test_initialization():
    """Test agent initialization."""
    print_test_header("Agent Initialization")
    
    try:
        agent = ThoughtfulAIAgent()
        print_result(True, "Agent initialized successfully")
        print_result(True, f"Loaded {len(agent.qa_data)} Q&A pairs")
        return agent
    except Exception as e:
        print_result(False, f"Failed to initialize agent: {str(e)}")
        return None


def test_exact_match(agent: ThoughtfulAIAgent):
    """Test exact question matching."""
    print_test_header("Exact Question Matching")
    
    test_question = "What does the eligibility verification agent (EVA) do?"
    response = agent.get_response(test_question)
    
    passed = (
        response['matched'] and 
        'EVA automates' in response['response'] and
        response['confidence'] > 0.9
    )
    
    print(f"Question: {test_question}")
    print(f"Response: {response['response'][:100]}...")
    print(f"Confidence: {response['confidence']:.2%}")
    print_result(passed, "Exact match with high confidence")


def test_similar_match(agent: ThoughtfulAIAgent):
    """Test similar question matching."""
    print_test_header("Similar Question Matching")
    
    test_cases = [
        "What is EVA?",
        "Tell me about the claims agent",
        "How does payment posting work?",
        "What can Thoughtful AI agents do?"
    ]
    
    for question in test_cases:
        response = agent.get_response(question)
        passed = response['matched'] and response['confidence'] >= 0.5
        
        print(f"\nQuestion: {question}")
        print(f"Matched: {response.get('matched_question', 'N/A')[:60]}...")
        print(f"Confidence: {response['confidence']:.2%}")
        print_result(passed, f"Found match for: {question}")


def test_fallback(agent: ThoughtfulAIAgent):
    """Test fallback for unrelated questions."""
    print_test_header("Fallback Response")
    
    test_cases = [
        "What's the weather today?",
        "How do I cook pasta?",
        "Tell me a joke"
    ]
    
    for question in test_cases:
        response = agent.get_response(question)
        passed = (
            not response['matched'] and
            'specifically trained' in response['response']
        )
        
        print(f"\nQuestion: {question}")
        print(f"Matched: {response['matched']}")
        print(f"Confidence: {response['confidence']:.2%}")
        print_result(passed, f"Proper fallback for: {question}")


def test_edge_cases(agent: ThoughtfulAIAgent):
    """Test edge cases and error handling."""
    print_test_header("Edge Cases & Error Handling")
    
    # Empty string
    response = agent.get_response("")
    passed = 'Please ask' in response['response']
    print_result(passed, "Handles empty string")
    
    # Whitespace only
    response = agent.get_response("   ")
    passed = 'Please ask' in response['response']
    print_result(passed, "Handles whitespace-only input")
    
    # Very long question
    long_question = "What " * 100 + "does EVA do?"
    response = agent.get_response(long_question)
    passed = 'response' in response
    print_result(passed, "Handles very long input")
    
    # Special characters
    response = agent.get_response("What does EVA do??? !!!")
    passed = response['matched']
    print_result(passed, "Handles special characters")


def test_all_predefined_questions(agent: ThoughtfulAIAgent):
    """Test that all predefined questions are properly loaded."""
    print_test_header("Predefined Questions Coverage")
    
    for i, qa in enumerate(agent.qa_data, 1):
        response = agent.get_response(qa['question'])
        passed = response['matched'] and response['confidence'] > 0.95
        
        print(f"\n{i}. {qa['question'][:60]}...")
        print(f"   Confidence: {response['confidence']:.2%}")
        print_result(passed, f"Q{i} matches correctly")


def main():
    """Run all tests."""
    print("\n" + "=" * 70)
    print("Thoughtful AI Agent - Test Suite".center(70))
    print("=" * 70)
    
    # Initialize agent
    agent = test_initialization()
    if not agent:
        print("\n❌ Cannot proceed with tests - agent initialization failed")
        return
    
    # Run all tests
    test_exact_match(agent)
    test_similar_match(agent)
    test_fallback(agent)
    test_edge_cases(agent)
    test_all_predefined_questions(agent)
    
    print("\n" + "=" * 70)
    print("Test Suite Complete".center(70))
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()

