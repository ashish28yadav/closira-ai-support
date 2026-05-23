from utils.sop_loader import load_sop
from workflow.faq_agent import faq_agent
from workflow.session_manager import SessionManager
from workflow.escalation_agent import detect_escalation
from workflow.summary_agent import generate_summary
from utils.logger import log_escalation

# Load SOP
sop_data = load_sop()

# Load system prompt
with open("prompts/system_prompt.txt", "r", encoding="utf-8") as file:
    system_prompt = file.read()

# Create session
session = SessionManager()

print("=== Closira AI Support Demo ===")
print("Type 'exit' to stop.\n")

customer_query = input("Customer: ")

if customer_query.lower() != "exit":

    escalated = False
    escalation_reason = None
    sop_gap = False

    # Escalation detection
    escalate, reason = detect_escalation(customer_query)

    if escalate:

        escalated = True
        escalation_reason = reason

        log_escalation(reason, customer_query)

        print("\nAI: I’m escalating this conversation to a human agent.")
        print(f"Reason: {reason}")

    else:

        # FAQ response
        response, sop_gap = faq_agent(
            customer_query,
            sop_data,
            system_prompt
        )

        print("\nAI:", response)
        print()

        # Qualification flow
        while not session.qualification_complete():

            question = session.get_next_question()

            print("AI:", question)

            answer = input("Customer: ")

            if answer.lower() == "exit":
                break

            # Escalation during qualification
            escalate, reason = detect_escalation(answer)

            if escalate:

                escalated = True
                escalation_reason = reason

                log_escalation(reason, answer)

                print("\nAI: I’m escalating this conversation to a human agent.")
                print(f"Reason: {reason}")

                break

            session.store_answer(answer)

    # Generate summary
    summary = generate_summary(
        customer_query,
        session.lead_data,
        escalated,
        escalation_reason,
        sop_gap
    )

    print("\n=== Conversation Summary ===\n")
    print(summary)