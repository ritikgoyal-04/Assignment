from tools.eligibility_tool import check_eligibility
from tools.scheme_db import get_scheme_details
from tools.application_api import submit_application

def execute(action, memory):
    if action == "CHECK_ELIGIBILITY":
        schemes = check_eligibility(
            memory.get("age"),
            memory.get("income"),
            memory.get("state")
        )
        return schemes
