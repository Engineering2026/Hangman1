WIDTH = 640
HEIGHT = 480

def draw():
    screen.clear()
    screen.fill((30, 30, 60))                     # non-black background
    screen.draw.text("Pygame Zero OK", (20, 20), fontsize=48, color="white")
    screen.draw.filled_rect(Rect((50,120),(200,100)), (200,80,80))
    screen.draw.text("Press ESC to quit", (20, 420), fontsize=24, color="yellow")

def update(dt):
    pass

if __name__ == "__main__":
    import pgzrun
    pgzrun.go()
