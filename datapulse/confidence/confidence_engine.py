"""
DataPulse AI Confidence Engine

Calculates how much a CEO should trust
an AI recommendation.

Answers:
"How sure are we?"
"""


class ConfidenceEngine:


    def calculate_confidence(
        self,
        report
    ):


        score = 50


        health = (
            report
            .get("meta", {})
            .get(
                "health_score_input",
                0
            )
        )


        risks = report.get(
            "risk_summary",
            []
        )


        prediction = report.get(
            "future_prediction",
            {}
        )


        direction = prediction.get(
            "expected_direction",
            "UNKNOWN"
        )



        # -----------------------------
        # Health confidence
        # -----------------------------

        if health > 0:

            score += 15



        # -----------------------------
        # Risk confidence
        # -----------------------------

        if risks:

            score += 20



        # -----------------------------
        # Prediction confidence
        # -----------------------------

        if direction != "UNKNOWN":

            score += 15



        # -----------------------------
        # Limit score
        # -----------------------------

        score = min(
            score,
            100
        )



        if score >= 80:

            level = "HIGH"


        elif score >= 60:

            level = "MEDIUM"


        else:

            level = "LOW"




        return {

            "confidence_score": score,

            "confidence_level": level,

            "explanation":
            self.explain(
                score,
                level
            )

        }





    def explain(
        self,
        score,
        level
    ):


        return (

            f"AI confidence is {level}. "
            f"The decision reliability score is {score}/100 "
            "based on available business signals."

        )