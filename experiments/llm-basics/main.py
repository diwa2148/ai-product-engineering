from google import genai

# Initialize client
client = genai.Client(api_key="your-gemini-api-key-here")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Hello, how are you?"
)

print(response.text)