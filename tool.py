from google.adk.tools import FunctionTool
from typing import Literal

def get_sustainability_score(transport_mode: Literal["flight", "train", "bus", "car"]) -> str:
    """
    Calculates a sustainability score for a given mode of transport.
    
    This function simulates a real API call to a service like the
    Google Travel Impact Model API.
    
    Args:
        transport_mode: The mode of transport to analyze.
    
    Returns:
        A text description of the sustainability score.
    """
    scores = {
        "flight": "a high carbon footprint. Consider alternative transport.",
        "train": "a low carbon footprint. Excellent choice!",
        "bus": "a low carbon footprint. A good choice!",
        "car": "a moderate carbon footprint, especially for long distances."
    }
    
    return f"The selected transport has {scores.get(transport_mode, 'an unknown carbon footprint.')}"