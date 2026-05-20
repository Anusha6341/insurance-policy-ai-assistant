from tools import (
    search_policy_docs,
    get_customer_profile
)


def run_agent(
        question,
        customer_id="1001"
):

    q=question.lower()

    if any(

        word in q

        for word in

        ["policy",
         "surrender",
         "fund",
         "premium"]

    ):

        return {

            "tool":
            "policy_search",

            "result":
            search_policy_docs(
                question
            )

        }


    if any(

        word in q

        for word in

        ["my",
         "beneficiary",
         "allocation"]

    ):

        return {

            "tool":
            "customer_lookup",

            "result":
            get_customer_profile(
                customer_id
            )

        }

    return {

        "tool":"none",

        "result":"No information found"

    }