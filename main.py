from planner import plan_task
from researcher import research_topic
from reflector import reflect_answer

query = input("Enter your research topic: ")

print("\nPlanning Task...\n")

steps = plan_task(query)

for step in steps:
    print(step)

print("\nSearching Information...\n")

research = research_topic(query)

print(research)

print("\nReflecting and Improving Output...\n")

final_output = reflect_answer(research)

print(final_output)