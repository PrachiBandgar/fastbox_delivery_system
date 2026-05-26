import json

from delivery_manager import DeliveryManager
from report_generator import ReportGenerator
from config import INPUT_FILE
from config import OUTPUT_FILE
from config import CSV_FILE


# ======================================================
# Load JSON Data
# ======================================================

with open(INPUT_FILE, "r") as file:
    data = json.load(file)

warehouses = data["warehouses"]
agents = data["agents"]
packages = data["packages"]


# ======================================================
# Initialize Delivery Manager
# ======================================================

manager = DeliveryManager(
    warehouses,
    agents,
    packages
)


# ======================================================
# Run Simulation
# ======================================================

manager.assign_and_deliver()

manager.calculate_efficiency()

best_agent = manager.get_best_agent()


# ======================================================
# Generate Reports
# ======================================================

ReportGenerator.generate_json_report(
    OUTPUT_FILE,
    manager.agent_stats,
    best_agent
)

ReportGenerator.generate_csv_report(
    CSV_FILE,
    manager.agent_stats,
    best_agent
)


# ======================================================
# Console Output
# ======================================================

print("=" * 50)
print("FASTBOX DELIVERY SYSTEM")
print("=" * 50)

for agent_id, stats in manager.agent_stats.items():

    print(f"\nAgent: {agent_id}")
    print(f"Packages Delivered: {stats['packages_delivered']}")
    print(f"Total Distance: {stats['total_distance']}")
    print(f"Efficiency: {stats['efficiency']}")

print("\n" + "=" * 50)
print(f"BEST AGENT: {best_agent}")
print("=" * 50)

print("\nReport generated successfully.")