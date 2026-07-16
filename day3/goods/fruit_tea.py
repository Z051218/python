import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from goods.base_drink import BaseDrink


class FruitTea(BaseDrink):
    def __init__(self, name: str, price: float):
        super().__init__(name, price)
        self.type = "水果茶"
    def get_final_price(self, buy_num: int) -> float:
        total_origin = self.price * buy_num
        after_shop = total_origin * self.shop_discount
        final_price = after_shop * 0.95
        print("=====")
        return round(final_price, 2)

    def print_ticket(self, buy_num: int):
        super().print_ticket(buy_num)
        print(f"【专属福利】果茶享额外95折优惠！")


if __name__ == "__main__":
    peach_tea = FruitTea("水蜜桃果茶", 13)
    total = peach_tea.get_final_price(3)
    print(f"3杯果茶合计总价：{total} 元")
    peach_tea.print_ticket(3)



