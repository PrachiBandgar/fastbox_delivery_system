from utils import euclidean_distance


class DeliveryManager:

    def __init__(self, warehouses, agents, packages):

        self.warehouses = warehouses
        self.agents = agents
        self.packages = packages

        self.agent_stats = {
            agent_id: {
                "packages_delivered": 0,
                "total_distance": 0.0,
                "efficiency": 0.0
            }
            for agent_id in agents
        }

        self.current_locations = {
            agent_id: location[:]
            for agent_id, location in agents.items()
        }

    def assign_and_deliver(self):

        for package in self.packages:

            warehouse_id = package["warehouse"]
            destination = package["destination"]

            warehouse_location = self.warehouses[warehouse_id]

            nearest_agent = None
            minimum_distance = float("inf")

            # Find nearest agent
            for agent_id, location in self.current_locations.items():

                distance = euclidean_distance(
                    location,
                    warehouse_location
                )

                if (
                    distance < minimum_distance or
                    (
                        distance == minimum_distance and
                        (
                            nearest_agent is None or
                            agent_id < nearest_agent
                        )
                    )
                ):
                    minimum_distance = distance
                    nearest_agent = agent_id

            # Warehouse to destination distance
            warehouse_to_destination = euclidean_distance(
                warehouse_location,
                destination
            )

            total_trip = (
                minimum_distance +
                warehouse_to_destination
            )

            # Update statistics
            self.agent_stats[nearest_agent][
                "packages_delivered"
            ] += 1

            self.agent_stats[nearest_agent][
                "total_distance"
            ] += total_trip

            # Update current location
            self.current_locations[
                nearest_agent
            ] = destination

    def calculate_efficiency(self):

        for agent_id, stats in self.agent_stats.items():

            delivered = stats["packages_delivered"]

            if delivered > 0:

                stats["efficiency"] = round(
                    stats["total_distance"] / delivered,
                    2
                )

            stats["total_distance"] = round(
                stats["total_distance"],
                2
            )

    def get_best_agent(self):

        return min(
            self.agent_stats,
            key=lambda agent_id: (

                self.agent_stats[agent_id]["efficiency"]
                if self.agent_stats[agent_id][
                    "packages_delivered"
                ] > 0
                else float("inf"),

                -self.agent_stats[agent_id][
                    "packages_delivered"
                ],

                agent_id
            )
        )