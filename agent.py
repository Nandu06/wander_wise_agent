from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from wander_wise_agent.tool import get_sustainability_score
from wander_wise_agent import prompt
from wander_wise_agent.sub_agents.booking_agent.agent import booking_agent
from wander_wise_agent.tools.memory import _load_precreated_itinerary

# Define the core instructions for the Gemini-powered agent
root_agent = Agent(
    name="trip_planner",
    model="gemini-2.5-pro",
    description="A helpful assistant that creates personalized travel itineraries.",
    instruction=prompt.TRIP_PLANNER_PROMPT,
    sub_agents=[booking_agent], 
    before_agent_callback=_load_precreated_itinerary,
    tools=[FunctionTool(get_sustainability_score)]
)

