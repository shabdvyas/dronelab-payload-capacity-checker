"""Payload capacity checks against MTOW, thrust and weight class."""
G=9.80665

def weight_class(kg):
    if kg<=0.25: return "Nano (<=250 g)"
    if kg<=2: return "Micro (250 g - 2 kg)"
    if kg<=25: return "Small (2 - 25 kg)"
    if kg<=150: return "Medium (25 - 150 kg)"
    return "Large (>150 kg)"

def check(empty_kg, payload_kg, mtow_kg, max_thrust_n, min_twr=1.8):
    auw=empty_kg+payload_kg
    twr=max_thrust_n/(auw*G)
    max_by_mtow=mtow_kg-empty_kg
    max_by_thrust=max_thrust_n/(min_twr*G)-empty_kg
    limit=min(max_by_mtow,max_by_thrust)
    binding="MTOW" if max_by_mtow<=max_by_thrust else "thrust margin"
    ok=payload_kg<=limit and auw<=mtow_kg
    return auw,twr,limit,binding,ok

def main():
    print("DroneLab Payload Capacity Checker"); print("="*64)
    drones=[("Camera quad",1.10,2.00,72),("Delivery hex",6.5,12.0,210),("Agri sprayer",12.0,28.0,520)]
    for name,empty,mtow,thrust in drones:
        for payload in (0.3,1.0,3.0,8.0,16.0):
            if payload>mtow: continue
            auw,twr,limit,binding,ok=check(empty,payload,mtow,thrust)
            print(f"{name:<14} payload {payload:4.1f} kg | AUW {auw:5.1f} kg ({weight_class(auw)}) "
                  f"| T:W {twr:.2f} | max payload {limit:.1f} kg ({binding}) | {'GO' if ok else 'NO-GO'}")
        print()

if __name__ == "__main__":
    main()
