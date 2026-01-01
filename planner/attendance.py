"""The attendance maths. It knows nothing about Django, so it is easy to test.

Whole numbers are used everywhere. Decimals such as 0.75 can be rounded by the
computer and give an answer that is wrong by one class.
"""


def classes_you_can_miss(held, attended, target):
    """How many of the next classes can be missed while staying at the target?

    After missing m more classes the attendance is attended / (held + m).
    We need  attended * 100 >= target * (held + m), so
             m <= attended * 100 / target - held
    """
    return max(0, attended * 100 // target - held)


def classes_you_must_attend(held, attended, target):
    """How many classes in a row must be attended to reach the target?

    After attending n more classes the attendance is (attended + n) / (held + n).
    We need  (attended + n) * 100 >= target * (held + n), so
             n >= (target * held - 100 * attended) / (100 - target)

    Returns None when the target can never be reached. That happens when the
    target is 100% and at least one class was already missed.
    """
    shortfall = target * held - 100 * attended
    if shortfall <= 0:
        return 0
    if target == 100:
        return None
    # Adding (divisor - 1) before dividing rounds the answer up.
    divisor = 100 - target
    return (shortfall + divisor - 1) // divisor


def make_report(subject):
    """Turn one saved subject into everything the page needs to show."""
    held, attended, target = subject["held"], subject["attended"], subject["target"]
    must_attend = classes_you_must_attend(held, attended, target)
    can_miss = classes_you_can_miss(held, attended, target)
    return {
        "name": subject["name"],
        "held": held,
        "attended": attended,
        "missed": held - attended,
        "target": target,
        "percent": attended * 100 / held,
        "is_safe": must_attend == 0,
        "must_attend": must_attend,
        "can_miss": can_miss,
        # Lengths for the coloured boxes. The future ones stop at 40.
        "attended_boxes": range(attended),
        "missed_boxes": range(held - attended),
        "must_attend_boxes": range(min(must_attend or 0, 40)),
        "can_miss_boxes": range(min(can_miss, 40)),
    }
