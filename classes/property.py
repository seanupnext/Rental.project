class Property:
    #             """Represents an apartment available for rent."""

    def __init__(self, property_id, address, bedrooms, monthly_rent):

        self.property_id = property_id
        self.address = address
        self.bedrooms = bedrooms
        self.monthly_rent = monthly_rent
        self.available = True

    
    def display_details(self):
        
        print("\n--- Apartment Details ---")
        print(f"Property ID: {self.property_id}")
        print(f"Address: {self.address}")
        print(f"Bedrooms: {self.bedrooms}")
        print(f"Monthly Rent: €{self.monthly_rent}")
        print(f"Available: {self.available}")

    
    def calculate_deposit(self):
        return self.monthly_rent * 3
    
    def check_availability(self):
        return self.available
    
    def mark_as_rented(self):
        self.available = False

