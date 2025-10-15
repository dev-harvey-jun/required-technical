"""
Thoughtful AI Customer Support Agent
Handles question matching and response generation
"""

import json
from typing import Dict, List, Tuple, Optional
from sentence_transformers import SentenceTransformer
import numpy as np


class ThoughtfulAIAgent:
    """AI Agent for answering questions about Thoughtful AI products."""
    
    def __init__(self, data_path: str = "data.json", similarity_threshold: float = 0.5):
        """
        Initialize the agent with predefined Q&A data.
        
        Args:
            data_path: Path to JSON file containing questions and answers
            similarity_threshold: Minimum similarity score to use predefined answer
        """
        self.similarity_threshold = similarity_threshold
        self.qa_data = self._load_data(data_path)
        
        # Load lightweight sentence transformer model for semantic similarity
        try:
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            self.question_embeddings = self._encode_questions()
        except Exception as e:
            raise RuntimeError(f"Failed to load embedding model: {str(e)}")
    
    def _load_data(self, data_path: str) -> List[Dict[str, str]]:
        """Load Q&A data from JSON file."""
        try:
            with open(data_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('questions', [])
        except FileNotFoundError:
            raise FileNotFoundError(f"Data file not found: {data_path}")
        except json.JSONDecodeError:
            raise ValueError(f"Invalid JSON format in: {data_path}")
    
    def _encode_questions(self) -> np.ndarray:
        """Encode all predefined questions into embeddings."""
        questions = [qa['question'] for qa in self.qa_data]
        return self.model.encode(questions, convert_to_numpy=True)
    
    def _find_best_match(self, user_question: str) -> Tuple[Optional[Dict], float]:
        """
        Find the best matching question from predefined data.
        
        Args:
            user_question: The user's input question
            
        Returns:
            Tuple of (best matching Q&A dict, similarity score)
        """
        # Encode user question
        user_embedding = self.model.encode([user_question], convert_to_numpy=True)
        
        # Calculate cosine similarity with all predefined questions
        similarities = np.dot(self.question_embeddings, user_embedding.T).flatten()
        similarities = similarities / (
            np.linalg.norm(self.question_embeddings, axis=1) * 
            np.linalg.norm(user_embedding)
        )
        
        # Find best match
        best_idx = np.argmax(similarities)
        best_score = similarities[best_idx]
        
        if best_score >= self.similarity_threshold:
            return self.qa_data[best_idx], float(best_score)
        
        return None, float(best_score)
    
    def _generate_fallback_response(self, user_question: str) -> str:
        """
        Generate a fallback response for questions not in the predefined dataset.
        
        Args:
            user_question: The user's input question
            
        Returns:
            A generic helpful response
        """
        return (
            "I'm specifically trained to answer questions about Thoughtful AI's automation agents. "
            "I can help you with information about:\n\n"
            "• Eligibility Verification Agent (EVA)\n"
            "• Claims Processing Agent (CAM)\n"
            "• Payment Posting Agent (PHIL)\n"
            "• Benefits of using Thoughtful AI's agents\n\n"
            "Could you please ask a question about these topics, or would you like a general overview "
            "of Thoughtful AI's agents?"
        )
    
    def get_response(self, user_question: str) -> Dict[str, any]:
        """
        Get a response to the user's question.
        
        Args:
            user_question: The user's input question
            
        Returns:
            Dictionary containing response, confidence score, and match status
        """
        if not user_question or not user_question.strip():
            return {
                'response': "Please ask me a question about Thoughtful AI's agents!",
                'confidence': 0.0,
                'matched': False
            }
        
        try:
            best_match, confidence = self._find_best_match(user_question.strip())
            
            if best_match:
                return {
                    'response': best_match['answer'],
                    'confidence': confidence,
                    'matched': True,
                    'matched_question': best_match['question']
                }
            else:
                return {
                    'response': self._generate_fallback_response(user_question),
                    'confidence': confidence,
                    'matched': False
                }
        except Exception as e:
            return {
                'response': f"I encountered an error processing your question. Please try again. Error: {str(e)}",
                'confidence': 0.0,
                'matched': False,
                'error': str(e)
            }

