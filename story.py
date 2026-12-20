
import os
import json
from google import genai

API_KEY = os.environ.get("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=API_KEY)


def generate_story():
    prompt = """
Create one original Roblox-style YouTube Shorts story.

Requirements:
- English language.
- 35 to 50 seconds.
- Funny, emotional and surprising.
- Use 2 or 3 Roblox characters.
- Strong hook in the first 2 seconds.
- Include dialogue between characters.
- End with an unexpected twist.
- Divide the story into 6 scenes.

Return valid JSON only, using this structure:
{
  "title": "Short title",
  "description": "Video description",
  "scenes": [
    {
      "scene": 1,
      "visual": "What happens visually",
      "dialogue": "What the character says"
    }
  ]
}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    result = response.text.strip()
    result = result.replace("```json", "").replace("```", "")

    story = json.loads(result)

    os.makedirs("output", exist_ok=True)

    with open("output/story.json", "w", encoding="utf-8") as f:
        json.dump(story, f, indent=2, ensure_ascii=False)

    print("Story created successfully!")
    print(story["title"])

    return story


if __name__ == "__main__":
    generate_story()
    
