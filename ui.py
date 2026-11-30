# ui intermediate layer for graphical app
'''
Not finished.
'''
import ti_graphics

class TextBox:
    def __init__(self, x, y, width, height, text='', padding = 3, selected=False):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.padding = padding
        self.selected = selected

        self.update(text)
    def update(self, text=None):
        if text is None:
            text = self.text
        else:
            self.text = text
        if text is not None:
            #draw rect
            #green if selected, black if not
            if self.selected:
                ti_graphics.setColor((0, 255, 0))
            else:
                ti_graphics.setColor((0, 0, 0))
            ti_graphics.drawRect(self.x*12, self.y*16, self.width+self.padding*2, self.height+self.padding*2)
            ti_graphics.setColor((255, 255, 255))
            ti_graphics.fillRect(self.x*12, self.y*16, self.width+self.padding*2, self.height+self.padding*2)
            ti_graphics.setColor((0, 0, 0))
            chunks = [text[i:i+self.width] for i in range(0, len(text), self.width)]
            for i, chunk in enumerate(chunks):
                #account for padding
                ti_graphics.drawString(chunk, self.x*12 + self.padding, self.y*16 + i * self.height + self.padding)
    def get_text(self):
        return self.text

def title(text):
    if "Error" in text:
        ti_graphics.setColor((255, 0, 0))
    else:
        ti_graphics.setColor((0, 0, 0))
    ti_graphics.fillRect(0, 30, 320, 30)
    ti_graphics.setColor((255, 255, 255))
    ti_graphics.drawString(text, 5, 30)
class Button:
    def __init__(self, x, y, width, height, text, selected=False):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.selected = selected

        self.update()

    def update(self):
        if self.selected:
            ti_graphics.setColor((0, 255, 0))
        else:
            ti_graphics.setColor((0, 0, 0))
        ti_graphics.drawRect(self.x, self.y, self.width, self.height)
        ti_graphics.setColor((255, 255, 255))
        ti_graphics.fillRect(self.x, self.y, self.width, self.height)
        ti_graphics.setColor((0, 0, 0))
        ti_graphics.drawString(self.text, self.x + 5, self.y + self.height // 2)
def label(x, y, text):
    ti_graphics.setColor((0, 0, 0))
    ti_graphics.drawString(text, x, y)

class Switch:
    def __init__(self, x, y, state=False, selected=False):
        self.x = x
        self.y = y
        self.state = state
        self.selected = selected

        self.update()
    def update(self):
        if self.selected:
            ti_graphics.setColor((0, 255, 0))
        else:
            ti_graphics.setColor((0, 0, 0))
        ti_graphics.drawRect(self.x, self.y, 20, 10)
        if self.state:
            ti_graphics.setColor((0, 255, 0))
            ti_graphics.fillRect(self.x + 10, self.y, 10, 10)
        else:
            ti_graphics.setColor((255, 0, 0))
            ti_graphics.fillRect(self.x, self.y, 10, 10)
    def toggle(self):
        self.state = not self.state
        self.update()
class Mode:
    def __init__(self, state="None"):
        self.state = state
    def update(self):
        #rectangle on top right corner
        ti_graphics.setColor((0, 0, 0))
        ti_graphics.fillRect(270, 0, 50, 30)
        ti_graphics.setColor((255, 255, 255))
        if self.state == "None":
            pass
        elif self.state == "Lower":
            ti_graphics.drawString("a", 280, 10)
        elif self.state == "Upper":
            ti_graphics.drawString("A", 280, 10)
        elif self.state == "Secondary":
            ti_graphics.drawString("↑", 280, 10)
            