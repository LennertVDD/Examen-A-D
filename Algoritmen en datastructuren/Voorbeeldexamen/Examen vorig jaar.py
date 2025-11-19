import random
import csv

class Batch:
    def __init__(self,quantity,cost_per_unit):
        self.quantity = quantity
        self.cost_per_unit = cost_per_unit
    def __str__(self):
        return f"Batch(quantity={self.quantity}, cost_per_unit={self.cost_per_unit})"


class Product:
    def __init__(self,product_name,holding_cost,stockout_penalty):
        self.product_name = product_name
        self.batches = []
        self.holding_cost = holding_cost
        self.stockout_penalty = stockout_penalty

    def add_batch(self,quantity,cost_per_unit):
        batch = Batch(quantity,cost_per_unit)
        self.batches.append(batch)

    def fulfill_demand(self,demand):
        remaining_demand = demand
        while remaining_demand > 0:
            top_batch= self.batches[-1]
            if remaining_demand < top_batch.quantity:
                top_batch.quantity -= remaining_demand
                remaining_demand = 0
            elif remaining_demand==top_batch.quantity:
                self.batches.pop()
                remaining_demand = 0
            else:
                self.batches.pop()
                remaining_demand -= top_batch.quantity
        if remaining_demand > 0:
            return remaining_demand*self.stockout_penalty
        return 0

    def calculate_holding_cost(self):
        som = 0
        for batch in self.batches:
            som += batch.quantity*self.holding_cost
        return som

    def __str__(self):
        lines = [f"Product {self.product_name}:"]
        for batch in self.batches:
            lines.append(f" {batch}")
        return "\n".join(lines)


class Inventory_Manager:
    def __init__(self,product_name):
        self.product_name = product_name
        self.products = {}

    def add_product(self,product_name,holding_cost,stockout_penalty):
        product = Product(product_name,holding_cost,stockout_penalty)
        if product in self.products:
            return f"Product {self.product_name} already exists"
        else:
            self.products[product_name] = product

    def restock_product(self, product_name, quantity, cost_per_unit):
        product = self.products.get(product_name)
        if product is None:
            print(f"Product {product_name} not found")
        else:
            product.add_batch(quantity, cost_per_unit)

    def simulate_demand(self,min_demand,max_demand):
        demand = {}
        for name in self.products:
            demand[name] = random.randint(min_demand,max_demand)
        return demand

    def simulate_day(self,demand):
        total_holding_cost = 0
        total_stockout_cost = 0
        for name, product in self.products.items():
            product_demand = demand.get(name, 0)
            stockout_cost = product.fulfill_demand(product_demand)
            holding_cost = product.calculate_holding_cost()
            total_stockout_cost += stockout_cost
            total_holding_cost += holding_cost
        return total_holding_cost, total_stockout_cost

    def save_to_csv(self, filename):
        with open(filename, mode="w", newline="") as f:
            writer = csv.writer(f)
            for product_name, product in self.products.items():
                for batch in product.batches:
                    writer.writerow([product_name, batch.quantity, batch.cost_per_unit])

    def load_from_csv(self,filename):
        with open(filename, mode="r", newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) != 3:
                    continue
                product_name, quantity_str, cost_str = row
                quantity = int(quantity_str)
                cost_per_unit = float(cost_str)
                if product_name not in self.products:
                    self.add_product(product_name, holding_cost=0.0, stockout_penalty=0.0)
                self.restock_product(product_name, quantity, cost_per_unit)

    def print_inventory(self):
        print("Current Inventory:")
        for product in self.products.values():
            print(product)
            print()

def main():
    inv = Inventory_Manager()

    # Twee producten toevoegen
    inv.add_product("Widget", holding_cost=0.1, stockout_penalty=5.0)
    inv.add_product("Gadget", holding_cost=0.2, stockout_penalty=7.0)

    # Voor elk product minstens 2 batches
    inv.restock_product("Widget", quantity=100, cost_per_unit=2.5)
    inv.restock_product("Widget", quantity=50, cost_per_unit=2.0)

    inv.restock_product("Gadget", quantity=70, cost_per_unit=3.0)
    inv.restock_product("Gadget", quantity=30, cost_per_unit=3.5)

    # Voorraad printen
    inv.print_inventory()

    # Vraag simuleren
    demand = inv.simulate_demand()
    print("Simulated demand:", demand)

    # Dag simuleren
    holding_cost, stockout_cost = inv.simulate_day(demand)
    print(f"Total holding cost: {holding_cost}")
    print(f"Total stockout cost: {stockout_cost}")

    # Voorraad opslaan naar CSV
    inv.save_to_csv("inventory.csv")
    print("Inventory saved to inventory.csv")


if __name__ == "__main__":
    main()

