async def solution(country_index, getCountry, getCapitalFromCountry,
                   getPopulationFromCapital):
    # Step 1: resolve the country synchronously from the provided index.
    country = getCountry(country_index)

    # An out-of-range index is represented by None; return the prescribed
    # message immediately so the normal path stays unindented.
    if country is None:
        return f"No country found at ind = {country_index}"

    # Step 2: fetch the capital asynchronously. The platform signals
    # "no capital" by raising, so any exception maps to that failure path.
    try:
        capital = await getCapitalFromCountry(country)
    except Exception:
        return f"No capital found for country at ind = {country_index}"

    # Step 3: with both country and capital available, read the population
    # synchronously and format the combined result string.
    population = getPopulationFromCapital(capital)
    return f"{country}, {capital}, {population}"
