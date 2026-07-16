import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from goods.base_drink import BaseDrink


class MilkCapTea(BaseDrink):

    def __init__(self, name: str, price: float, milk_cap_cost: float = 3.5):

        super().__init__(name, price)
        self.__milk_cap_cost = milk_cap_cost

    def get_milk_cap_cost(self) -> float:
        return self.__milk_cap_cost

    def get_final_price(self, buy_num: int) -> float:
        total_origin = self.price * buy_num
        total_after_shop = total_origin * self.shop_discount
        if buy_num >= 2:
            total_after_shop = total_after_shop - 3
        final_price = round(total_after_shop, 2)
        print("=====")
        return final_price


if __name__ == "__main__":
    milk_tea = MilkCapDrink("芝士奶盖绿茶", 14, 3.5)
    print("购买1杯价格：", milk_tea.get_final_price(1))
    print("购买2杯价格：", milk_tea.get_final_price(2))
    print("单杯奶盖成本：", milk_tea.get_milk_cap_cost())

