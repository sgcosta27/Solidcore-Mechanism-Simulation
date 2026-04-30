from simulation import run_simulations

df = run_simulations(return_raw=True)
df.to_csv("simulation_results.csv", index=False)

print("CSV saved!")