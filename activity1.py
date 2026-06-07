class Vehicle:
         
    def __init__(self, name, capacity, fare_per_seat=100):
        self.name = name
        self.capacity = capacity
        self.fare_per_seat = fare_per_seat

    
    def fare(self):
        return self.capacity * self.fare_per_seat



class Bus(Vehicle):
    
    
    def fare(self):
        
        base_fare = super().fare()
        
      
        maintenance_charge = base_fare * 0.10
        
  
        total_fare = base_fare + maintenance_charge
        return total_fare



school_bus = Bus("School Bus", 50)


print(f"Vehicle Name: {school_bus.name}")
print(f"Seating Capacity: {school_bus.capacity}")
print(f"Total Bus Fare (including 10% maintenance): ${school_bus.fare():.2f}")