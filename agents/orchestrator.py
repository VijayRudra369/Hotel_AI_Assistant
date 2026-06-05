import booking_agent
import tourism_agent
import support_agent

def route_query(query):

    q = query.lower()

    if "book" in q:
        return booking_agent.handle(query)

    elif "tour" in q or "tourist" in q:
        return tourism_agent.handle(query)

    else:
        return support_agent.handle(query)