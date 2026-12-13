class Tenant:
    #       """Stores tenant information and rental details."""
    
    def __init__(self, tenant_id, full_name, rented_apartment_id=None):
        self.tenant_id = tenant_id
        self.full_name = full_name
        self.rented_apartment_id = rented_apartment_id

    def display_details(self):
        print("\n--- Tenant Details ---")
        print(f"Tenant ID: {self.tenant_id}")
        print(f"Full Name: {self.full_name}")
        print(f"Rented Apartment: {self.rented_apartment_id}")

    def assign_apartment(self, property_id):
        self.rented_apartment_id = property_id

    def end_rental(self):
        self.rented_apartment_id = None

    def check_rental(self):
        return self.rented_apartment_id is not None
