def min_difference(packets: list[int], students: int) -> int:
    # Sort so that any optimal x-packet contiguous segment corresponds
    # to a consecutive window in this ordered view.
    ordered = sorted(packets)

    # Slide a window of size `students` across the sorted list and take
    # the minimum gap between the last and first element in each window.
    # The expression inside min() evaluates to the difference between
    # the maximum (rightmost) and minimum (leftmost) packet in the window.
    return min(ordered[i + students - 1] - ordered[i]
               for i in range(len(ordered) - students + 1))
