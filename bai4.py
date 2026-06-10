import logging

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active",
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active",
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched",
    },
]

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
)


def display_roster(roster_list):
    if len(roster_list) == 0:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(
        f"{'ID':<8} {'Tên tuyển thủ':<20} {'Vị trí':<15} {'Lương':<12} {'Trạng thái'}"
    )
    print("-" * 80)

    for player in roster_list:
        try:
            status = player.get("status", "Unknown")
            name = player["name"]

            if status == "Benched":
                name += " [DỰ BỊ]"

            print(
                f"{player['player_id']:<8} "
                f"{name:<20} "
                f"{player['role']:<15} "
                f"{player['salary']:<12} "
                f"{status}"
            )

        except KeyError:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")

    logging.info("Coach viewed the team roster.")


def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")

    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    is_flag = 0

    for player in roster_list:
        if player["player_id"] == player_id:
            is_flag = 1
            break

    if is_flag:
        print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
        logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
        return

    player_name = input("Nhập tên tuyển thủ: ").strip().title()
    role = input("Nhập vị trí thi đấu: ").strip().title()

    while True:
        try:
            salary = float(input("Nhập mức lương hàng tháng: "))

            if salary > 0:
                break

            print("Lương phải là số dương. Vui lòng nhập lại.")

        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")

    roster_list.append(
        {
            "player_id": player_id,
            "name": player_name,
            "role": role,
            "salary": salary,
            "status": "Active",
        }
    )

    print(f"Thành công: Đã chiêu mộ tuyển thủ {player_name}.")
    logging.info(f"Signed new player {player_name} with salary {salary}")


def update_player_status(roster_list):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")

    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()

    is_flag = 0

    for player in roster_list:
        if player["player_id"] == player_id:
            is_flag = 1

            print(f"\nTuyển thủ: {player['name']}")
            print(f"Vị trí: {player['role']}")
            print(f"Lương hiện tại: {player['salary']}")
            print(f"Trạng thái hiện tại: {player['status']}")

            print("\n1. Cập nhật lương")
            print("2. Cập nhật trạng thái")

            choice = input("Chọn chức năng cập nhật (1-2): ")

            if choice == "1":
                while True:
                    try:
                        new_salary = float(input("Nhập mức lương mới: "))

                        if new_salary > 0:
                            old_salary = player["salary"]
                            player["salary"] = new_salary

                            print(
                                f"Thành công: Đã cập nhật lương cho tuyển thủ {player_id}."
                            )

                            logging.info(
                                f"Updated player {player_id} salary from "
                                f"{old_salary} to {new_salary}"
                            )

                            break

                        print("Lương phải là số dương. Vui lòng nhập lại.")

                    except ValueError:
                        print("Lương phải là số. Vui lòng nhập lại.")

            elif choice == "2":
                print("\n1. Active")
                print("2. Benched")

                status_choice = input("Nhập lựa chọn trạng thái (1-2): ")

                if status_choice == "1":
                    player["status"] = "Active"
                elif status_choice == "2":
                    player["status"] = "Benched"

                print(f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")

                logging.info(f"Updated player {player_id} status to {player['status']}")

            break

    if not is_flag:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")


def calculate_actual_pay(player_dict):
    if player_dict["status"] == "Active":
        return player_dict["salary"]

    return player_dict["salary"] * 0.5


def generate_payroll_report(roster_list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")

    if len(roster_list) == 0:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    total_payroll = 0

    print(
        f"{'ID':<8} {'Tên tuyển thủ':<15} {'Trạng thái':<12} "
        f"{'Lương gốc':<15} {'Lương thực nhận'}"
    )

    print("-" * 80)

    try:
        for player in roster_list:
            actual_pay = calculate_actual_pay(player)

            print(
                f"{player['player_id']:<8} "
                f"{player['name']:<15} "
                f"{player['status']:<12} "
                f"{player['salary']:<15} "
                f"{actual_pay}"
            )

            total_payroll += actual_pay

    except KeyError as e:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        logging.error(f"Missing key while generating payroll report: {e}")
        total_payroll = 0

    print("-" * 80)
    print(f"Tổng quỹ lương hàng tháng: {total_payroll}")

    logging.info(f"Generated monthly payroll report. Total: {total_payroll}")


if __name__ == "__main__":
    while True:
        choice = input(
            """
===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====
1. Xem đội hình thi đấu hiện tại
2. Chiêu mộ tuyển thủ mới
3. Cập nhật lương & Trạng thái thi đấu
4. Báo cáo quỹ lương hàng tháng
5. Thoát hệ thống
==================================================
Chọn chức năng (1-5):
"""
        )

        match choice:
            case "1":
                display_roster(roster)

            case "2":
                sign_player(roster)

            case "3":
                update_player_status(roster)

            case "4":
                generate_payroll_report(roster)

            case "5":
                logging.info("Roster management system closed.")
                print("Cảm ơn bạn đã sử dụng hệ thống.")
                break

            case _:
                print("Lựa chọn không hợp lệ.")
                logging.warning("Invalid menu choice selected")
