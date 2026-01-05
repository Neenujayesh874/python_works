vehicles = [
    {"name": "Swift", "brand": "Maruti Suzuki", "price": 650000, "model": 2021, "color": "White", "fuel_type": "Petrol"},
    {"name": "Baleno", "brand": "Maruti Suzuki", "price": 820000, "model": 2022, "color": "Blue", "fuel_type": "Petrol"},
    {"name": "Creta", "brand": "Hyundai", "price": 1500000, "model": 2023, "color": "Black", "fuel_type": "Diesel"},
    {"name": "i20", "brand": "Hyundai", "price": 950000, "model": 2021, "color": "Red", "fuel_type": "Petrol"},
    {"name": "Seltos", "brand": "Kia", "price": 1600000, "model": 2023, "color": "Silver", "fuel_type": "Diesel"},
    {"name": "Sonet", "brand": "Kia", "price": 1200000, "model": 2022, "color": "Grey", "fuel_type": "Petrol"},
    {"name": "Harrier", "brand": "Tata", "price": 1900000, "model": 2023, "color": "White", "fuel_type": "Diesel"},
    {"name": "Nexon", "brand": "Tata", "price": 1200000, "model": 2022, "color": "Blue", "fuel_type": "Petrol"},
    {"name": "Punch", "brand": "Tata", "price": 800000, "model": 2023, "color": "Green", "fuel_type": "Petrol"},
    {"name": "XUV700", "brand": "Mahindra", "price": 2200000, "model": 2023, "color": "Black", "fuel_type": "Diesel"},
    {"name": "Thar", "brand": "Mahindra", "price": 1700000, "model": 2022, "color": "Red", "fuel_type": "Petrol"},
    {"name": "Scorpio N", "brand": "Mahindra", "price": 2000000, "model": 2023, "color": "White", "fuel_type": "Diesel"},
    {"name": "City", "brand": "Honda", "price": 1500000, "model": 2021, "color": "Silver", "fuel_type": "Petrol"},
    {"name": "Amaze", "brand": "Honda", "price": 900000, "model": 2022, "color": "Grey", "fuel_type": "Petrol"},
    {"name": "Kiger", "brand": "Renault", "price": 800000, "model": 2021, "color": "Blue", "fuel_type": "Petrol"},
    {"name": "Duster", "brand": "Renault", "price": 1300000, "model": 2020, "color": "Brown", "fuel_type": "Diesel"},
    {"name": "EcoSport", "brand": "Ford", "price": 1100000, "model": 2021, "color": "White", "fuel_type": "Petrol"},
    {"name": "Endeavour", "brand": "Ford", "price": 3600000, "model": 2020, "color": "Black", "fuel_type": "Diesel"},
    {"name": "Altroz", "brand": "Tata", "price": 950000, "model": 2022, "color": "Golden", "fuel_type": "Petrol"},
    {"name": "Venue", "brand": "Hyundai", "price": 1300000, "model": 2023, "color": "Red", "fuel_type": "Petrol"}
]

vehicle_names=[v.get("name") for v in vehicles]

print(vehicle_names)


all_brands={v.get("brand") for v in vehicles}
            
print(all_brands)


vehicles_red_names=[v.get("name") for v in vehicles if v.get("color")=="Red"]

print(vehicles_red_names)


vehicles_2022_names=[v.get("name") for v in vehicles if v.get("model")==2022]

print(vehicles_2022_names)


vehicle_diesel_names=[v.get("name") for v in vehicles if v.get("fuel_type")=="Diesel"]

print(vehicle_diesel_names)


all_vehicles_price={v.get("price") for v in vehicles}

print(all_vehicles_price)


vehicles_price_grt_10l=[v.get("name") for v in vehicles if v.get("price")>1000000]

print(vehicles_price_grt_10l)


tata_vehicles_name=[v.get("name") for v in vehicles if v.get("brand")=="Tata"]

print(tata_vehicles_name)


tata_vehicles_2022_name=[v.get("name") for v in vehicles if v.get("brand")=="Tata" and v.get("model")==2022]

print(tata_vehicles_2022_name)


maruti_suzuki_prices={v.get("price") for v in vehicles if v.get("brand")=="Maruti Suzuki"}

print(maruti_suzuki_prices)


hyundai_vehicles_name=[v.get("name") for v in vehicles if v.get("brand")=="Hyundai" and v.get("price")>500000]

print(hyundai_vehicles_name)


vehicles_btwn_2022_2024=[v.get("name") for v in vehicles if v.get("model") in range(2022,2025)]

print(vehicles_btwn_2022_2024)


price_list=[v.get("price") for v in vehicles]

min_price=min(price_list)

for v in vehicles:

    if v.get("price")==min_price:

        print(v)


model_list=[v.get("model") for v in vehicles]

model_count={m:model_list.count(m) for m in model_list}

print(model_count)
        
model_count_list=model_count.values()

min_model=min(model_count_list)

for k,v in model_count.items():

    if v==min_model:

        print(k,v)


mahindra_vehicles=[v for v in vehicles if v.get("brand")=="Mahindra"]

m_v_p_l=[v.get("price") for v in mahindra_vehicles]

mahindra_max_price=max(m_v_p_l)

for v in mahindra_vehicles:

    if v.get("price")==mahindra_max_price:

        print(v)