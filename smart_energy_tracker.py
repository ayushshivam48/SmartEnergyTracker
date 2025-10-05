def calculate_energy_kwh(power_watts, hours_per_day, days_per_month):
    return (power_watts * hours_per_day * days_per_month) / 1000

def calculate_cost(kwh, rate_per_kwh=7.0):
    return kwh * rate_per_kwh

def calculate_emissions(kwh, emission_factor=0.82):
    return kwh * emission_factor

def suggest_efficiency(appliance, kwh):
    if kwh > 200:
        return f"Consider replacing {appliance} with energy-efficient models or reduce usage hours."
    elif kwh > 100:
        return f"Moderate usage of {appliance}. Try to optimize usage or switch off when idle."
    else:
        return f"{appliance} usage is efficient. Keep it up!"

def main():
    print("💡 Smart Energy Tracker 💡")
    print("---------------------------")
    
    appliances = {}
    while True:
        name = input("Enter appliance name (or 'done' to finish): ")
        if name.lower() == 'done':
            break
        power = float(input(f"Enter {name} power rating (watts): "))
        hours = float(input(f"Enter hours used per day for {name}: "))
        days = int(input(f"Enter number of days used per month for {name}: "))
        appliances[name] = (power, hours, days)
    
    total_kwh = 0
    total_cost = 0
    total_emissions = 0
    
    print("\n📊 Energy Usage Report")
    print("---------------------")
    for app, (power, hours, days) in appliances.items():
        kwh = calculate_energy_kwh(power, hours, days)
        cost = calculate_cost(kwh)
        emissions = calculate_emissions(kwh)
        total_kwh += kwh
        total_cost += cost
        total_emissions += emissions
        
        print(f"\nAppliance: {app}")
        print(f"Energy Used: {kwh:.2f} kWh")
        print(f"Monthly Cost: ₹{cost:.2f}")
        print(f"CO₂ Emissions: {emissions:.2f} kg")
        print("Suggestion:", suggest_efficiency(app, kwh))
    
    print("\n---------------------")
    print(f"Total Monthly Energy Usage: {total_kwh:.2f} kWh")
    print(f"Total Monthly Cost: ₹{total_cost:.2f}")
    print(f"Total Monthly CO₂ Emissions: {total_emissions:.2f} kg")
    print("\n🌍 Optimize appliance usage and switch to energy-efficient devices to reduce costs and emissions!")

if __name__ == "__main__":
    main()
