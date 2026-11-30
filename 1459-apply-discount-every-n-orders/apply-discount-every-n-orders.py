class Cashier:

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.customer_count = 0

        # Map product ID to its price
        self.price_map = {}

        for i in range(len(products)):
            self.price_map[products[i]] = prices[i]

    def getBill(self, product: List[int], amount: List[int]) -> float:

        self.customer_count += 1
        bill = 0

        # Calculate original bill
        for i in range(len(product)):
            bill += self.price_map[product[i]] * amount[i]

        # Apply discount to every nth customer
        if self.customer_count % self.n == 0:
            bill = bill * (100 - self.discount) / 100

        return float(bill)