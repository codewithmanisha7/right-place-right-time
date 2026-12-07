from google import genai

client = genai.Client(api_key="PASTE_KEY_HERE")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="best time to eat biriyani in Nellore? Answer in 1 line."
)
print(response.text)
