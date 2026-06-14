player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

# HÀM TÍNH THƯỞNG RP
def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)

# HÀM XỬ LÝ DANH SÁCH
def process_player_records(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in player_records:

        name = record[0]

        try:
            matches = record[1]
            mmr = record[2]

            mmr = int(mmr)

            bonus = calculate_bonus(matches, mmr)

            print(f"Tuyển thủ {name} nhận được {bonus} RP")

        except IndexError:
            print(f"Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue

    print("--- HOÀN TẤT ---")

# HÀM MAIN
def main():
    process_player_records(player_records)

# CHẠY CHƯƠNG TRÌNH
if __name__ == "__main__":
    main()