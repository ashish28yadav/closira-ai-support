class SessionManager:

    def __init__(self):

        self.lead_data = {
            "business_type": None,
            "team_size": None,
            "current_tools": None
        }

        self.current_question = 0

        self.questions = [
            "What type of business are you running?",
            "Approximately how large is your team?",
            "What tools are you currently using for customer communication?"
        ]

    def get_next_question(self):

        if self.current_question < len(self.questions):
            return self.questions[self.current_question]

        return None

    def store_answer(self, answer):

        if self.current_question == 0:
            self.lead_data["business_type"] = answer

        elif self.current_question == 1:
            self.lead_data["team_size"] = answer

        elif self.current_question == 2:
            self.lead_data["current_tools"] = answer

        self.current_question += 1

    def qualification_complete(self):

        return self.current_question >= len(self.questions)
