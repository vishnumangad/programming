import random
from turtle import Turtle
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10
class CarManager(Turtle):
     def __init__(self):
          super().__init__()
          self.hideturtle()
          self.all_cars=[]
          self.car_speed=STARTING_MOVE_DISTANCE
     def create_car(self):
          car=Turtle()
          car.shape('square')
          car.penup()
          car.shapesize(1,2)
          car.color(random.choice(COLORS))
          car.goto(300, random.randint(-250,250))
          car.setheading(180)
          self.all_cars.append(car)
     def move_cars(self):
          for car in self.all_cars:
              car.forward(self.car_speed)
     def clear_cars(self):
        for car in self.all_cars:
            car.hideturtle()
     def level_up(self):
        self.car_speed += MOVE_INCREMENT
          

          
