import turtle
import time
import math

# ================== CẤU HÌNH MÀN HÌNH ==================
screen = turtle.Screen()
screen.title("Đồng hồ kim - Roman")
screen.bgcolor("white")   # nền ngoài
screen.setup(width=600, height=600)
screen.tracer(0)

# Turtle vẽ
clock = turtle.Turtle()
clock.hideturtle()
clock.speed(0)

# ================== VẼ MẶT ĐỒNG HỒ (VIỀN TRẮNG - NỀN TÍM) ==================
radius = 250

clock.penup()
clock.goto(0, -radius)
clock.setheading(0)

clock.pensize(8) 
clock.color("black", "purple")  # viền trắng, nền tím
clock.pendown()
clock.begin_fill()
clock.circle(radius)
clock.end_fill()

# ================== VẼ VẠCH PHÚT ==================
clock.color("black")

for i in range(60):
    clock.penup()
    clock.goto(0, 0)
    clock.setheading(90 - i * 6)
    clock.forward(radius - 10)
    clock.pendown()

    if i % 5 == 0:
        clock.forward(15)  # vạch giờ
    else:
        clock.forward(7)   # vạch phút

# ================== VẼ 4 SỐ LA MÃ (12 - 3 - 6 - 9) ==================
roman_nums = ["XII", "III", "VI", "IX"]
positions = [0, 3, 6, 9]

for i in range(4):
    angle = math.radians(90 - positions[i] * 30)
    x = 200 * math.cos(angle)
    y = 200 * math.sin(angle)

    clock.penup()
    clock.goto(x, y - 12)
    clock.color("white")
    clock.write(
        roman_nums[i],
        align="center",
        font=("Arial", 18, "bold")
    )

# ================== TẠO KIM ĐỒNG HỒ ==================
def create_hand(length, width, color):
    hand = turtle.Turtle()
    hand.hideturtle()
    hand.shape("arrow")
    hand.color(color)
    hand.shapesize(stretch_wid=width, stretch_len=length / 100)
    hand.speed(0)
    hand.penup()
    hand.goto(0, 0)
    hand.pendown()
    hand.showturtle()
    return hand

# ĐỘ DÀI CHUẨN (KHÔNG THÒ RA NGOÀI) 
hour_hand   = create_hand(1000, 0.7, "blue")     # kim giờ
minute_hand = create_hand(1600, 0.45, "green")  # kim phút
second_hand = create_hand(2200, 0.25, "red")    # kim giây

# ================== CẬP NHẬT THỜI GIAN ==================
def update_clock():
    while True:
        t = time.localtime()
        sec = t.tm_sec
        minute = t.tm_min
        hour = t.tm_hour % 12

        sec_angle = 90 - sec * 6
        min_angle = 90 - (minute + sec / 60) * 6
        hour_angle = 90 - (hour + minute / 60) * 30

        second_hand.setheading(sec_angle)
        minute_hand.setheading(min_angle)
        hour_hand.setheading(hour_angle)

        screen.update()
        time.sleep(1)

# ================== CHẠY ==================
update_clock()
screen.mainloop()
