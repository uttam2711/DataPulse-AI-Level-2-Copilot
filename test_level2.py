from datapulse.engine import DataPulseEngine



sample_report = {

    "meta": {
        "health_score_input": 51
    },


    "risk_summary": [

        {
            "risk":
            "Loss of dominant customer causes revenue crisis",

            "impact":
            "CRITICAL"
        }

    ],


    "future_prediction": {

        "expected_direction":
        "DECLINING"

    }

}




previous_report = {

    "meta": {

        "health_score_input": 40

    }

}




engine = DataPulseEngine()



result = engine.upgrade_report(

    sample_report,

    previous_report

)



print(

    result

)