"""
graphical UI for QR code generator.
"""
try:#will be compiled to bytecode so it shouldn't reach the except block, but just in case
    import ui
    import qrx
except ImportError:
    import UI as ui
    import QRX as qrx
import ti_system

ECC_LEVELS = {
    "Low": 0b01,
    "Medium": 0b00,
    "Quartile": 0b11,
    "High": 0b10
}

class Selectables:
    text_box = 0
    ecc_level = 1
    version = 2
    generate = 3
    advertise = 4
class Alpha:
    none = 0
    lower = 1
    upper = 2
    secondary = 3
selected_element = 0
keycode_to_none = {
    51: "^",
    55: "/",
    62: ",",
    63: "(",
    64: ")",
    65: "*",
    72: "7",
    73: "8",
    74: "9",
    75: "-",
    82: "4",
    83: "5",
    84: "6",
    85: "+",
    91: "=",
    92: "1",
    93: "2",
    94: "3",
    102: "0",
    103: ".",
    104: "-",
}
keycode_to_lower = {
    32: "x",
    41: "a",
    42: "b",
    43: "c",
    51: "d",
    52: "e",
    53: "f",
    54: "g",
    55: "h",
    61: "i",
    62: "j",
    63: "k",
    64: "l",
    65: "m",
    71: "n",
    72: "o",
    73: "p",
    74: "q",
    75: "r",
    81: "s",
    82: "t",
    83: "u",
    84: "v",
    85: "w",
    91: "x",
    92: "y",
    93: "z",
    #symbols
    95: "\"",
    102: " ",
    103: ":",
    104: "?",
}
keycode_to_upper = {
    32: "X",
    41: "A",
    42: "B",
    43: "C",
    51: "D",
    52: "E",
    53: "F",
    54: "G",
    55: "H",
    61: "I",
    62: "J",
    63: "K",
    64: "L",
    65: "M",
    71: "N",
    72: "O",
    73: "P",
    74: "Q",
    75: "R",
    81: "S",
    82: "T",
    83: "U",
    84: "V",
    85: "W",
    91: "X",
    92: "Y",
    93: "Z",
    #symbols
    95: "\"",
    102: " ",
    103: ":",
    104: "?",
}
keycode_to_secondary = {
    41: "=",
    55: "π",
    62: "E",
    63: "{",
    64: "}",
    65: "e",
    72: "u",
    73: "v",
    74: "w",
    75: "[",
    85: "]",
}

#set title
ui.title("QRx v1 - © 2026 CrX1x1")

#create UI elements
ui.label(5, 70, "Content:")
text_box = ui.TextBox(10, 90, 300, 20, padding=3, text="https://example.com")
ui.label(5, 120, "ECC Level:")
ecc_level = ui.Button(10, 140, 100, 20, "Low", selected=False)#every time it's selected and then pressed, it cycles thru the ecc levels
ui.label(120, 120, "Version:")
version = ui.TextBox(120, 140, 50, 20, padding=3, text="Auto")
ui.label(180, 120, "UTM?")
advertise = ui.Switch(200, 140, state=True, selected=False)
#finally, generate button at the very bottom
generate = ui.Button(0, 210, 320, 30, "Generate QR Code", selected=False)

alpha = Alpha.none
content = "https://example.com"
def refresh_ui():
    #first, make the relevant element selected
    text_box.selected = selected_element == Selectables.text_box
    ecc_level.selected = selected_element == Selectables.ecc_level
    version.selected = selected_element == Selectables.version
    generate.selected = selected_element == Selectables.generate
    advertise.selected = selected_element == Selectables.advertise
    #redraw all elements
    text_box.update()
    ecc_level.update()
    version.update()
    generate.update()
    advertise.update()
