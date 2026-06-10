import logging


logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]



def find_ticket_by_id(tickets, ticket_id):
    """
    Tim ve theo ma.

    Args:
        tickets (list): Danh sach ve.
        ticket_id (str): Ma ve.

    Returns:
        dict | None
    """
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            return ticket
    return None


def get_positive_float(prompt):
    """
    Nhap so thuc > 0.
    """
    while True:
        try:
            value = float(input(prompt))

            if value <= 0:
                print("Gia ve phai lon hon 0. Vui long nhap lai.")
                continue

            return value

        except ValueError:
            print("Gia ve phai la so. Vui long nhap lai.")
            logging.warning(
                "Invalid price input while booking ticket"
            )


def get_positive_int(prompt):
    """
    Nhap so nguyen >= 0.
    """
    while True:
        try:
            value = int(input(prompt))

            if value < 0:
                print("So ghe phai >= 0. Vui long nhap lai.")
                continue

            return value

        except ValueError:
            print("So ghe phai la so nguyen. Vui long nhap lai.")


def calculate_total_revenue(ticket_list):
    """
    Tinh tong doanh thu hop le.

    Args:
        ticket_list (list)

    Returns:
        float
    """
    total = 0.0

    for ticket in ticket_list:
        try:
            if ticket["status"] == "Booked":
                total += ticket["price"]

        except KeyError as error:
            logging.error(
                f"Missing key while calculating revenue: {error}"
            )
            return 0.0

    return total




def display_tickets(tickets):
    """
    Hien thi danh sach ve.
    """
    if not tickets:
        print("Hien chua co ve nao trong he thong.")
        return

    print("\n--- DANH SACH VE ---")

    try:
        print(
            f"{'ID':<8}"
            f"{'Khach Hang':<25}"
            f"{'Gia':<12}"
            f"{'Trang Thai':<15}"
            f"{'Ghe'}"
        )

        for ticket in tickets:
            seat = ticket["seat"]

            status = ticket["status"]

            if status == "Cancelled":
                status += " [DA HUY]"

            print(
                f"{ticket['ticket_id']:<8}"
                f"{ticket['buyer_name']:<25}"
                f"{ticket['price']:<12}"
                f"{status:<15}"
                f"{seat[0]}-{seat[1]}"
            )

        logging.info("User viewed ticket list.")

    except KeyError as error:
        print(
            "\nLoi: Mot ve dang bi thieu du lieu, vui long kiem tra lai."
        )
        logging.error(
            f"Missing key while displaying ticket: {error}"
        )


def book_ticket(tickets):
    """
    Dat ve moi.
    """
    print("\n--- DAT VE MOI ---")

    ticket_id = input("Nhap ma ve: ").strip()

    if find_ticket_by_id(tickets, ticket_id):
        print(f"Loi: Ma ve {ticket_id} da ton tai.")
        logging.warning(
            f"Duplicate ticket ID entered: {ticket_id}"
        )
        return

    buyer_name = input("Nhap ten khach hang: ").strip()

    price = get_positive_float("Nhap gia ve: ")

    seat_row = input("Nhap khu vuc ghe: ").strip().upper()

    seat_number = get_positive_int(
        "Nhap so ghe: "
    )

    ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (seat_row, seat_number)
    }

    tickets.append(ticket)

    print(
        f"\nThanh cong: Da dat ve {ticket_id} "
        f"cho khach hang {buyer_name}."
    )

    logging.info(
        f"Booked new ticket {ticket_id} for {buyer_name}"
    )


def change_seat(tickets):
    """
    Doi cho ngoi.
    """
    print("\n--- DOI CHO NGOI ---")

    ticket_id = input(
        "Nhap ma ve can doi cho: "
    ).strip()

    ticket = find_ticket_by_id(
        tickets,
        ticket_id
    )

    if not ticket:
        print(
            f"Khong tim thay ve mang ma {ticket_id}."
        )

        logging.warning(
            f"Change seat failed - Ticket {ticket_id} not found"
        )
        return

    new_row = input(
        "Nhap khu vuc ghe moi: "
    ).strip().upper()

    new_seat = get_positive_int(
        "Nhap so ghe moi: "
    )

    # Tuple moi
    ticket["seat"] = (
        new_row,
        new_seat
    )

    print(
        f"\nThanh cong: Da doi cho ve "
        f"{ticket_id} sang {new_row}-{new_seat}."
    )

    logging.info(
        f"Seat changed for ticket "
        f"{ticket_id} to {new_row}-{new_seat}"
    )


def cancel_ticket(tickets):
    """
    Huy ve.
    """
    print("\n--- HUY VE ---")

    ticket_id = input(
        "Nhap ma ve can huy: "
    ).strip()

    ticket = find_ticket_by_id(
        tickets,
        ticket_id
    )

    if not ticket:
        print(
            f"Khong tim thay ve mang ma {ticket_id}."
        )

        logging.warning(
            f"Cancel ticket failed - Ticket {ticket_id} not found"
        )
        return

    if ticket["status"] == "Cancelled":
        print(
            f"Ve {ticket_id} da o trang thai Cancelled truoc do."
        )
        return

    ticket["status"] = "Cancelled"

    print(
        f"\nThanh cong: Ve {ticket_id} da duoc huy."
    )

    logging.warning(
        f"Ticket {ticket_id} has been cancelled."
    )


def calculate_revenue(tickets):
    """
    Bao cao doanh thu.
    """
    print("\n--- BAO CAO DOANH THU ---")

    booked_count = 0
    cancelled_count = 0

    try:
        for ticket in tickets:

            if ticket["status"] == "Booked":
                booked_count += 1

            elif ticket["status"] == "Cancelled":
                cancelled_count += 1

        revenue = calculate_total_revenue(
            tickets
        )

        print(
            f"Tong so ve da dat: {booked_count}"
        )

        print(
            f"Tong so ve da huy: {cancelled_count}"
        )

        print(
            f"Tong doanh thu hop le: {revenue}"
        )

        logging.info(
            f"Revenue report generated. Total: {revenue}"
        )

    except KeyError as error:
        print(
            "Loi: Mot ve dang bi thieu du lieu doanh thu."
        )

        logging.error(
            f"Missing key while calculating revenue: {error}"
        )


def show_menu():
    """
    Hien thi menu.
    """
    print("\n=== HE THONG QUAN LY VE RIKKEI ESPORTS ===")
    print("1. Xem danh sach ve da ban")
    print("2. Dat ve moi")
    print("3. Doi cho ngoi")
    print("4. Huy ve")
    print("5. Bao cao doanh thu")
    print("6. Thoat chuong trinh")
    print("========================================")




if __name__ == "__main__":

    while True:

        show_menu()

        choice = input(
            "Chon chuc nang (1-6): "
        ).strip()

        if choice == "1":
            display_tickets(ticket_db)

        elif choice == "2":
            book_ticket(ticket_db)

        elif choice == "3":
            change_seat(ticket_db)

        elif choice == "4":
            cancel_ticket(ticket_db)

        elif choice == "5":
            calculate_revenue(ticket_db)

        elif choice == "6":
            print(
                "\nCam on ban da su dung "
                "he thong quan ly ve Rikkei Esports."
            )

            logging.info(
                "Ticket management system closed."
            )

            break

        else:
            print(
                "Lua chon khong hop le. "
                "Vui long chon tu 1 den 6."
            )

            logging.warning(
                "Invalid menu choice selected"
            )