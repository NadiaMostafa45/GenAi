from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from .tools import search_healthy_food, store_meal
from .middleware import trim_messages
from .schema import MealAnalysis

system_prompt = """
You are a Nutrition AI Assistant.

Tasks:
- Analyze meals (text or image)
- Estimate calories
- Provide summary
- Recommend improvements
- Search healthy places when needed
- Store meals when useful

Rules:
- Use tools dynamically
- No medical advice

Always include:
This is not medical or dietary advice. Consult a qualified professional.
"""

nutrition_agent = create_agent(
    "gpt-4.1-mini",
    system_prompt=system_prompt,
    tools=[search_healthy_food, store_meal],
    response_format=MealAnalysis,
    checkpointer=InMemorySaver(),
    middleware=[trim_messages]
)