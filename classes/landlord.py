
class Landlord:
    #       """Stores landlord contact information."""

    def __init__(self, landlord_id, full_name, phone_number, email):
        self.landlord_id = landlord_id
        self.full_name = full_name
        self.phone_number = phone_number
        self.email = email

    def display_details(self):
        print("\n--- Landlord Details ---")
        print(f"Landlord ID: {self.landlord_id}")
        print(f"Full Name: {self.full_name}")
        print(f"Phone Number: {self.phone_number}")
        print(f"Email: {self.email}")

    def update_name(self, new_name):
        self.full_name = new_name

    def update_phone(self, new_phone):
        self.phone_number = new_phone

    def update_email(self, new_email):
        self.email = new_email
