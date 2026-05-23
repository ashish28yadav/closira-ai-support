from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def generate_summary(
    customer_query,
    lead_data,
    escalated,
    escalation_reason,
    sop_gap
):

    prompt = f"""
Generate a structured conversation summary.

Customer Query:
{customer_query}

Lead Details:
{lead_data}

Escalated:
{escalated}

Escalation Reason:
{escalation_reason}

SOP Gap:
{sop_gap}

Generate:
1. Customer Intent
2. Lead Details
3. Escalation Status
4. SOP Gaps
5. Recommended Next Action

Keep it concise and professional.
"""

    try:
        completion = client.chat.completions.create(
            model="deepseek/deepseek-chat-v3-0324:free",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        return completion.choices[0].message.content

    except Exception:
        return (
            f"1. Customer Intent: {customer_query}\n"
            f"2. Lead Details: {lead_data}\n"
            f"3. Escalation Status: {'Escalated' if escalated else 'Not escalated'}\n"
            f"4. SOP Gaps: {'Yes' if sop_gap else 'No'}\n"
            f"5. Recommended Next Action: {'Escalate to human agent' if escalated else 'Continue qualifying the lead'}"
        )
