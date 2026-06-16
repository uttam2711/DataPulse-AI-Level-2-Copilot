"""
DataPulse AI Scenario Simulator v2

Predicts business impact from
CEO "What if..." decisions.

Examples:
- What if biggest customer leaves?
- What if revenue drops?
- What if we ignore risks?
"""


class ScenarioSimulator:


    def simulate(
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


        risks = report.get(
            "risk_summary",
            []
        )


        main_risk = (

            risks[0]["risk"]

            if risks

            else

            "No major risk detected"

        )


        impact_score = health


        scenario = "General business change"



        # --------------------------------
        # Customer loss simulation
        # --------------------------------

        if any(
            word in question
            for word in [
                "customer",
                "client",
                "segment",
                "leave",
                "lost"
            ]
        ):

            impact_score = max(
                health - 25,
                0
            )

            scenario = (
                "Major customer or revenue segment loss"
            )



        # --------------------------------
        # Ignore problems simulation
        # --------------------------------

        elif any(
            word in question
            for word in [
                "ignore",
                "nothing",
                "continue",
                "same"
            ]
        ):

            impact_score = max(
                health - 15,
                0
            )

            scenario = (
                "No corrective action taken"
            )



        # --------------------------------
        # Recovery simulation
        # --------------------------------

        elif any(
            word in question
            for word in [
                "fix",
                "improve",
                "recover",
                "strategy"
            ]
        ):

            impact_score = min(
                health + 20,
                100
            )

            scenario = (
                "Recovery strategy executed"
            )




        return {

            "scenario":
            scenario,


            "current_health":
            health,


            "predicted_health":
            impact_score,


            "health_change":
            impact_score - health,


            "main_factor":
            main_risk,


            "recommendation":
            self.recommend(
                health,
                impact_score
            )

        }




    def recommend(
        self,
        current,
        future
    ):


        if future < current:

            return (
                "Reduce exposure before scaling. "
                "Protect revenue stability first."
            )


        if future > current:

            return (
                "Business direction improves. "
                "Continue controlled investment."
            )


        return (
            "Maintain operations but monitor risks."
        )