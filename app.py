from fastapi import FastAPI
from google import genai   # requires google-genai package
from pydantic import BaseModel
import uvicorn
import os

app = FastAPI()

# Initialize Gemini client
client=genai.Client(api_key=os.environ["GEMINI_API_KEY"])

@app.get("/plan_trip")
def plan_trip(destination: str, days: int, budget: int, interests: str):
    prompt = f"""
    Create a {days}-day travel itinerary for {destination}.
    Budget: {budget} Rupees.
    Interests: {interests}.
    Return a structured plan with daily activities and highlights.
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        # Safely extract text
        if response.candidates and response.candidates[0].content.parts:
            itinerary = response.candidates[0].content.parts[0].text
        else:
            itinerary = "No itinerary generated."
    except Exception as e:
        itinerary = f"Error generating itinerary: {str(e)}"

    return {
        "destination": destination,
        "days": days,
        "budget": budget,
        "itinerary": itinerary
    }