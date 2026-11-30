# Problem: Leetcode 1357 -Apply discount every n orders
# Difficulty: Medium
# Link: https://leetcode.com/problems/apply-discount-every-n-orders/description/
# Time Complexity: O(n)
# Space Complexity: O(n) 
# Approach: To avoid any indexing problems we can just load the products and their prices in a hashmap
# and then we can just keep checking them in a loop and multiplying with quantit of the product bought
# with a boolean flag we check if discount has to be applied or not and then at the end return the total value



class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount  = discount
        self.products = products
        self.prices = prices
        self.order_no = 0
        self.m = {}
        for i in range(len(self.products)):
            self.m[self.products[i]] = self.prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.order_no+=1
        total=0
        d = 0
        if self.order_no % self.n == 0:
            self.order_no = 0
            d = self.discount
        for i in range(len(product)):
            total+= self.m[product[i]] * amount[i]
            #avoid indexing problems with hashmap
            # not enough has collisions 
        #for i in range(len(product)):
        #    total+=(self.prices[product[i]-1] * amount[i])
        return total * ((100-d)/100)
            
            
            


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)