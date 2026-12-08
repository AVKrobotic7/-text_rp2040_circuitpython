import board
import digitalio
import time
import displayio
import shape_drawer
import busio
#import board
import displayio
#import terminalio
from adafruit_display_text import label
import adafruit_displayio_ssd1306
#import melody
#from adafruit_bitmap_font import bitmap_font
# Initialize pin GP29 as an input
output_pin = digitalio.DigitalInOut(board.GP29)
output_pin.direction = digitalio.Direction.INPUT

displayio.release_displays()

oled_reset = board.GP10

# Use for I2C
#i2c = board.I2C()
i2c = busio.I2C(board.GP9, board.GP8) 
# uses board.SCL and board.SDA


# i2c = board.STEMMA_I2C()  # For using the built-in STEMMA QT connector on a microcontroller
display_bus = displayio.I2CDisplay(i2c, device_address=0x3C, reset=oled_reset)



WIDTH = 128
HEIGHT = 32  # Change to 64 if needed
BORDER = 5

display = adafruit_displayio_ssd1306.SSD1306(display_bus, width=WIDTH, height=HEIGHT)

# Make the display context
splash = displayio.Group()
display.root_group = splash

color_bitmap = displayio.Bitmap(WIDTH, HEIGHT, 1)
color_palette = displayio.Palette(2)
color_palette[0] = 0xFFFFFF  # White
color_palette[1] = 0x000000  # Black

bg_sprite = displayio.TileGrid(color_bitmap, pixel_shader=color_palette, x=0, y=0)
splash.append(bg_sprite)


# Main loop
while True:
    # Check the state of pin GP29
    if output_pin.value:
        # Draw rectangle with "STOP" text
        shape_drawer.draw_rectangle(display, 10, 10, 60, 20, outline_color=0xFFFFFF, fill_color=0x000000)
        time.sleep(2)
        shape_drawer.draw_rectangle(display, 60, 10, 120, 20, outline_color=0xFFFFFF, fill_color=0xFFFFFF)
        time.sleep(0.5)
        #shape_drawer.draw_text(display, "HET BODbI", 25, 15, text_color=0xFFFFFF)
        shape_drawer.draw_text(display, "HET BOДЫ, СТОП", 5, 15, text_color=0xFFFFFF)
        time.sleep(2)
        shape_drawer.draw_line(display, 2, 3, 90, 3, color=1)
        time.sleep(1)
        shape_drawer.draw_line(display, 12, 10, 100, 10, color=1)
        time.sleep(1)
        shape_drawer.draw_line(display, 20, 17, 110, 17, color=1)
        time.sleep(1)
        shape_drawer.draw_line(display, 26, 24, 124, 24, color=1)
        time.sleep(0.5)
        shape_drawer.draw_text(display, "ЕСТЬ ВОДА,СТАРТ", 5, 15, text_color=0xFFFFFF)
        time.sleep(3)
        shape_drawer.draw_line(display, 2, 3, 2, 26, color=1)
        time.sleep(1)
        shape_drawer.draw_line(display, 12, 3, 12, 26, color=1)
        time.sleep(1)
        shape_drawer.draw_line(display, 20, 3, 20, 26, color=1)
        time.sleep(1)
        shape_drawer.draw_line(display, 26, 3, 26, 26, color=1)
        time.sleep(1)
        shape_drawer.draw_line(display, 124, 3, 124, 26, color=1)
        time.sleep(1)
        shape_drawer.draw_line(display, 110, 3, 110, 26, color=1)
        time.sleep(1)
        shape_drawer.draw_line(display, 100, 3, 100, 26, color=1)
        time.sleep(1)
        shape_drawer.draw_line(display, 90, 3, 90, 26, color=1)
        time.sleep(1)
        shape_drawer.draw_line(display, 124, 3, 124, 26, color=0)
        shape_drawer.draw_line(display, 116, 3, 116, 26, color=0)
        shape_drawer.draw_line(display, 110, 3, 110, 26, color=0)
        shape_drawer.draw_line(display, 100, 3, 100, 26, color=0)
        shape_drawer.draw_line(display, 90, 3, 90, 26, color=0)
        shape_drawer.draw_line(display, 2, 3, 2, 26, color=0)
        #time.sleep(1)
        shape_drawer.draw_line(display, 12, 3, 12, 26, color=0)
        #time.sleep(1)
        shape_drawer.draw_line(display, 20, 3, 20, 26, color=0)
        #time.sleep(1)
        shape_drawer.draw_line(display, 26, 3, 26, 26, color=0)
        #time.sleep(0.5)
        shape_drawer.draw_line(display, 2, 3, 90, 3, color=0)
        #time.sleep(1)
        shape_drawer.draw_line(display, 12, 10, 100, 10, color=0)
        #time.sleep(1)
        shape_drawer.draw_line(display, 20, 17, 110, 17, color=0)
        #time.sleep(1)
        shape_drawer.draw_line(display, 26, 24, 124, 24, color=0)
    else:
        # Draw two lines
        shape_drawer.draw_line(display, 0, 0, 128, 32, color=0xFFFFFF)
        shape_drawer.draw_line(display, 0, 32, 128, 0, color=0xFFFFFF)
        # Draw a filled rectangle (square) with white background
        
        shape_drawer.draw_text(display, "ECTb BODA", 25, 15, text_color=0xFFFFFF)
        time.sleep(2)
        shape_drawer.draw_rectangle(display, 50, 5, 30, 30, outline_color=0xFFFFFF, fill_color=0xFFFFFF)
    
    # Delay for debounce
    time.sleep(0.1)
