from langchain.messages import HumanMessage
import base64
from .agent import nutrition_agent

def analyze_text(user_input):
    return nutrition_agent.invoke({
        "messages": [HumanMessage(content=user_input)]
    })

def analyze_image(image_path):
    with open(image_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")

    return nutrition_agent.invoke({
        "messages": [
            HumanMessage(content=[
                {"type": "text", "text": "Analyze this meal"},
                {
                    "type": "image",
                    "base64": encoded,
                    "mime_type": "image/jpeg"
                }
            ])
        ]
    })