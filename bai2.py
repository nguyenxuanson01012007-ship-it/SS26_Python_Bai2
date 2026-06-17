"""
Câu 1:
Thể hiện tính Đa hình vì cùng gọi use_ultimate() nhưng mỗi tướng thực hiện một chiêu khác nhau.

Câu 2:
Lỗi xảy ra khi giao tranh bắt đầu và hệ thống gọi hero.use_ultimate() trên Assassin. Báo lỗi muộn dễ làm game crash giữa trận.

Câu 3:
Nếu dùng ABC và @abstractmethod, lỗi sẽ xuất hiện ngay khi tạo đối tượng Assassin() (lúc loading trận đấu).

Câu 4:
Fail Fast giúp phát hiện lỗi sớm, ngăn đối tượng không hợp lệ tham gia trận đấu.
"""

from abc import ABC, abstractmethod

class Hero(ABC):

    @abstractmethod
    def use_ultimate(self):
        pass

class Mage(Hero):

    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

class Assassin(Hero):

    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


print("--- LOADING TRẬN ĐẤU ---")

team_heroes = [Mage(), Assassin()]

print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")

for hero in team_heroes:
    hero.use_ultimate()