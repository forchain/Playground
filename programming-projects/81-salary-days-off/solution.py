def solution(dataset):
    # Compute the maximum salary across all employees in a single pass.
    max_sal = max(employee["salary"] for employee in dataset)

    # Compute the total number of days off for managers only.
    # The generator filters on employee["manager"] being truthy,
    # so non-manager records contribute zero to the sum.
    total_num_days_off = sum(
        employee["num_days_off"] for employee in dataset if employee["manager"]
    )

    # Return both aggregate results as a tuple in the required order.
    return max_sal, total_num_days_off
