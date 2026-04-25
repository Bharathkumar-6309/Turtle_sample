import turtle


# Cartoon color palette (blue futuristic theme)
BLUE = "#1E9BFF"
WHITE = "#FFFFFF"
RED = "#F44336"
BLACK = "#111111"
YELLOW = "#FFD447"


# Screen setup
screen = turtle.Screen()
screen.title("Cute Robotic Turtle (Cartoon Style)")
screen.setup(width=900, height=800)
screen.bgcolor("white")

# Pen setup
pen = turtle.Turtle()
pen.speed(0)
pen.pensize(3)
pen.hideturtle()

# Separate animation pens (keeps base drawing clean)
eye_anim = turtle.Turtle()
eye_anim.hideturtle()
eye_anim.speed(0)
eye_anim.pensize(2)

shell_anim = turtle.Turtle()
shell_anim.hideturtle()
shell_anim.speed(0)
shell_anim.pensize(2)

# Animation state
is_blink_closed = False
glow_step = 0
glow_sizes = [11, 13, 15, 13]
glow_colors = ["#FFD447", "#FFE066", "#FFF3A1", "#FFE066"]


def move_to(x, y):
    """Lift the pen, move to (x, y), then put the pen down."""
    pen.penup()
    pen.goto(x, y)
    pen.pendown()


def draw_filled_circle(x, y, radius, fill_color, outline_color=BLACK):
    """Draw a filled circle from center (x, y)."""
    move_to(x, y - radius)
    pen.setheading(0)
    pen.color(outline_color, fill_color)
    pen.begin_fill()
    pen.circle(radius)
    pen.end_fill()


def draw_head():
    """1) Draw round blue head and white face area."""
    # Outer head
    draw_filled_circle(0, 130, 170, BLUE)

    # Face area
    draw_filled_circle(0, 95, 135, WHITE)


def draw_eyes():
    """2) Draw big expressive eyes with pupils and highlights."""
    # Eye whites
    draw_filled_circle(-40, 220, 38, WHITE)
    draw_filled_circle(40, 220, 38, WHITE)

    # Pupils
    draw_filled_circle(-22, 210, 10, BLACK)
    draw_filled_circle(22, 210, 10, BLACK)

    # Tiny shine for cute expression
    draw_filled_circle(-18, 216, 3, WHITE, WHITE)
    draw_filled_circle(26, 216, 3, WHITE, WHITE)


def draw_nose():
    """3) Draw small red nose-like feature."""
    draw_filled_circle(0, 175, 14, RED)
    draw_filled_circle(5, 180, 3, WHITE, WHITE)  # shine dot


def draw_mouth():
    """4) Draw smiling mouth and center face line."""
    # Center line below nose
    move_to(0, 162)
    pen.setheading(-90)
    pen.color(BLACK)
    pen.forward(85)

    # Smile arc
    move_to(-60, 70)
    pen.setheading(-30)
    pen.circle(70, 240)


def draw_body_and_legs():
    """5) Draw body, tummy, arms, and legs."""
    # Main body
    draw_filled_circle(0, -90, 125, BLUE)

    # Tummy
    draw_filled_circle(0, -100, 90, WHITE)

    # Arms
    draw_filled_circle(-125, -60, 28, BLUE)
    draw_filled_circle(125, -60, 28, BLUE)
    draw_filled_circle(-150, -60, 22, WHITE)
    draw_filled_circle(150, -60, 22, WHITE)

    # Legs/feet
    draw_filled_circle(-55, -215, 35, WHITE)
    draw_filled_circle(55, -215, 35, WHITE)


