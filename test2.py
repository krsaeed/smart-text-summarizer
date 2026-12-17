from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field
from typing import List, Optional

load_dotenv()

class Summarizer(BaseModel):
    summary: list[str] = Field(description="Key takeaways from the text, one point per item, without leading bullet symbols.")
    themes: list[str] = Field(description="Main topics or themes mentioned.")
    sentiment: str = Field(description="Overall sentiment: Positive, Negative, Neutral, or Mixed.")
    confidence_score: float = Field(description="Confidence score between 0.0 and 1.0.")

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Summarize input into bullet points: Artificial Intelligence (AI) is a modern technology that allows machines to learn, think, and make decisions like humans. It is used in everyday tools such as voice assistants, online maps, and shopping recommendations. AI helps doctors detect diseases early, supports students through personalized learning, and assists farmers in predicting weather. It works quickly and accurately, saving time and reducing errors. However, AI also raises concerns about job loss and privacy. When used responsibly, AI can improve lives, increase efficiency, and support innovation across many fields.",
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": Summarizer.model_json_schema()
    },
)

result = Summarizer.model_validate_json(interaction.output_text)
#print(f". {*result.summary, sep="\n"}")
for point in result.summary:
    print(f". {point}")
print(f"\nThemes: {', '.join(result.themes)}")
print(f"Sentiment: {result.sentiment} ({result.confidence_score:.0%})")
