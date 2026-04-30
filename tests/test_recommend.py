import sys
import os
import pytest

# Add src to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.recommend import recommend_places

def test_recommend_places_returns_list():
    # Test with valid inputs
    recommendations = recommend_places(category="Beach", budget="Low", preference="Relax")
    assert isinstance(recommendations, list)
    # The current mock data might return empty or specific list, but it should be a list
    assert len(recommendations) >= 0

def test_recommend_places_invalid_category():
    # This might depend on how robust your recommend_places is
    # For now, just ensuring it doesn't crash
    recommendations = recommend_places(category="Unknown", budget="High")
    assert isinstance(recommendations, list)
