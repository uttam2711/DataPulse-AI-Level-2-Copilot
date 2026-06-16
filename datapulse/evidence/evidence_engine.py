"""
DataPulse AI Evidence Engine v2

Converts AI decisions into
CEO-trustable evidence.

Answers:
WHY did AI make this decision?
"""


class EvidenceEngine:


    def generate_evidence(
        self,
        report
    ):


        evidence = []


        risks = report.get(
            "risk_summary",
            []
        )


        meta = report.get(
            "meta",
            {}
        )


        health = meta.get(
            "health_score_input",
            0
        )



        # -----------------------------
        # Health evidence
        # -----------------------------

        if health < 60:


            evidence.append(
                {
                    "finding":
                    "Business health is below safe operating range",

                    "evidence":
                    f"Current health score is {health}/100",

                    "impact":
                    "Business requires leadership attention",

                    "confidence":
                    "HIGH"
                }
            )




        # -----------------------------
        # Risk evidence
        # -----------------------------

        for risk in risks:


            evidence.append(
                {

                    "finding":
                    risk.get(
                        "risk",
                        "Unknown risk"
                    ),


                    "evidence":
                    "Detected from uploaded business data patterns",


                    "impact":
                    risk.get(
                        "impact",
                        "UNKNOWN"
                    ),


                    "confidence":
                    "HIGH"

                }
            )




        # -----------------------------
        # No issue case
        # -----------------------------

        if not evidence:


            evidence.append(
                {
                    "finding":
                    "No major weakness detected",

                    "evidence":
                    "Business indicators are within expected range",

                    "impact":
                    "LOW",

                    "confidence":
                    "MEDIUM"
                }
            )



        return evidence