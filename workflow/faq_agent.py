from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def _fallback_response(user_query, sop_data):
    query = user_query.lower()
    services = sop_data.get("services", {})

    if "botox" in query and "price" in query:
        return f"Botox services start from {services.get('Botox', 'available on request').replace('from ', '')}.", False

    if "filler" in query and ("price" in query or "pricing" in query):
        return f"Fillers start from {services.get('Fillers', 'available on request').replace('from ', '')}.", False

    if "consult" in query or "consultation" in query:
        return f"Consultations are {services.get('Consultations', 'available on request')}", False

    if "book" in query or "booking" in query:
        return f"Booking is via {sop_data.get('booking', 'our website or WhatsApp')}.", False

    if "hours" in query or "hour" in query or "open" in query:
        return f"Hours are {sop_data.get('hours', 'currently unavailable')}.", False

    if "cancel" in query or "cancellation" in query:
        return sop_data.get("cancellation_policy", "Cancellation policy is not currently available."), False

    return (
        "I do not have that information in the SOP. Please escalate to a human agent.",
        True
    )


def faq_agent(user_query, sop_data, system_prompt):
    response, is_unknown = _fallback_response(user_query, sop_data)

    if not is_unknown:
        return response, False

    try:
        completion = client.chat.completions.create(
            model="deepseek/deepseek-chat-v3-0324:free",
            messages=[
                {
                    "role": "system",
                    "content": f"""
{system_prompt}

SOP DATA:
{sop_data}
"""
                },
                {
                    "role": "user",
                    "content": user_query
                }
            ],
            temperature=0
        )

        response = completion.choices[0].message.content
        sop_gap = "do not have that information" in response.lower()
        return response, sop_gap

    except Exception:
        return _fallback_response(user_query, sop_data)