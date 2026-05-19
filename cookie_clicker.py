import pyautogui
import time
import configparser

config = configparser.ConfigParser()
config.read("config.ini")

pyautogui.PAUSE = float(config["wait"]["wait_pyautogui_per_click"])
start_delay = int(config["settings"]["start_delay"])
buy_every = int(config["settings"]["buy_every"])


def parse_position(value):
    x, y = value.split(",")
    return int(x.strip()), int(y.strip())


def load_positions(section, prefix):
    positions = []

    for key in sorted(config[section]):
        if key.startswith(prefix):
            positions.append(parse_position(config[section][key]))

    return positions


COOKIE_X, COOKIE_Y = parse_position(config["positions"]["cookie"])

UPGRADES = load_positions("positions", "upgrade")
BUILDINGS = load_positions("positions", "building")

print(f"Open Cookie Clicker. The bot will start in {start_delay} seconds...")
time.sleep(start_delay)

pyautogui.moveTo(COOKIE_X, COOKIE_Y)

counter = 0

while pyautogui.position() == (COOKIE_X, COOKIE_Y):
    pyautogui.click()
    counter += 1

    if counter % buy_every == 0:
        for x, y in UPGRADES:
            pyautogui.click(x=x, y=y)

        for x, y in BUILDINGS:
            pyautogui.click(x=x, y=y)

        pyautogui.moveTo(COOKIE_X, COOKIE_Y)

print(f"Bot stopped after {counter} clicks.")
