import requests
import yagmail
import openai

# -------------------------------
# CONFIGURATION
# -------------------------------
WEATHER_API_KEY = "your_openweathermap_api_key"
NEWS_API_KEY = "your_newsapi_key"
GMAIL_USER = "your_email@gmail.com"
GMAIL_PASSWORD = "your_app_password"
OPENAI_API_KEY = "your_openai_api_key"  # optional for summarization

openai.api_key = OPENAI_API_KEY

# -------------------------------
# FUNCTION: Fetch Weather
# -------------------------------
def get_weather(city="New York"):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    response = requests.get(url).json()
    if response.get("main"):
        temp = response["main"]["temp"]
        desc = response["weather"][0]["description"]
        return f"Weather in {city}: {temp}°C, {desc}"
    return "Weather data not found."

# -------------------------------
# FUNCTION: Fetch News
# -------------------------------
def get_news(topic="technology", count=5):
    url = f"https://newsapi.org/v2/top-headlines?category={topic}&pageSize={count}&apiKey={NEWS_API_KEY}"
    response = requests.get(url).json()
    articles = response.get("articles", [])
    news_list = [f"{i+1}. {a['title']}" for i, a in enumerate(articles)]
    return "\n".join(news_list) if news_list else "No news found."

# -------------------------------
# FUNCTION: Summarize Text (Optional LLM)
# -------------------------------
def summarize_text(text):
    prompt = f"Summarize the following text:\n{text}"
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        max_tokens=100
    )
    return response.choices[0].text.strip()

# -------------------------------
# FUNCTION: Send Email
# -------------------------------
def send_email(to, subject, body):
    yag = yagmail.SMTP(GMAIL_USER, GMAIL_PASSWORD)
    yag.send(to=to, subject=subject, contents=body)
    return f"Email sent to {to}!"

# -------------------------------
# EXAMPLE USAGE
# -------------------------------
if __name__ == "__main__":
    print(get_weather("London"))
    print()
    print("Top News:")
    print(get_news("technology", 3))
    print()
    
    # Example: summarize text
    text = "Artificial Intelligence is transforming industries..."
    print("Summary:", summarize_text(text))
    
    # Example: send email
    # send_email("recipient@example.com", "Daily Update", "Hello! This is your daily summary.")
