import pandas as pd
from models import K, generate_users
from mechanisms import (
    current_solidcore_mechanism,
    no_auto_enrollment_mechanism,
    equal_access_mechanism
)


mechanisms = {
    "Current Solidcore": current_solidcore_mechanism,
    "No Automatic Enrollment": no_auto_enrollment_mechanism,
    "Equal Access": equal_access_mechanism
}


def evaluate(results):
    assigned = [r for r in results if r["assigned"]]
    attended = [r for r in assigned if r["attended"]]

    return {
        "utilization": len(attended) / K,
        "no_show_rate": (
            len([r for r in assigned if not r["attended"]]) / len(assigned)
            if assigned else 0
        ),
        "total_welfare": sum(r["utility"] for r in results),
        "positive_utility_rate": (
            len([r for r in assigned if r["utility"] > 0]) / len(assigned)
            if assigned else 0
        )
    }


def run_simulations(num_simulations=1000, n_users=40, return_raw=False):
    all_results = []

    for _ in range(num_simulations):
        users = generate_users(n_users)

        for name, mechanism in mechanisms.items():
            results = mechanism(users)
            metrics = evaluate(results)
            metrics["mechanism"] = name
            all_results.append(metrics)

    df = pd.DataFrame(all_results)

    if return_raw:
        return df   # ← THIS is what you’ll use for charts
    else:
        return df.groupby("mechanism").mean()