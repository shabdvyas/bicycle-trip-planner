"""Bicycle Trip Planner - time, calories, hydration and rest-stop planning."""
from dataclasses import dataclass
SPEEDS={"leisure":14,"moderate":20,"fast":27}  # km/h
TERRAIN={"flat":1.0,"rolling":1.25,"hilly":1.6}

@dataclass
class Leg:
    name:str; km:float; terrain:str="flat"

def plan(legs,pace="moderate",weight_kg=60):
    speed=SPEEDS[pace]; total_km=sum(l.km for l in legs); total_h=0; stops=[]
    print(f"=== Bicycle Trip Plan ({pace}, {speed} km/h base) ===")
    dist_so_far=0
    for leg in legs:
        hours=leg.km/(speed/TERRAIN[leg.terrain]); total_h+=hours; dist_so_far+=leg.km
        print(f"  {leg.name:22s} {leg.km:5.1f} km  {leg.terrain:7s}  {hours*60:5.0f} min")
        if dist_so_far>=25 and leg is not legs[-1]:
            stops.append(leg.name); dist_so_far=0
    kcal=round(total_h*8*weight_kg)  # ~8 MET cycling
    print(f"\nTotal: {total_km:.1f} km | Riding time: {total_h:.1f} h | Calories: ~{kcal} kcal")
    print(f"Water needed: {total_h*0.6:.1f} L (600 ml/hour) | Suggested rest stops after: {', '.join(stops) or 'none needed'}")
    print(f"CO2 saved vs car: {total_km*0.17:.1f} kg")
    return total_km,total_h

def main():
    plan([Leg("Home to Lake Road",12,"flat"),Leg("Lake Road to Hill View",18,"rolling"),
          Leg("Hill View to Village",15,"hilly"),Leg("Village to Home",10,"flat")],"moderate",58)

if __name__=="__main__": main()
