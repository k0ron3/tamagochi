class Pet:
    def __init__(self, name):
        self.name = name
        # скрытые поля
        self.__hunger = 50
        self.__happy = 50

    @property
    def hunger(self):
        return self.__hunger

    @property
    def happiness(self):
        return self.__happy

    # тут дублирование кода, но так проще
    def change_hunger(self, amount):
        new_val = self.__hunger + amount
        if new_val < 0:
            self.__hunger = 0
        elif new_val > 100:
            self.__hunger = 100
        else:
            self.__hunger = new_val

    def change_happiness(self, amount):
        # почти то же самое что выше
        new_val = self.__happy + amount
        if new_val < 0:
            self.__happy = 0
        elif new_val > 100:
            self.__happy = 100
        else:
            self.__happy = new_val

    def feed(self):
        self.change_hunger(-20)
        self.change_happiness(10)
        # print(f"покормил {self.name}")  # для отладки

    def make_sound(self):
        return "..."


class Cat(Pet):
    def __init__(self, name):
        super().__init__(name)
        self.type = "Кот"
        # self.mood = "happy"

    def feed(self):
        # коты едят больше
        self.change_hunger(-30)
        self.change_happiness(20)

    def make_sound(self):
        return f"{self.name}: Мяу!"


class Robot(Pet):
    def __init__(self, name):
        super().__init__(name)
        self.type = "Робот"
        self.__battery = 100

    @property
    def battery(self):
        return self.__battery

    def feed(self):
        # робот тратит батарею
        self.__battery = self.__battery - 10
        if self.__battery < 0:
            self.__battery = 0
        self.change_hunger(-50)

    def make_sound(self):
        return f"{self.name}: Бип-буп!"