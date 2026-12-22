from openai import OpenAI,RateLimitError
from config import OPENROUTER_API_KEY,OPENROUTER_MODEL

class LLMClient:
    def __init__ (self):
       
        self.client=OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=OPENROUTER_API_KEY
        )
        self.model = "openai/gpt-4o-mini"

    def generate(self, messages, temperature=0.7):
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature
            )

            return response.choices[0].message.content

        except RateLimitError:
            print("The model provider is busy or the rate limit was reached.")
            return None
