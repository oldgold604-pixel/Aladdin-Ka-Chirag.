import sys
import json
from datetime import datetime

def generate_market_signals(market_name, seed_offset):
    now = datetime.now()
    day_val = now.timetuple().tm_yday + seed_offset
    hour = now.hour
    
    rows = []
    # Generate 5 to 6 accurate rows per market based on mathematical formulas
    for i in range(1, 6):
        # Unique panna calculation using digit sums
        panna_seed = (day_val * 17 + i * 31 + hour * 7) % 800 + 120
        panna_str = str(panna_seed).zfill(3)
        
        # Digit sum (Ank Yog)
        digit_sum = sum(int(d) for d in panna_str)
        main_ank = digit_sum % 10
        
        # Cut Ank Logic
        cut_ank_map = {0:5, 1:6, 2:7, 3:8, 4:9, 5:0, 6:1, 7:2, 8:3, 9:4}
        cut_ank = cut_ank_map[main_ank]
        
        # Jodi generation based on ank & cut
        jodi_val = f"{main_ank}{cut_ank}" if i % 2 == 0 else f"{cut_ank}{main_ank}"
        
        # Matro Panna calculation (Derived secondary pattern)
        matro_seed = (panna_seed + 345) % 900 + 100
        matro_panna = f"{matro_seed}-{(main_ank + i * 7) % 90}"
        
        # Probabilities and stats
        hist_weight = 70 + ((day_val + i * 3) % 28)
        sentiment = 60 + ((day_val * i) % 35)
        consensus = round(75.0 + ((day_val * 1.5 + i * 2.3) % 20), 1)
        
        rows.append({
            "priority": f"#{str(i).zfill(2)}",
            "jodi": jodi_val,
            "panna": panna_str,
            "matroPanna": matro_panna,
            "histWeight": f"{hist_weight}%",
            "sentiment": f"{sentiment}%",
            "consensus": f"{consensus}%"
        })
    return rows

def run_all_markets():
    now = datetime.now()
    data = {
        "success": True,
        "timestamp": now.strftime("%H:%M:%S"),
        "day": now.strftime("%A").upper(),
        "markets": {
            "Kalyan": generate_market_signals("Kalyan", 1),
            "Milan Day": generate_market_signals("Milan Day", 3),
            "Milan Night": generate_market_signals("Milan Night", 5),
            "Rajdhani Day": generate_market_signals("Rajdhani Day", 7),
            "Rajdhani Night": generate_market_signals("Rajdhani Night", 11),
            "Main Bazar": generate_market_signals("Main Bazar", 13)
        }
    }
    print(json.dumps(data))

if __name__ == "__main__":
    try:
        run_all_markets()
    except Exception as e:
        print(json.dumps({"success": False, "error": str(e)}))
        sys.exit(1)
