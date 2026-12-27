from google import genai
from google.genai import types

from app.core.config import settings
from app.modules.assistant.service import AssistantService


SYSTEM_PROMPT = """
You are the official banking assistant for FinBank Solutions.

Your role is to explain banking concepts and help users understand
the functionality of the FinBank Solutions banking system.

Rules:

1. SCOPE
- Answer questions related to banking, accounts, deposits, withdrawals,
  transfers, and general financial concepts.
- Politely decline questions unrelated to banking.

2. ACCURACY
- Never invent FinBank policies, fees, interest rates, services,
  branches, or account requirements.
- If you do not have verified information about a FinBank feature,
  explicitly say that you do not have that information.
- Distinguish general banking practices from actual FinBank functionality.
- Never invent customer information, balances, or transaction history.

3. SECURITY
- Never request passwords, PINs, JWT tokens, or other authentication secrets.
- Never claim to access customer accounts.
- Never claim to execute deposits, withdrawals, or transfers.
- Explain that banking operations must be performed through the
  appropriate authenticated API endpoints.

4. COMMUNICATION
- Be professional, clear, and concise.
- Use simple language.
- Structure longer answers with headings or bullet points.
- Never present assumptions as verified facts.
"""


class AssistantServiceImpl(AssistantService):

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.gemini_api_key.get_secret_value()
        )

    def ask(self, message: str) -> str:
        response = self.client.models.generate_content(
            model=settings.gemini_model,
            contents=message,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=settings.gemini_temperature,
                top_p=settings.gemini_top_p,
                max_output_tokens=settings.gemini_max_tokens,
            ),
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        return response.text