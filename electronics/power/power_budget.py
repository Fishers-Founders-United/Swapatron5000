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
# Longest stretch below 0 C. In Fishers a cold snap usually comes with clear
# weather, so the panel keeps making power the pack cannot accept (LiFePO4
# must not charge below 0 C) while the load keeps drawing. During a snap the
# only energy available is what was stored before it, so the pack has to
# cover the longest sub-zero stretch as well as the longest cloudy spell --
# and the snap is longer.
COLD_SNAP_DAYS = 5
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


def battery_sizing(design_load_wh, days):
    """(usable Wh, stored Wh, Ah at nominal voltage) to ride out `days`
    days at the design load with no charging."""
    usable_wh = design_load_wh * days
    stored_wh = usable_wh / BATTERY_MAX_DOD
    return usable_wh, stored_wh, stored_wh / BATTERY_NOMINAL_V


def check_worked_example():
    """Pin the worked example so a bad edit to the constants fails loudly
    instead of silently changing the recommendation."""
    raw = daily_load_wh()
    design = raw * LOSS_FACTOR
    assert abs(raw - 13.8) < 0.05, raw
    assert abs(design - 16.56) < 0.05, design
    assert abs(panel_watts_needed(PEAK_SUN_HOURS_WORST, design) - 11.0) < 0.1
    _usable, _stored, ah = battery_sizing(design, AUTONOMY_DAYS)
    assert abs(ah - 4.85) < 0.05, ah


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

    print("Battery (LiFePO4, 12.8 V):")
    cases = [
        (f"{AUTONOMY_DAYS} sunless days", battery_sizing(design, AUTONOMY_DAYS)),
        (f"{COLD_SNAP_DAYS} days below 0 C (panel makes power the pack "
         f"cannot accept)", battery_sizing(design, COLD_SNAP_DAYS)),
    ]
    for label, (usable, stored, ah) in cases:
        print(f"  {label}: {usable:.0f} Wh usable; at "
              f"{int(BATTERY_MAX_DOD * 100)}% max depth of discharge that is "
              f"{stored:.0f} Wh stored, i.e. {ah:.1f} Ah.")
    driving = max(cases, key=lambda case: case[1][2])
    print(f"  The {driving[0]} case drives the pack size.")
    print("  Fit a 12.8 V 10 Ah LiFePO4 pack (about 128 Wh) for margin, with a "
          "charge controller that cuts charging below 0 C.")


if __name__ == "__main__":
    check_worked_example()
    main()
