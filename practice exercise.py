# 1 - Bug details
project_name = input("Enter the project name: ")
bug_id = input("Enter the bug ID: ")
bug_description = input("Enter the bug description: ")

# 2 - Bug severity score
severity_score = int(input("Enter the bug severity score (1-5): "))

# 3 - Estimated hours to fix the bug
estimated_hours = float(input("Enter the estimated hours to fix the bug: "))

# 4 - Horly rate of the developer
hourly_rate = float(input("Enter the hourly rate of the developer: "))

# 5 - Bug is reproducible (yes/no)
reproducible = input("Is the bug reproducible? (yes/no): ").lower()

# 6 - Calculate the total cost to fix the bug
total_cost = estimated_hours * hourly_rate

# 7 - Calculate testing time (25%hours of estimated hours)
testing_time = estimated_hours * 0.25

# 8 - Total time to fix the bug (estimated hours + testing time)
total_hours = estimated_hours + testing_time
test_cost = testing_time * hourly_rate
total_cost_with_testing = total_cost + test_cost

# 9 - Comparison operators
is_critical = severity_score >= 4
require_more_time = estimated_hours > 8
exceed_budget = total_cost_with_testing > 1000
urgent_attention = is_critical and reproducible == "yes"

# 10 - Display formatted bug report
print("\n--- Bug Report ---")

print(f"Project Name: {project_name}")
print(f"Bug ID: {bug_id}")
print(f"Bug Description: {bug_description}")
print(f"Severity Score: {severity_score}")
print(f"Estimated Hours to Fix: {estimated_hours:.2f} hours")
print(f"Hourly Rate: ${hourly_rate:.2f}")
print(f"Reproducible: {reproducible.capitalize()}")


print(f"\n---Cost Details---")
print(f"Total Cost to Fix the Bug: ${total_cost:.2f}")
print(f"Testing Time (25%)    : {testing_time:.2f} hours")
print(f"Testing Cost          : ${test_cost:.2f}")
print(f"Total Development Time: {total_hours:.2f} hours")
print(f"Total Estimated Cost  : ${total_cost:.2f}")

print("\n---Bug Analysis---")
print(f"Is Critical: {is_critical}")
print(f"Requires More Time: {require_more_time}")
print(f"Exceeds Budget: {exceed_budget}")
print(f"Urgent Attention Needed: {urgent_attention}")

print("=== End of Bug Report ===")

