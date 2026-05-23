def run_lead_qualification(session):

    next_question = session.get_next_question()

    if next_question:
        return next_question

    return None
