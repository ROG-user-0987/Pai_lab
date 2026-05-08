# EXPERIMENT - 9 (CASE STUDY)

import numpy as np

states = ["Idle", "Working"]

actions = ["Work", "Charge"]

gamma = 0.9

reward = {

    ("Idle", "Work"): 5,

    ("Idle", "Charge"): 2,

    ("Working", "Work"): 8,

    ("Working", "Charge"): 1

}

transitions = {

    "Idle": {

        "Work": [
            ("Working", 1.0)
        ],

        "Charge": [
            ("Idle", 1.0)
        ]

    },

    "Working": {

        "Work": [
            ("Working", 0.7),
            ("Idle", 0.3)
        ],

        "Charge": [
            ("Idle", 1.0)
        ]

    }

}

policy = {

    s: "Work"

    for s in states

}

V = {

    s: 0

    for s in states

}

for _ in range(10):

    # Policy Evaluation
    for _ in range(20):   # inner loop for convergence

        new_V = V.copy()

        for s in states:

            a = policy[s]

            new_V[s] = sum(

                prob * (
                    reward[(s, a)]
                    + gamma * V[next_state]
                )

                for next_state, prob in transitions[s][a]

            )

        V = new_V

    # Policy Improvement
    policy_stable = True

    for s in states:

        old_action = policy[s]

        action_values = {}

        for a in actions:

            action_values[a] = sum(

                prob * (
                    reward[(s, a)]
                    + gamma * V[next_state]
                )

                for next_state, prob in transitions[s][a]

            )

        best_action = max(
            action_values,
            key=action_values.get
        )

        policy[s] = best_action

        if old_action != best_action:

            policy_stable = False

    if policy_stable:

        break

print("Optimal Warehouse Robot Policy:", policy)

print(
    "State Values:",
    {s: round(V[s], 2) for s in V}
)
