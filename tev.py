import requests as r

class Manager:

    def __init__(self, text):
        self.text = text

    def request(self):
        data = {
            "model" : "tev1:0.8b",
            "state" : self.text,
            "questions": {
                "department": {
                    "type": "choice",
                    "instructions": "Which team should handle this ticket?",
                    "criteria": {
                        "technical": "Login problems and technical issues",
                        "billing": "Payments and refunds",
                        "other": "Anything else"
                    }
                },
                "is_payment_problem": {
                    "type": "noul",
                    "instructions": "Is this a payment problem?"
                },
                "urgency": {
                    "type": "score",
                    "instructions": "How urgent is this ticket?",
                    "criteria": [
                        "Very low urgency",
                        "Low urgency",
                        "Medium urgency",
                        "High urgency",
                        "Critical urgency"
                    ]
                }
            }
        }
        response = r.post("http://localhost:11434/v1/systemone", json=data)
        ruslt = response.json()
        answers = ruslt["answers"]

        return {
            "department": answers["department"]["choice"],
            "is_payment_problem": answers["is_payment_problem"]["noul"],
            "urgency": answers["urgency"]["score"]
        }