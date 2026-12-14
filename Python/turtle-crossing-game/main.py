import time
from turtle import Screen
from player import Player
from car_manager import CarManager
import random
from scoreboard import Scoreboard
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
player=Player()
cars=CarManager()
scoreboard=Scoreboard()
screen.listen()
screen.onkey(player.move,'Up')
game_is_on = True
while game_is_on:
    time.sleep(0.02)
    if random.randint(1,10) == 1:
        cars.create_car()
        cars.move_cars()
    for car in cars.all_cars:
        if player.distance(car) < 25:
            game_is_on = False
            scoreboard.game_over()
            cars.clear_cars()
        if player.level_complete():
            player.go_to_start()
            scoreboard.increase_level()
            cars.level_up()
    screen.update()
screen.exitonclick()