def draw_shell():
    """6) Draw turtle shell with simple tech-like pattern."""
    # Shell base (behind body)
    draw_filled_circle(0, -80, 95, "#5BB8FF")

    # Outer shell ring
    move_to(0, -175)
    pen.setheading(0)
    pen.color(BLACK)
    pen.circle(95)

    # Simple tech grid lines
    pen.pensize(2)
    for y in (-130, -95, -60, -25):
        move_to(-75, y)
        pen.setheading(0)
        pen.forward(150)

    for x in (-50, -20, 10, 40):
        move_to(x, -160)
        pen.setheading(90)
        pen.forward(150)
    pen.pensize(3)

    # Yellow center accent
    draw_filled_circle(0, -90, 11, YELLOW)


def draw_collar_accent():
    """Extra yellow-red neck accent for a futuristic cartoon look."""
    move_to(-95, 20)
    pen.color(BLACK, RED)
    pen.begin_fill()
    for _ in range(2):
        pen.forward(190)
        pen.right(90)
        pen.forward(18)
        pen.right(90)
    pen.end_fill()

    draw_filled_circle(0, 8, 13, YELLOW)


def draw_robotic_turtle():
    """Draw all parts in order."""
    draw_shell()
    draw_body_and_legs()
    draw_head()
    draw_eyes()
    draw_nose()
    draw_mouth()
    draw_collar_accent()

    move_to(-180, -290)
    pen.color(BLACK)
    pen.write("Cute Futuristic Robotic Turtle", font=("Arial", 16, "bold"))


def draw_open_eyes():
    """Draw normal open eyes (used after a blink)."""
    draw_filled_circle(-40, 220, 38, WHITE)
    draw_filled_circle(40, 220, 38, WHITE)
    draw_filled_circle(-22, 210, 10, BLACK)
    draw_filled_circle(22, 210, 10, BLACK)
    draw_filled_circle(-18, 216, 3, WHITE, WHITE)
    draw_filled_circle(26, 216, 3, WHITE, WHITE)


def draw_closed_eyes():
    """Draw simple curved closed eyes for blink effect."""
    eye_anim.clear()
    eye_anim.color(BLACK)
    eye_anim.penup()
    eye_anim.goto(-70, 215)
    eye_anim.pendown()
    eye_anim.setheading(10)
    eye_anim.circle(30, 160)

    eye_anim.penup()
    eye_anim.goto(10, 215)
    eye_anim.pendown()
    eye_anim.setheading(10)
    eye_anim.circle(30, 160)


def animate_blink():
    """Animate blinking by alternating open/closed eye states."""
    global is_blink_closed

    if is_blink_closed:
        eye_anim.clear()
        draw_open_eyes()
        is_blink_closed = False
        screen.ontimer(animate_blink, 1800)  # keep eyes open longer
    else:
        # Cover open eyes softly, then draw blink lines
        eye_anim.clear()
        eye_anim.color(WHITE, WHITE)
        for cx in (-40, 40):
            eye_anim.penup()
            eye_anim.goto(cx, 182)
            eye_anim.setheading(0)
            eye_anim.pendown()
            eye_anim.begin_fill()
            eye_anim.circle(38)
            eye_anim.end_fill()
        draw_closed_eyes()
        is_blink_closed = True
        screen.ontimer(animate_blink, 180)  # quick blink close


def animate_shell_glow():
    """Pulse shell center glow for a simple tech effect."""
    global glow_step
    shell_anim.clear()

    radius = glow_sizes[glow_step]
    color = glow_colors[glow_step]

    # Redraw center core with changing size/color
    shell_anim.penup()
    shell_anim.goto(0, -90 - radius)
    shell_anim.setheading(0)
    shell_anim.pendown()
    shell_anim.color(BLACK, color)
    shell_anim.begin_fill()
    shell_anim.circle(radius)
    shell_anim.end_fill()

    glow_step = (glow_step + 1) % len(glow_sizes)
    screen.ontimer(animate_shell_glow, 250)


if __name__ == "__main__":
    screen.tracer(False)
    draw_robotic_turtle()
    screen.tracer(True)
    animate_blink()
    animate_shell_glow()
    turtle.done()
