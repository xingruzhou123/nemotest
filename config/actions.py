from nemoguardrails.actions import action
import logging

# Set up logging
log = logging.getLogger(__name__)

# Use the @action decorator to register this function as an action
# The name "query_flights_action" MUST match the 'execute' name in the .co file
@action
async def query_flights_action():
    """
    A custom action that is triggered when the user asks about flights.
    """
    log.info("Executing custom action: query_flights_action")
    
    # In a real-world scenario, you would call an API here
    # e.g., flight_data = await call_flight_api()
    
    # For this test, we just return a fixed string
    return "Flight query action triggered. In a real app, this would show flight listings."