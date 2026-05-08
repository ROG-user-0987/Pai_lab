# CASE STUDY
import pandas as pd
from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.estimators import MaximumLikelihoodEstimator
from pgmpy.inference import VariableElimination

data = pd.DataFrame({

    'IncomeStability': [
        'High', 'Low', 'Medium', 'High',
        'Low', 'Medium', 'High', 'Low'
    ],

    'CreditHistory': [
        'Good', 'Poor', 'Good', 'Good',
        'Poor', 'Poor', 'Good', 'Poor'
    ],

    'EmploymentType': [
        'Salaried', 'Self-Employed',
        'Salaried', 'Self-Employed',
        'Salaried', 'Self-Employed',
        'Salaried', 'Self-Employed'
    ],

    'DefaultRisk': [
        'Low', 'High', 'Low', 'Low',
        'High', 'High', 'Low', 'High'
    ]

})

data = data.astype('category')

print("Dataset:\n")
print(data)

# Create Bayesian Network
model = DiscreteBayesianNetwork([

    ('IncomeStability', 'DefaultRisk'),
    ('CreditHistory', 'DefaultRisk'),
    ('EmploymentType', 'DefaultRisk')

])

# Train model
model.fit(data, estimator=MaximumLikelihoodEstimator)

print("\nConditional Probability Distributions (CPDs):")

for cpd in model.get_cpds():
    print(cpd)

# Inference
inference = VariableElimination(model)


result = inference.query(

    variables=['DefaultRisk'],

    evidence={
        'IncomeStability': 'High',
        'CreditHistory': 'Good'
    }

)

print("\nProbability of Default Risk:\n")
print(result)