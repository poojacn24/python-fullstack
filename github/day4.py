############## object and class########
class employee:
    def __init__(self,name,age,salary,department):
        self.name=name
        self.age=age
        self.salary=salary
        self.department=department

    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Salary:",self.salary)
        print("Department:",self.department)

e1=employee("John",30,50000,"IT")
e2=employee("Alice",25,28000,"HR")
e1.display()
print()
e2.display()
print()

########################## multi-level inheritance ####################################

class Animal:
    def eat(self):
        print("Eating")
class Dog(Animal):
    def bark(self):
        print("Barking")
d = Dog()
d.eat()
d.bark()

######################## multiple inheritance ########################################

class grandfather:
    def house(self):
        print("grandfather has a house")
class father(grandfather):
    def car(self):
        print("father has a car")
class son(father):
    def bike(self):
        print("son has a bike")
s=son()
s.house()
s.car()
s.bike()

#################hierarchichal inheritance

class father:
    def father_property(self):
        print("Father's property")

class son(father):
    def mother_property(self):
        print("Mother's property")

class daughter(father):
    def son_property(self):
        print("Son's property")
s=son()
s.father_property()
s.mother_property()

############# polymorphism ##########

class car:
    def move(self):
        print("Car is moving")
class boat:
    def move(self):
        print("Boat is sailing")
class plane:
    def move(self):
        print("Plane is flying")
vehicles=[car(),boat(),plane()]
for vehicle in vehicles:
    vehicle.move()


############# abstarct method ############

class vehicle(ABC):
    def start(self):
        pass
class Car(vehicle):
    def start(self):
        print("Car start with a key")
class Bike(vehicle):
    def start(self):
        print("Bike starts with a button")
car=Car()
car.start()
bike=Bike()
bike.start()

############ without Encapsulation #################

class student:
    def__init__(self,name,marks):
        self.name=name
        self.marks=marks
    def get_marks(self):
        return self.marks
    def set_marks(self,marks):
        if marks>0 and marks<=100:
            self.marks=marks
        else:
            print("Invalid marks.")
student=student("JOhn",90)
print(student.get_marks())
student.set_marks(80)
print()


########### with encapsulation ###########

"""class student:
    def__init__(self,name,marks):
        self.name=name
        self.marks=marks
students=student("John",90)
print(students.name)
print(students.marks)
students.marks=500
print(students.marks)"""


#################### Mini project #######################

from abc import ABC,abstractmethod
#abstarct class
class Employee(ABC):
    def__init__(self,name,salary)
        self.name=name
    #Encapsulation(double underscore)
        self.__salary=salary
    @abstarct method
    def calculate_salary(self):
        pass
    def display(self):
        print("Name:",self.name)
        print("Salary:",self.calculate_salary())
#Inheritance
class Developer(Employee):
    def calculate_salary(self):
        #DEveloper gets 10% bonus
        bonus=self.get_salary()*0.10
        return self.get_salary()+bonus
#Inheritance
class Manager(Employee):
    def calculate_salary(self):
        #Manager gets 20% bonus
        bonus=self.get_salary()*0.20
        return self.get_salary()+bonus
#Objects
developer=Developer("Rahul",30000)
manager=Manager("Priya",50000)
developer.display()
print()
manager.display()