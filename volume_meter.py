from machine import ADC, Pin
import neopixel
import time

mic = ADC(26)                        # mic output on GP26 (ADC0)
np = neopixel.NeoPixel(Pin(16), 30)  # 30-LED strip on GP16

while True:
    # listen for 50 ms and measure the swing
    lo, hi = 65535, 0
    start = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), start) < 50:
        v = mic.read_u16()
        lo = min(lo, v)
        hi = max(hi, v)
    loudness = (hi - lo) * 100 // 65535   # 0-100

    # turn loudness into number of LEDs lit
    n = min(30, loudness * 30 // 50)
    for i in range(30):
        np[i] = (0, 40, 0) if i < n else (0, 0, 0)
    np.write()

    print(loudness, n)
