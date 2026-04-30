import random
from models import K, F, expected_utility, actual_utility, simulate_attendance, simulate_cancellation


def build_results(users, final_assigned):
    results = []

    for user in users:
        assigned = user in final_assigned
        attended = simulate_attendance(user) if assigned else False
        utility = actual_utility(user, assigned, attended)

        results.append({
            "id": user["id"],
            "assigned": assigned,
            "attended": attended,
            "utility": utility
        })

    return results


def current_solidcore_mechanism(users):
    ordered = sorted(users, key=lambda u: (-u["m"], u["booking_time"]))

    initial_spots = ordered[:K]
    waitlist = ordered[K:]

    final_assigned = []
    open_spots = 0

    for user in initial_spots:
        if simulate_cancellation(user):
            open_spots += 1
        else:
            final_assigned.append(user)

    for _ in range(open_spots):
        if not waitlist:
            break

        spot_opens_more_than_10_hours_before = random.choice([True, False])

        if spot_opens_more_than_10_hours_before:
            user = waitlist.pop(0)
            final_assigned.append(user)
        else:
            for user in waitlist:
                if random.random() < user["claim_probability"]:
                    final_assigned.append(user)
                    waitlist.remove(user)
                    break

    return build_results(users, final_assigned)


def no_auto_enrollment_mechanism(users):
    ordered = sorted(users, key=lambda u: (-u["m"], u["booking_time"]))

    initial_spots = ordered[:K]
    waitlist = ordered[K:]

    final_assigned = []
    open_spots = 0

    for user in initial_spots:
        if simulate_cancellation(user):
            open_spots += 1
        else:
            final_assigned.append(user)

    for _ in range(open_spots):
        for user in waitlist:
            wants_spot = expected_utility(user) >= 0
            claims_spot = random.random() < user["claim_probability"]

            if wants_spot and claims_spot:
                final_assigned.append(user)
                waitlist.remove(user)
                break

    return build_results(users, final_assigned)


def equal_access_mechanism(users):
    ordered = sorted(users, key=lambda u: u["booking_time"])

    initial_spots = ordered[:K]
    waitlist = ordered[K:]

    final_assigned = []
    open_spots = 0

    for user in initial_spots:
        if simulate_cancellation(user):
            open_spots += 1
        else:
            final_assigned.append(user)

    for _ in range(open_spots):
        if not waitlist:
            break

        spot_opens_more_than_10_hours_before = random.choice([True, False])

        if spot_opens_more_than_10_hours_before:
            user = waitlist.pop(0)
            final_assigned.append(user)
        else:
            for user in waitlist:
                if random.random() < user["claim_probability"]:
                    final_assigned.append(user)
                    waitlist.remove(user)
                    break

    return build_results(users, final_assigned)