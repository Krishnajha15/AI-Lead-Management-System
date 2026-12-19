
import os

from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()


def generate_followup_message(
    name,
    company,
    interest,
    status,
    priority,
    notes,
    message_type,
    tone
):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    client = genai.Client(api_key=api_key)

    prompt = f"""
    You are a professional sales communication assistant.

    Write a personalized follow-up message for a potential customer.

    CUSTOMER INFORMATION:
    Name: {name}
    Company: {company}
    Product or Service: {interest}
    Lead Status: {status}
    Lead Priority: {priority}
    Previous Interaction Notes: {notes}

    MESSAGE REQUIREMENTS:
    Message Type: {message_type}
    Communication Tone: {tone}

    Instructions:
    1. Address the customer by their name.
    2. Personalize the message using their company and interests.
    3. Refer to previous interaction notes only when relevant.
    4. Keep the message natural and professional.
    5. Avoid generic sales language.
    6. Do not invent discounts, prices, product features or promises.
    7. Include a clear and polite next step.
    8. Do not include unsupported claims.
    9. Return only the message, without explaining your reasoning.
    """

    response = client.interactions.create(
        model="gemini-3.8-flash",
        input=prompt
    )

    message = response.output_text

    if not message:
        raise ValueError("AI returned an empty message.")

    return message.strip()
