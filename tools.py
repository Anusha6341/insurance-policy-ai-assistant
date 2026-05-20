from vector_store import retrieve_context
from customer_data import CUSTOMERS


def search_policy_docs(question):
    """Return chunk dicts so the API can build context and list sources."""

    return retrieve_context(question)


def get_customer_profile(customer_id):

    customer=CUSTOMERS.get(
        customer_id
    )

    if not customer:

        return "Customer not found"

    return customer