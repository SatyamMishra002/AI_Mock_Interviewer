# import openai
from utils.config import EURON_API_KEY 

# openai.api_key = OPENAI_API_KEY

import requests

EURON_API_URL = "https://api.euron.one/api/v1/euri/chat/completions"

def generate_completion(
    prompt: str,
    model: str = "gpt-4.1-nano",
    max_tokens: int = 500,
    temperature: float = 0.7
) -> str:
    """
    Generates text completion using Euron API.
    """
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {EURON_API_KEY}"
    }
    payload = {
        "messages": [
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": prompt}
        ],
        "model": model,
        "max_tokens": max_tokens,
        "temperature": temperature
    }

    try:
        response = requests.post(EURON_API_URL, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()

        # Try to extract the completion as similar to OpenAI's structure
        choices = data.get("choices", [])
        if choices and len(choices) > 0:
            message = choices[0].get("message")
            if message and message.get("content"):
                return message["content"].strip()
            else:
                print("Warning: LLM response message or content is empty.")
                return "Error: No content in response."
        else:
            print("Warning: LLM response choices list is empty.")
            return "Error: No choices in response."

    except requests.exceptions.HTTPError as e:
        if response.status_code == 401:
            print(f"Euron Authentication Error: {e}")
            print("Please check your EURON_API_KEY.")
            return "Error: Euron Authentication Failed."
        elif response.status_code == 429:
            print(f"Euron Rate Limit Error: {e}")
            return "Error: Euron Rate Limit Exceeded."
        else:
            print(f"HTTP error during Euron API call: {e}")
            return f"Error: HTTP {response.status_code} - {e}"
    except Exception as e:
        print(f"Error during Euron API call: {e}")
        return f"Error: Could not generate completion - {e}"

# # Example usage
# if __name__ == "__main__":
#     result = generate_completion("Write a poem about artificial intelligence")
#     print(result)