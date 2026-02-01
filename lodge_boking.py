import mysql.connector

# Database connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",
    database="lodging_booking"
)

cursor = conn.cursor()

# Add Customer
def add_customer():
    name = input("Enter customer name: ")
    phone = input("Enter phone number: ")

    query = "INSERT INTO customers (name, phone) VALUES (%s, %s)"
    cursor.execute(query, (name, phone))
    conn.commit()
    print("Customer added successfully!")

# View Rooms
def view_rooms():
    cursor.execute("SELECT * FROM rooms")
    rooms = cursor.fetchall()

    print("\nAvailable Rooms:")
    for room in rooms:
        print(room)

# Book Room
def book_room():
    customer_id = int(input("Enter customer ID: "))
    room_id = int(input("Enter room ID: "))
    days = int(input("Enter number of days: "))

    cursor.execute("SELECT price FROM rooms WHERE room_id = %s AND status='Available'", (room_id,))
    result = cursor.fetchone()

    if result:
        price = result[0]
        total = price * days

        cursor.execute(
            "INSERT INTO bookings (customer_id, room_id, days, total_price) VALUES (%s, %s, %s, %s)",
            (customer_id, room_id, days, total)
        )

        cursor.execute(
            "UPDATE rooms SET status='Booked' WHERE room_id=%s",
            (room_id,)
        )

        conn.commit()
        print("Room booked successfully!")
        print("Total Amount:", total)
    else:
        print("Room not available!")

# Cancel Booking
def cancel_booking():
    booking_id = int(input("Enter booking ID: "))

    cursor.execute("SELECT room_id FROM bookings WHERE booking_id=%s", (booking_id,))
    result = cursor.fetchone()

    if result:
        room_id = result[0]

        cursor.execute("DELETE FROM bookings WHERE booking_id=%s", (booking_id,))
        cursor.execute("UPDATE rooms SET status='Available' WHERE room_id=%s", (room_id,))
        conn.commit()
        print("Booking cancelled successfully!")
    else:
        print("Invalid booking ID!")

# Main Menu
while True:
    print("\n--- Lodge Booking System ---")
    print("1. Add Customer")
    print("2. View Rooms")
    print("3. Book Room")
    print("4. Cancel Booking")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_customer()
    elif choice == '2':
        view_rooms()
    elif choice == '3':
        book_room()
    elif choice == '4':
        cancel_booking()
    elif choice == '5':
        print("Thank you for using the system!")
        break
    else:
        print("Invalid choice! Try again.")