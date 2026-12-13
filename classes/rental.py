
class Rental:
    #        """Manages rental agreements and monthly payments."""
    
    def __init__(self, rental_id, tenant, property, rental_period):
        self.rental_id = rental_id
        self.tenant = tenant
        self.property = property
        self.rental_period = rental_period
        self.monthly_rent = property.monthly_rent
        self.security_deposit = property.calculate_deposit()
        self.active = True
        self.payments = []

    def display_details(self):
        print("\n--- Rental Details ---")
        print(f"Rental ID: {self.rental_id}")
        print(f"Tenant: {self.tenant.full_name}")
        print(f"Apartment: {self.property.address}")
        print(f"Rental Period: {self.rental_period}")
        print(f"Monthly Rent: €{self.monthly_rent}")
        print(f"Security Deposit: €{self.security_deposit}")
        print(f"Active: {self.active}")

    def calculate_monthly_payment(self):
        return self.monthly_rent

    def calculate_total_yearly_rent(self):
        return self.monthly_rent * 12

    def end_rental(self):
        self.active = False
        self.property.available = True
        self.tenant.end_rental()
    
    def record_payment(self, amount):
        self.payments.append(amount)

    def calculate_total_paid(self):
        return sum(self.payments)
