"""
DataPulse AI Decision Memory

Allows AI to remember business history.

Answers:
"Is the company improving or getting worse?"
"""


class DecisionMemory:


    def compare(
        self,
        current_report,
        previous_report=None
    ):


        if previous_report is None:


            return {

                "status":
                "FIRST_ANALYSIS",


                "message":
                "No previous business history available. Starting memory tracking.",


                "trend":
                "UNKNOWN"

            }



        current_score = (

            current_report
            .get("meta", {})
            .get(
                "health_score_input",
                0
            )

        )


        previous_score = (

            previous_report
            .get("meta", {})
            .get(
                "health_score_input",
                0
            )

        )




        change = (

            current_score
            -
            previous_score

        )



        if change > 0:


            trend = "IMPROVING"


            message = (

                f"Business health improved by {change} points."

            )



        elif change < 0:


            trend = "DECLINING"


            message = (

                f"Business health dropped by {abs(change)} points."

            )



        else:


            trend = "STABLE"


            message = (

                "Business health has not changed."

            )





        return {

            "previous_score":
            previous_score,


            "current_score":
            current_score,


            "change":
            change,


            "trend":
            trend,


            "message":
            message

        }