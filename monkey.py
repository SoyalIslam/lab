

i = 0

def step(msg):
    global i
    i += 1
    print(f"Step {i}: {msg}")

def monkey_go_box(monkey, box):
    step(f"Monkey goes from {monkey} to {box}")

def monkey_move_box(box, banana):
    step(f"Monkey moves the box from {box} to {banana}")

def monkey_on_box():
    step("Monkey climbs on the box")

def monkey_get_banana():
    step("Monkey picks the banana")




monkey = "Door"
banana = "Middle"
box = "Corner"

print("Steps to get the banana:\n")


monkey_go_box(monkey, box)
monkey_move_box(box, banana)
monkey_on_box()
monkey_get_banana()