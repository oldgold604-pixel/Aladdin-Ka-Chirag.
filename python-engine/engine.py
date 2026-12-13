import sys
import json
from datetime import datetime
import random

def calculate_matka_math():
    now = datetime.now()
    # Automated time & date based seed generation
    day_of_year = now.timetuple().tm_yday
    hour = now.hour
    minute = now.minute
    
    # Mathematical digit sum logic (Ank Yog)
    base_seed = (day_of_year * 7 + hour * 13 + minute) % 900 + 100
    panna_str = str(base_seed).zfill(3)
    
    # Digit sum calculation (e.g., 9+7+3 = 19 -> last digit 9)
    digit_sum = sum(int(d) for d in panna_str)
    main_ank = digit_sum % 10
    
    # Cut Ank Logic (Standard Satta / Numerology rule)
    cut_ank_map = {0:5, 1:6, 2:7, 3:8, 4:9, 5:0, 6:1, 7:2, 8:3, 9:4}
    cut_ank = cut_ank_map[main_ank]
    
    # Generate Jodi based on main ank
    jodi_val = f"{main_ank}{cut_ank}" if day_of_year % 2 == 0 else f"{cut_ank}{main_ank}"
    
    # Panna types (SP / DP classification)
    digits = list(panna_str)
    panna_type = "Single Panna (SP)" if len(set(digits)) == 3 else "Double Panna (DP)"
    
    # Historical Pattern Trend simulation
    markets = ["Kalyan Pro", "Milan Day", "Rajdhani Night", "Main Bazar"]
    active_market = markets[day_of_year % len(markets)]
    
    result = {
        "success": True,
        "timestamp": now.strftime("%Y-%m-%d %H:%M:%S"),
        "market": active_market,
        "calculation": {
            "formula": f"Sum of digits {panna_str} -> {' + '.join(digits)} = {sum(int(d) for d in digits)}",
            "mainAnk": main_ank,
            "cutAnk": cut_ank,
            "jodi": jodi_val,
            "panna": panna_str,
            "pannaType": panna_type
        },
        "predictions": {
            "openPanna": panna_str,
            "closePanna": str((int(panna_str) + 33) % 900 + 100).zfill(3),
            "openAnk": main_ank,
            "closeAnk": cut_ank,
            "suggestedJodis": [jodi_val, f"{cut_ank}{main_ank}", f"{main_ank}{main_ank}"]
        },
        "status": "Fully Automated & Live"
    }
    print(json.dumps(result))

if __name__ == "__main__":
    try:
        calculate_matka_math()
    except Exception as e:
        error_res = {"success": False, "error": str(e)}
        print(json.dumps(error_res))
        sys.exit(1)
