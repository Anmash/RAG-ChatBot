import requests
from langchain.tools import tool
from app.rag.retriever import HybridRetriever

_rag_retriever = None  # Initialize RAG only when needed

@tool
def sum_numbers(a: float, b: float) -> float:
    """Add two numbers and return their sum."""
    return a + b

@tool
def search_knowledge_base(query: str) -> str:
    """Search company PDF documents for factual information."""
    global _rag_retriever
    if _rag_retriever is None:
        _rag_retriever = HybridRetriever()  # Build the existing retrieval pipeline
    documents = _rag_retriever.retrieve(query)  # Hybrid search + FlashRank reranking
    if not documents:
        return "No relevant information found in the knowledge base."
    return HybridRetriever.format_context(documents)  # Format chunks with sources

@tool
def get_weather(city: str) -> str:
    """Get current weather conditions for a city using Open-Meteo."""
    try:
        geo_response = requests.get("https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city, "count": 1, "language": "en"},timeout=10,)
        geo_response.raise_for_status()
        locations = geo_response.json().get("results", [])
        if not locations:
            return f"Could not find the location: {city}"
        location = locations[0]
        # Fetch current weather for the resolved coordinates
        weather_response = requests.get("https://api.open-meteo.com/v1/forecast",
            params={"latitude": location["latitude"],"longitude": location["longitude"],
                "current": (
                    "temperature_2m,relative_humidity_2m,"
                    "apparent_temperature,wind_speed_10m,weather_code"
                ),
                "timezone": "auto",
            },timeout=10,
        )
        weather_response.raise_for_status()
        current = weather_response.json()["current"]

        return (
            f"Weather for {location['name']}, {location.get('country', '')}: "
            f"Temperature {current['temperature_2m']}°C, "
            f"feels like {current['apparent_temperature']}°C, "
            f"humidity {current['relative_humidity_2m']}%, "
            f"wind speed {current['wind_speed_10m']} km/h, "
            f"weather code {current['weather_code']}. "
            f"Observation time: {current['time']}. "
            "Weather data: Open-Meteo."
        )

    except (requests.RequestException, KeyError, ValueError) as exc:
        return f"Weather lookup failed: {exc}"
