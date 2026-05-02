from langchain.tools import tool
from tavily import TavilyClient
import csv

@tool
def search_healthy_food(query: str) -> str:
    """Search for healthy restaurants"""
    client = TavilyClient()
    return str(client.search(query))


@tool
def store_meal(data: str) -> str:
    """Store meal in CSV"""
    with open("meals.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([data])
    return "Stored successfully"