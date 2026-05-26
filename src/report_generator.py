import json
import csv


class ReportGenerator:

    @staticmethod
    def generate_json_report(output_path, agent_stats, best_agent):

        final_report = {
            **agent_stats,
            "best_agent": best_agent
        }

        with open(output_path, "w") as file:
            json.dump(final_report, file, indent=4)


    @staticmethod
    def generate_csv_report(csv_path, agent_stats, best_agent):

        with open(csv_path, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Agent ID",
                "Packages Delivered",
                "Total Distance",
                "Efficiency"
            ])

            stats = agent_stats[best_agent]

            writer.writerow([
                best_agent,
                stats["packages_delivered"],
                stats["total_distance"],
                stats["efficiency"]
            ])