while True:
    #do stuff here
    key = ti_system.getKey(0)
    if key == 31: #alpha
        if alpha == Alpha.none:
            alpha = Alpha.lower
        elif alpha == Alpha.lower:
            alpha = Alpha.upper
        else:
            alpha = Alpha.none
        continue
    elif key == 21: #second
        #toggle secondary mode
        if alpha != Alpha.secondary:
            alpha = Alpha.secondary
        else:
            alpha = Alpha.none
    elif key == 0:
        continue #no key pressed
    elif key == 105:
        #enter, change selected stuff
        if selected_element == Selectables.text_box:
            #text box, move to next element
            selected_element = Selectables.ecc_level
            continue
        if selected_element == Selectables.ecc_level:
            #cycle through ecc levels
            current_level = ecc_level.text
            levels = list(ECC_LEVELS.keys())
            next_index = (levels.index(current_level) + 1) % len(levels)
            ecc_level.text = levels[next_index]
            ecc_level.update()
            continue
        if selected_element == Selectables.version:
            #text box, move to next element
            selected_element = Selectables.generate
            continue
        if selected_element == Selectables.generate:
            #generate the QR code
            content = text_box.get_text()
            ecc_bits_2 = ECC_LEVELS[ecc_level.text]
            version_text = version.get_text()
            if version_text.lower() == "auto":
                version_num = None
            else:
                try:
                    version_num = int(version_text)
                    if not (1 <= version_num <= 40):
                        raise ValueError
                except ValueError:
                    #invalid version, ignore
                    continue
            try:
                qrx.run(content, version=version_num, ecc_bits_2=ecc_bits_2, utm=advertise.state)
            except Exception as e:
                #display error message(when the user puts some trash version or something)
                ui.title("Error:" + str(e))
            continue
    elif key in (11, 12, 13, 14, 15):
        #top bar, generate qr code
        content = text_box.get_text()
        version_text = ''.join(version.get_text().split())
        if not(version_text.lower() == "" or version_text.isdigit()):
            ui.title("Error: Invalid version")
            continue
        version_num = None if version_text == "" else int(version_text)
        ecc_bits_2 = ECC_LEVELS[ecc_level.text]
        try:
            qrx.run(content, version=version_num, ecc_bits_2=ecc_bits_2, utm=advertise.state)
        except Exception as e:
            #display error message(when the user puts some trash version or something)
            ui.title("Error:" + str(e))
    #arrow keys time
    elif key == 25: #up
        #whatever, i'll hardcode it
        if selected_element in (Selectables.ecc_level, Selectables.version):
            selected_element = Selectables.text_box
        elif selected_element == Selectables.generate:
            selected_element = Selectables.version
        refresh_ui()
    elif key == 26: 
        #right
        if selected_element == Selectables.ecc_level:
            selected_element = Selectables.version
        elif selected_element == Selectables.text_box:
            selected_element = Selectables.ecc_level
        elif selected_element == Selectables.version:
            selected_element = Selectables.generate
        refresh_ui()
    elif key == 24: #left
        if selected_element == Selectables.version:
            selected_element = Selectables.ecc_level
        elif selected_element == Selectables.ecc_level:
            selected_element = Selectables.text_box
        elif selected_element == Selectables.generate:
            selected_element = Selectables.version
        refresh_ui()
    elif key == 27: #down
        if selected_element == Selectables.text_box:
            selected_element = Selectables.ecc_level
        elif selected_element in (Selectables.ecc_level, Selectables.version):
            selected_element = Selectables.generate
        refresh_ui()
    elif key == 23: #del
        if selected_element == Selectables.text_box:
            #delete last char
            text_box.text = text_box.text[:-1]
            text_box.update()
        elif selected_element == Selectables.version:
            version.text = version.text[:-1]
            version.update()
    else:
        char = None
        if alpha == Alpha.none:
            char = keycode_to_none.get(key)
        elif alpha == Alpha.lower:
            char = keycode_to_lower.get(key)
        elif alpha == Alpha.upper:
            char = keycode_to_upper.get(key)
        elif alpha == Alpha.secondary:
            char = keycode_to_secondary.get(key)
        if char is not None:
            if selected_element == Selectables.text_box:
                text_box.text += char
                text_box.update()
            elif selected_element == Selectables.version:
                version.text += char
                version.update()