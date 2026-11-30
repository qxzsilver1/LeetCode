class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.product_prices = dict(zip(products, prices))
        self.curr_customer_num = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        num_products = len(product)
        bill_total = sum([self.product_prices[product[i]] * amount[i] for i in range(num_products)])

        self.curr_customer_num += 1

        if self.curr_customer_num % self.n == 0:
            bill_total *= ((100 - self.discount) / 100)
        
        return bill_total


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
