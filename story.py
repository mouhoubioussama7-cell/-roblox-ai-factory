
import os
import json
import time
from google import genai

API_KEY = os.environ.get("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=API_KEY)

MODELS = [
    "gemini-3.8-flash",
    "gemini-3.5-flash-lite"
]

PROMPT = """
Create an original Roblox YouTube Shorts story.

Requirements:
- English language.
- 35 to 50 seconds.
- Funny, emotional and surprising.
- Use 2 or 3 Roblox characters.
- Strong hook in the first 2 seconds.
- Include dialogue between characters.
- End with an unexpected twist.
- Exactly 6 scenes.

Return valid JSON only in this format:

{
  "title": "Story title",
  "description": "Video description",
  "scenes": [
    {
      "scene": 1,
      "visual": "Describe the visual action",
      "dialogue": "Character dialogue"
    }
  ]
}
"""


def generate_story():

    for model in MODELS:

        print(f"Trying model: {model}")

        for attempt in range(3):

            try:
                print(f"Attempt {attempt + 1}/3")

                response = client.models.generate_content(
                    model=model,
                    contents=PROMPT
                )

                result = response.text.strip()

                if result.startswith("```"):
                    result = result.replace("```json", "")
                    result = result.replace("```", "").strip()

                story = json.loads(result)

                if not isinstance(story.get("scenes"), list):
                    raise ValueError("Invalid scenes format")

                if len(story["scenes"]) != 6:
                    raise ValueError("Expected exactly 6 scenes")

                os.makedirs("output", exist_ok=True)

                with open(
                    "output/story.json",
                    "w",
                    encoding="utf-8"
                ) as file:
                    json.dump(
                        story,
                        file,
                        indent=2,
                        ensure_ascii=False
                    )

                print("SUCCESS: Story generated!")
                print("Title:", story.get("title"))

                return story

            except Exception as error:

                message = str(error).lower()

                print("Generation error:", error)

                retryable = any(code in message for code in [
                    "503", "429", "500", "502", "504",
                    "unavailable", "overloaded",
                    "timeout", "deadline"
                ])

                model_error = any(code in message for code in [
                    "404", "not found",
                    "not supported", "unknown model"
                ])

                if retryable and attempt < 2:
                    wait = 10 * (attempt + 1)
                    print(f"Waiting {wait} seconds...")
                    time.sleep(wait)
                    continue

                if model_error:
                    print("Trying next model...")
                    break

                raise

        print(f"Model {model} failed. Moving on...")

    raise RuntimeError("All Gemini models failed")


if __name__ == "__main__":
    generate_story()
