class Car:
    def __init__(self, model, color, reg_number):
        self.model = model
        self.color = color
        self.reg_number = reg_number

    def accelerate(self):
        print("Yeah, I can accelerate")

    def brake(self):
        print("Yeah, I can brake")

    class Gearbox:
        def __init__(self, number_of_shafts, size_of_cylinder):
            self.number_of_shafts = number_of_shafts
            self.size_of_cylinder = size_of_cylinder

        def change_gears(self):
            print("Yeah, I can change gears")

        def gear_box_oil_sesnsor(self):
            print("yeah, I can track gear box oil levels")

first_car = Car("Toyota","White","KDQ001Q")
first_car.accelerate()

first_gear_box = first_car.Gearbox("10","3L")
first_gear_box.gear_box_oil_sesnsor()