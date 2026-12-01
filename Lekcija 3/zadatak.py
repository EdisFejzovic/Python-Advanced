loyalty_members = {"Alice", "Bob", "Charlie"}


customer = input("Enter customer name: ")

if customer in loyalty_members:
    print("Customer is part of the loyalty program.")
    print("Give customer discounts and  benefits.")
else:
    print("Customer is not part of the loyalty program.")