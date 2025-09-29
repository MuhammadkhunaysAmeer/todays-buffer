class vehicles:
    def __init__(vehicletype):
        print("vehicle is a ", vehicletype)
class car(vehicles):
    def __init__(self):
        vehicles.__init__('car')
print(issubclass(car, vehicles))
print(issubclass(car, list))
print(issubclass(car, car))
print(issubclass(car, (list,vehcles)))        