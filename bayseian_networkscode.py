from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

travel_model = DiscreteBayesianNetwork([
    ('Weather', 'FlightDelay'),
    ('FlightDelay', 'MissedConnection'),
    ('Traffic', 'MissedConnection')
])

weather_cpd = TabularCPD(
    variable='Weather',
    variable_card=2,
    values=[
        [0.7],
        [0.3]
    ]
)

traffic_cpd = TabularCPD(
    variable='Traffic',
    variable_card=2,
    values=[
        [0.6],
        [0.4]
    ]
)

flight_delay_cpd = TabularCPD(
    variable='FlightDelay',
    variable_card=2,
    values=[
        [0.9, 0.2],
        [0.1, 0.8]
    ],
    evidence=['Weather'],
    evidence_card=[2]
)

missed_connection_cpd = TabularCPD(
    variable='MissedConnection',
    variable_card=2,
    values=[
        [0.95, 0.60, 0.50, 0.10],
        [0.05, 0.40, 0.50, 0.90]
    ],
    evidence=['FlightDelay', 'Traffic'],
    evidence_card=[2, 2]
)

travel_model.add_cpds(
    weather_cpd,
    traffic_cpd,
    flight_delay_cpd,
    missed_connection_cpd
)

print("Model Valid:", travel_model.check_model())

travel_inference = VariableElimination(travel_model)

print("\nScenario 1: Bad Weather + Heavy Traffic")

result1 = travel_inference.query(
    variables=['MissedConnection'],
    evidence={
        'Weather': 1,
        'Traffic': 1
    }
)

print(result1)

print("\nScenario 2: Good Weather + Normal Traffic")

result2 = travel_inference.query(
    variables=['MissedConnection'],
    evidence={
        'Weather': 0,
        'Traffic': 0
    }
)

print(result2)

print("\nScenario 3: Bad Weather Only")

result3 = travel_inference.query(
    variables=['MissedConnection'],
    evidence={
        'Weather': 1
    }
)

print(result3)