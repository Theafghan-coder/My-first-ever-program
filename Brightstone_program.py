orders = [
    {"product": "Footballs", "customer": "PostNL", "quantity": 10, "price": 200.05,},
    {"product": "Laptops", "customer": "DHL", "quantity": 5, "price": 113.10,},
    {"product": "Monitors", "customer": "PostNL", "quantity": 7, "price": 300.00,},
    {"product": "Keyboards", "customer": "PostNL", "quantity": 10, "price": 200.05,},
    {"product": "Mice", "customer": "DHL", "quantity": 5, "price": 113.10,},
    {"product": "Headsets", "customer": "PostNL", "quantity": 7, "price": 300.00,},
    {"product": "Webcams", "customer": "PostNL", "quantity": 10, "price": 200.05,},
    {"product": "Desktops", "customer": "DHL", "quantity": 5, "price": 113.10,},
    {"product": "Chairs", "customer": "PostNL", "quantity": 7, "price": 300.00,},
    {"product": "Printers", "customer": "PostNL", "quantity": 10, "price": 200.05,},
    {"product": "Scanners", "customer": "DHL", "quantity": 5, "price": 113.10,},
    {"product": "Cables", "customer": "PostNL", "quantity": 7, "price": 300.00,},
    {"product": "Tablets", "customer": "PostNL", "quantity": 10, "price": 200.05,},
    {"product": "Smartphones", "customer": "DHL", "quantity": 5, "price": 113.10,},
    {"product": "Iphones", "customer": "PostNL", "quantity": 7, "price": 400.00,},
]

def show_all_orders():
    for order in orders:
        print(f"Product: {order['product']}, Customer: {order['customer']}, Quantity: {order['quantity']}, Price: €{order['price']:.2f}")

def show_total_revenue():
    total = 0
    for order in orders:
        total += (order['quantity']) * (order['price'])
    print(f"Total revenue: €{total:.2f}")

def show_number_of_orders():
    print(f"Number of orders: {len(orders)}")

def show_most_expensive_product():
    most_expensive = orders[0]
    for order in orders:
        if order['price'] > most_expensive['price']:
            most_expensive = order
    print(f"Most expensive product: {most_expensive['product']}, Price: €{most_expensive['price']:.2f}")

while True:
    print("1. Show all orders")
    print("2. Show the total revenue")
    print("3. Show the number of orders")
    print("4. Show the most expensive product")
    print("5. Quit")
    choice = input("Enter your choice (1-5): ")
    if choice == "1":
        show_all_orders()
    elif choice == "2":
        show_total_revenue()
    elif choice == "3":
        show_number_of_orders()
    elif choice == "4":
        show_most_expensive_product()
    elif choice == "5":
        print("Quitting...")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")
