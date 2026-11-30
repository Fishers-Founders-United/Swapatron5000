#!/usr/bin/env python3
"""Power budget for the Swapatron box: solar panel, battery, and lighting.

Planning figures, not measurements -- nobody has measured the prototype yet.
Every assumption is a named constant at the top of this file, so anyone can
swap a number and re-run it:

    python3 electronics/power/power_budget.py

The questions this answers are the open ones in electronics/README.md:
how much power the whole thing needs per day, and what panel and battery
that implies for Fishers, Indiana (about 40 degrees north).

Ground rules honoured (electronics/README.md): no mains power, and the
battery names its chemistry, temperature rating, and enclosure needs.
"""

# --- Loads ---------------------------------------------------------------
# (name, average watts while on, hours on per day)
LOADS = [
    # ESP32-class controller. Wi-Fi is only on for a short upload window;
    # the rest of the time it sleeps between sensor readings.
    ("Controller (ESP32-class, Wi-Fi upload window only)", 0.40, 24.0),
    # One temperature/humidity/door reading a minute; draws ~nothing asleep.
    ("Sensor node (one reading a minute)", 0.05, 24.0),
    # LED strip is door-switched: it only burns while someone has the door
    # open at night. One hour a night total is a generous allowance.
    ("LED strip (door-switched, night use)", 3.00, 1.0),
]

# Charge-controller and conversion losses between panel, battery, and loads.
LOSS_FACTOR = 1.20  # +20%

# --- Sun (Fishers, Indiana) ----------------------------------------------
# Peak sun hours per day. December is the design case: if the box survives
# December, the rest of the year is easy. Summer is shown for contrast.
PEAK_SUN_HOURS_WORST = 2.0   # December average
PEAK_SUN_HOURS_BEST = 5.5    # June/July average
PANEL_DERATE = 0.75          # dirt, angle, temperature, ageing

# --- Battery ---------------------------------------------------------------
AUTONOMY_DAYS = 3            # sunless days the box must ride out
BATTERY_NOMINAL_V = 12.8     # LiFePO4 pack voltage
BATTERY_MAX_DOD = 0.80       # only discharge to 80% depth of discharge
# Chemistry: LiFePO4 (lithium iron phosphate) -- chosen because it tolerates
# a closed box in an Indiana summer, has no thermal-runaway reputation like
# other lithium chemistries, and lasts thousands of cycles.
# Temperature rating: discharge -20 C to +60 C. Charging below 0 C damages
# LiFePO4, so the charge controller must have a low-temperature charge
# cutoff (or a small heater) for Indiana winters. Enclosure: IP65 or better,
# per the electronics ground rules.


def daily_load_wh():
    return sum(watts * hours for _name, watts, hours in LOADS)


def panel_watts_needed(peak_sun_hours, design_load_wh):
    return design_load_wh / (peak_sun_hours * PANEL_DERATE)


def battery_ah_needed(design_load_wh):
    usable_wh = design_load_wh * AUTONOMY_DAYS
    stored_wh = usable_wh / BATTERY_MAX_DOD
    return usable_wh, stored_wh, stored_wh / BATTERY_NOMINAL_V


def main():
    print("Swapatron power budget (planning figures, not measurements)\n")
    print("Daily loads:")
    for name, watts, hours in LOADS:
        print(f"  {name:<52} {watts:>5.2f} W x {hours:>4.1f} h = {watts * hours:>5.1f} Wh")
    raw = daily_load_wh()
    design = raw * LOSS_FACTOR
    print(f"  {'Subtotal':<52} {'':>10} = {raw:5.1f} Wh")
    print(f"  With +{round((LOSS_FACTOR - 1) * 100)}% controller/conversion losses, "
          f"the design load is {design:.1f} Wh/day.\n")

    worst = panel_watts_needed(PEAK_SUN_HOURS_WORST, design)
    best = panel_watts_needed(PEAK_SUN_HOURS_BEST, design)
    print("Solar panel:")
    print(f"  December ({PEAK_SUN_HOURS_WORST} peak sun hours, derate {PANEL_DERATE}): "
          f"needs {worst:.1f} W -> fit a 20 W panel for margin.")
    print(f"  Summer ({PEAK_SUN_HOURS_BEST} peak sun hours): a 20 W panel makes about "
          f"{20 * PEAK_SUN_HOURS_BEST * PANEL_DERATE:.0f} Wh/day, well over the load.\n")

    usable, stored, ah = battery_ah_needed(design)
    print("Battery (LiFePO4, 12.8 V):")
    print(f"  {AUTONOMY_DAYS} sunless days need {usable:.0f} Wh usable; "
          f"at {int(BATTERY_MAX_DOD * 100)}% max depth of discharge that is "
          f"{stored:.0f} Wh stored, i.e. {ah:.1f} Ah.")
    print("  Fit a 12.8 V 7 Ah LiFePO4 pack (about 90 Wh) for margin, with a "
          "charge controller that cuts charging below 0 C.")


if __name__ == "__main__":
    main()
