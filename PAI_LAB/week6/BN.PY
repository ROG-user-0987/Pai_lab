# EXPERIMENT - 6 (BAYESIAN NETWORK)
import pandas as pd
from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.estimators import MaximumLikelihoodEstimator
from pgmpy.inference import VariableElimination

data = pd.DataFrame({

    'Rain': [
        'No', 'No', 'Yes', 'Yes',
        'No', 'Yes', 'Yes', 'No'
    ],

    'TrafficJam': [
        'Yes', 'No', 'Yes', 'No',
        'Yes', 'Yes', 'No', 'No'
    ],

    'ArriveLate': [
        'Yes', 'No', 'Yes', 'No',
        'No', 'Yes', 'Yes', 'No'
    ]

})

data = data.astype('category')

print("Dataset:\n")
print(data)

# Create Bayesian Network
model = DiscreteBayesianNetwork([

    ('Rain', 'TrafficJam'),
    ('TrafficJam', 'ArriveLate')

])

# Train model
model.fit(data, estimator=MaximumLikelihoodEstimator)

print("\nConditional Probability Distributions (CPDs):")

for cpd in model.get_cpds():
    print(cpd)

# Inference
inference = VariableElimination(model)

# Query: P(ArriveLate | Rain = Yes)
result = inference.query(

    variables=['ArriveLate'],
    evidence={'Rain': 'Yes'}

)

print("\nProbability of Arriving Late given Rain = Yes:\n")
print(result)