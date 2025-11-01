import matplotlib.pyplot as plt

# Initial parameters
fair_value = 40
algo_bid = 20
algo_ask = 80
human_bid = 21
max_human_bid = fair_value * 1.2  # 20% above fair value
algo_sell_trigger = max_human_bid
algo_reset_bid = 20
algo_reset_ask = 100

# Lists to track price movements
time_steps = []
algo_bids = []
algo_asks = []
human_bids = []

# Simulation loop
t = 0
while human_bid <= max_human_bid:
    time_steps.append(t)
    algo_bids.append(algo_bid)
    algo_asks.append(algo_ask)
    human_bids.append(human_bid)

    # Algo reacts to human bid
    algo_bid = human_bid + 1
    human_bid += 1
    t += 1

# Final transaction: algo sells at inflated price
time_steps.append(t)
algo_bids.append(algo_reset_bid)
algo_asks.append(algo_reset_ask)
human_bids.append(max_human_bid)

# Plotting
plt.figure(figsize=(12, 6))
plt.plot(time_steps, algo_bids, label='Algo Bid Price', color='blue')
plt.plot(time_steps, algo_asks, label='Algo Ask Price', color='red')
plt.scatter(time_steps, human_bids, label='Human Buy Orders', color='green', marker='o')
plt.axhline(fair_value, color='gray', linestyle='--', label='Fair Value')
plt.axhline(max_human_bid, color='purple', linestyle='--', label='20% Above Fair Value')

plt.title('Non-Liquid Option Market Simulation with Algo Manipulation')
plt.xlabel('Time Steps')
plt.ylabel('Option Price')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
