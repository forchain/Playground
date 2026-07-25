async def solution(country_index, getCountry, getStates):
    # The two injected coroutines form a sequential dependency chain:
    # country index -> country name -> list of states. Any failure in
    # either step is reported using the problem's single error format.
    try:
        country = await getCountry(country_index)  # resolve index to country name
        states = await getStates(country)          # resolve country name to state list
    except Exception:  # covers invalid index or missing country mapping
        return f"ind = {country_index} invalid"
    # Python's max is stable: if several states share the same population,
    # the one that appears earliest in the list is returned.
    return max(states, key=lambda state: state["population"])["name"]
