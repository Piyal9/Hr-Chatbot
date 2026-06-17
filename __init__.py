"""
Chatbot Package for Customer Support
This package handles intent classification, knowledge base management,
and response generation for the customer support chatbot.
"""

from .intent_handler import IntentHandler
from .knowledge_base import KnowledgeBase
from .response_generator import ResponseGenerator

__all__ = ['IntentHandler', 'KnowledgeBase', 'ResponseGenerator']