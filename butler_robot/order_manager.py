import os

def main():

    print("\n===== Butler Robot Order Manager =====\n")

    print("1. Table1")
    print("2. Table2")
    print("3. Table3")

    choice = input("\nSelect Table: ")

    if choice == "1":
        table = "Table1"

    elif choice == "2":
        table = "Table2"

    elif choice == "3":
        table = "Table3"

    else:
        print("Invalid Selection")
        return

    print(f"\nOrder received for {table}")

    food_ready = input(
        "\nKitchen Confirmation (y/n): "
    )

    if food_ready.lower() != "y":
        print("Kitchen Timeout")
        print("Returning Home")
        return

    customer_ready = input(
        "\nCustomer Confirmation (y/n): "
    )

    if customer_ready.lower() != "y":
        print("Customer Not Available")
        print("Return Kitchen -> Home")
        return

    print("\nStarting Delivery Mission...")

    os.system(
        "ros2 run butler_robot mission_executor"
    )

if __name__ == "__main__":
    main()
