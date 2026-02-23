from machine import Pin, PWM, time_pulse_us
import neopixel
import time

#Servo
servo = PWM(Pin(5), freq=50) 

def move(angle):
    duty = int(26 + (angle / 180) * 102)
    servo.duty(duty)

#Neopixel 
TRIG = Pin(19, Pin.OUT)
ECHO = Pin(18, Pin.IN)
np = neopixel.NeoPixel(Pin(4), 16)

def get_distance():
    TRIG.off()
    time.sleep_us(2)
    TRIG.on()
    time.sleep_us(10)
    TRIG.off()
    duration = time_pulse_us(ECHO, 1, 30000)
    if duration > 0:
        dist = (duration / 2) * 0.0343
        return max(2, dist)
    return 50

#Color
bright = (255, 0, 0)
off = (0, 0, 0)

def smooth_fade_out():
    for step in range(10):
        brightness = 255 - (step * 25)
        r = max(0, brightness)
        g = max(0, brightness * 50 // 255)
        b = max(0, brightness * 50 // 255)
        color = (r, g, b)
        for i in range(16):
            np[i] = color
        np.write()
        time.sleep(0.012)

#Heartbeat
def heartbeat_fast():
    print("FAST!")
    
    move(0)
    for i in range(16):
        np[i] = bright
    np.write()
    time.sleep(0.03)
    smooth_fade_out()
    time.sleep(0.03)
  
    move(70)
    for i in range(16):
        np[i] = bright
    np.write()
    time.sleep(0.03)
    smooth_fade_out()
    time.sleep(0.10)

    move(0)  


def heartbeat_normal():
    print("NORMAL!")
   
    move(0)
    for i in range(16):
        np[i] = bright
    np.write()
    time.sleep(0.10)
    smooth_fade_out()
    time.sleep(0.10)

    move(70)
    for i in range(16):
        np[i] = bright
    np.write()
    time.sleep(0.10)
    smooth_fade_out()
    time.sleep(0.20)

    move(0)
    
    
def heartbeat_slow():
    print("SLOW!")
    move(0)
    for i in range(16):
        np[i] = bright
    np.write()
    time.sleep(0.15)
    smooth_fade_out()
    time.sleep(0.15)

    move(70)
    for i in range(16):
        np[i] = bright
    np.write()
    time.sleep(0.30)
    smooth_fade_out()
    time.sleep(0.30)

    move(0)


#Main Loop
while True:
    dist = get_distance()
    print("Distance:", dist)

    if 2 <= dist < 10:
        heartbeat_fast()
    elif 10 <= dist < 30:
        heartbeat_normal()
    elif 30 <= dist < 40:
        heartbeat_slow()
    else:
        move(90)
        for i in range(16):
            np[i] = off
        np.write()
        time.sleep(0.2)

    time.sleep(0.05)
