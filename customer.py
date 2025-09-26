class Customer:
    def __init__(self, first_name: str, family_name: str, age: int):
        self.first_name = first_name
        self.family_name = family_name
        self.age = age

    def full_name(self) -> str:
        return f"{self.first_name} {self.family_name}"


ken = Customer(first_name="Ken", family_name="Tanaka", age=15)
tom = Customer(first_name="Tom", family_name="Ford", age=57)
ieyasu = Customer(first_name="Ieyasu", family_name="Tokugawa", age=75)

print(ken.full_name())
print(tom.full_name())
print(ieyasu.full_name())

print(ken.age)
print(tom.age)
print(ieyasu.age)


class Customer:
    def __init__(self, first_name, family_name, age):
        self.first_name = first_name
        self.family_name = family_name
        self.age = age

    def full_name(self):
        return f"{self.first_name} {self.family_name}"

    def entry_fee(self):
        if self.age < 20:
            return 1000  # こども料金
        elif self.age < 65:
            return 1500  # おとな料金
        else:
            return 1200  # シニア料金

    def info_csv(self):
        return f"{self.full_name()},{self.age},{self.entry_fee()}"


# インスタンス作成
ken = Customer(first_name="Ken", family_name="Tanaka", age=15)
tom = Customer(first_name="Tom", family_name="Ford", age=57)
ieyasu = Customer(first_name="Ieyasu", family_name="Tokugawa", age=75)

# 出力確認
print(ken.info_csv())     # "Ken Tanaka,15,1000"
print(tom.info_csv())     # "Tom Ford,57,1500"
print(ieyasu.info_csv())  # "Ieyasu Tokugawa,75,1200"
