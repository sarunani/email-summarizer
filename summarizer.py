
from openai import OpenAI
import os


class EmailSummarizer:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ValueError("OPENAI_API_KEY is missing in environment.")

        self.client = OpenAI(api_key=api_key)
        self.model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

    def summarize(self, email_content: str) -> str:
        """
        Generate a concise summary of an email.
        """

        response = self.client.responses.create(
            model=self.model,
            instructions=(
                "You are an intelligent email assistant. "
                "Summarize emails clearly and professionally. "
                "Identify the main purpose, important points, "
                "deadlines, and required actions."
            ),
            input=f"""
            Summarize the following email.

            EMAIL:
            {email_content}

            Return the summary using this format:

            1. Subject / Main Topic
            2. Summary
            3. Important Points
            4. Action Items
            5. Deadlines (if any)
            """
        )

        return response.output_text
