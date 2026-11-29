from machine import Pin, I2C

# Display configuration
DISPLAY_WIDTH = 128
DISPLAY_HEIGHT = 64
DISPLAY_ADDRESS = 0x3C

# I2C configuration
I2C_ID = 0
I2C_SDA_PIN = 4
I2C_SCL_PIN = 5
I2C_FREQUENCY = 400_000

# EDIT: The chunk size is a local customization
I2C_CHUNK_SIZE = 128

def create_i2c():
    return I2C(
        I2C_ID,
        sda=Pin(I2C_SDA_PIN),
        scl=Pin(I2C_SCL_PIN),
        freq=I2C_FREQUENCY
    )

