"""
DataPulse AI Copilot Engine v2

CEO conversation brain.

Turns analytics into
business advisor responses.
"""


class CopilotEngine:


    def answer(
        self,
        question,
        report
    ):


        question = question.lower()


        health = (
            report
            .get("meta", {})
            .get(
                "health_score_input",
                0
            )
        )


        evidence = report.get(
            "evidence",
            []
        )


        confidence = report.get(
            "confidence_analysis",
            {}
        )


        simulation = report.get(
            "scenario_simulation",
            {}
        )



        main_evidence = (

            evidence[0]["finding"]

            if evidence

            else

            "No major weakness detected"

        )



        # --------------------------
        # Expansion questions
        # --------------------------

        if any(
            word in question
            for word in [
                "expand",
                "growth",
                "invest",
                "scale"
            ]
        ):


            if health < 70:

                decision = (
                    "Expansion is not recommended yet."
                )

            else:

                decision = (
                    "Expansion is reasonable."
                )



            return {

                "decision":
                decision,


                "reason":
                main_evidence,


                "confidence":
                confidence.get(
                    "confidence_level",
                    "UNKNOWN"
                )

            }




        # --------------------------
        # Risk questions
        # --------------------------

        if any(
            word in question
            for word in [
                "risk",
                "fail",
                "problem",
                "danger"
            ]
        ):


            return {

                "decision":
                "Main risk requires attention.",


                "reason":
                main_evidence,


                "confidence":
                confidence.get(
                    "confidence_level",
                    "UNKNOWN"
                )

            }




        # --------------------------
        # Scenario questions
        # --------------------------

        if any(
            word in question
            for word in [
                "what if",
                "happen",
                "customer",
                "lose"
            ]
        ):


            return {

                "decision":
                "Scenario prediction generated.",


                "simulation":
                simulation

            }




        # --------------------------
        # Default CEO advice
        # --------------------------

        return {

            "decision":
            "Focus on highest impact improvement first.",


            "reason":
            main_evidence,


            "confidence":
            confidence.get(
                "confidence_level",
                "UNKNOWN"
            )

        }