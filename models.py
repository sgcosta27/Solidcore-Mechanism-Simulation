import random

K = 17
P_M = 157
k_M = 8
c_M = P_M / k_M
c_D = 36
F = 35


def generate_users(n=40):
    users = []

    for i in range(n):
        m = random.choice([0, 1])

        users.append({
            "id": i,
            "m": m,
            "v": random.uniform(20, 60),
            "p": random.uniform(0.5, 0.95),
            "c": c_M if m == 1 else c_D,
            "booking_time": random.random(),
            "claim_probability": random.uniform(0.4, 0.9)
        })

    return users


def expected_utility(user):
    return user["p"] * (user["v"] - user["c"]) + (1 - user["p"]) * (-user["c"] - F)


def actual_utility(user, assigned, attended):
    if not assigned:
        return 0
    if attended:
        return user["v"] - user["c"]
    return -user["c"] - F


def simulate_attendance(user):
    return random.random() < user["p"]


def simulate_cancellation(user):
    return random.random() < (1 - user["p"])