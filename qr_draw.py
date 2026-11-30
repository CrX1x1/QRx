calc = False
try:
    from turtle import Turtle
except ImportError:
    import ti_graphics
if __import__("sys").implementation.name == "cpython":
    calc = False
else:
    calc = True

def _draw_square(t, x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    t.end_fill()
    t.penup()

def get_scale(size, quiet = 4, max_span = 210):
    total = size + 2 * quiet
    return max(1, max_span // total)

def draw_qr(
        grid, scale = 6, quiet = 4,
        o_x = 0, o_y = 0, 
        dark = (0, 0, 0), light = (1, 1, 1),
        use_turtle = True):
    #dynamically scale the scale lol
    # floor(210/len(grid))
    #and plus, screw user decisions
    scale = get_scale(len(grid), quiet)
    #light = (1, 1, 1) if not calc else light
    if use_turtle:
        size = len(grid)
        span = (size + 2 * quiet) * scale
        t = Turtle()
        t.speed(0)

        t.pencolor(light)
        t.fillcolor(light)
        _draw_square(t, o_x, o_y, span)

        t.pencolor(dark)
        t.fillcolor(dark)
        for r in range(size):
            for c in range(size):
                if grid[r][c]:
                    if calc: #screen coords for calculator
                        #debug print pos
                        _draw_square(t, o_x + (quiet + c) * scale, o_y + (quiet + r) * scale, scale)
                    else: #cartesian coords for desktop turtle
                        _draw_square(t, o_x + (quiet + c) * scale, o_y - (quiet + r) * scale, scale)
                        print("drawing at", o_x + (quiet + c) * scale, o_y + (quiet + r) * scale)
        t.hideturtle()
        if hasattr(t, "redraw"):
            t.redraw()#for calculator
        return t
    else:
        size = len(grid)
        span = (size + 2 * quiet) * scale
        STATUS = 30 #size of status bar lol
    
        #ti_graphics.setColor(light)
        #ti_graphics.fillRect(o_x, o_y, span, span)
        #calculators already start with white.
        ti_graphics.setColor(dark)
        for r in range(size):
            for c in range(size):
                if grid[r][c]:
                    ti_graphics.fillRect(o_x + (quiet + c) * scale, o_y + (quiet + r) * scale + STATUS, scale, scale)
    print(len(grid), scale, quiet, o_x, o_y, span)