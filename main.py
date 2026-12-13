"""Main program for the PrimeStay apartment rental management system."""

from classes.property import Property
from classes.tenant import Tenant
from classes.landlord import Landlord
from classes.rental import Rental
from file_handler import (
    save_apartments, load_apartments,
    save_tenants, load_tenants,
    save_landlords, load_landlords,
    save_rentals, load_rentals
)


def main():
    """Runs the PrimeStay rental management system."""

    apartments = load_apartments()
    tenants = load_tenants()
    landlords = load_landlords()
    rentals = load_rentals(apartments, tenants)

    while True:
    
        print(" PRIMESTAY")
        print(" Apartment Rental Management")

        print("1. Add Apartment")
        print("2. View Apartments")
        print("3. Register Tenant")
        print("4. View Tenants")
        print("5. Register Landlord")
        print("6. Create Rental Agreement")
        print("7. Record Monthly Payment")
        print("8. View Rental Agreements")
        print("9. Exit")

        choice = input("\nEnter your choice (1-9): ")

        if choice == "1":
            property_id = input("Enter Apartment ID: ")
            address = input("Enter Apartment Address: ")

            try:
                 bedrooms = int(input("Enter Number of Bedrooms: "))
                 monthly_rent = float(input("Enter Monthly Rent: "))

            except ValueError:
                print("Invalid input! Please enter numbers.")
                continue

            apartment = Property(property_id, address, bedrooms, monthly_rent)
            apartments.append(apartment)
            save_apartments(apartments)
            print("\nApartment added successfully!")


        elif choice == "2":
            if len(apartments) == 0:
                print("\nNo apartments registered.")
            else:
                for apartment in apartments:
                    apartment.display_details()


        elif choice == "3":
            tenant_id = input("Enter Tenant ID: ")
            full_name = input("Enter Tenant Full Name: ")

            tenant = Tenant(tenant_id, full_name)
            tenants.append(tenant)
            save_tenants(tenants)
            print("Tenant registered successfully!")


        elif choice == "4":
            if len(tenants) == 0:
                print("No tenants registered.")
            else:
                for tenant in tenants:
                    tenant.display_details()


        elif choice == "5":
             landlord_id = input("Enter Landlord ID: ")
             full_name = input("Enter Landlord Full Name: ")
             phone_number = input("Enter Phone Number: ")
             email = input("Enter Email Address: ")

             landlord = Landlord(landlord_id, full_name, phone_number, email)
             landlords.append(landlord)
             save_landlords(landlords)
             print("Landlord registered successfully!")



        elif choice == "6":

            rental_id = input("Enter Rental ID: ")
            tenant_id = input("Enter Tenant ID: ")
            property_id = input("Enter Apartment ID: ")

            tenant_found = None
            apartment_found = None

            for tenant in tenants:
                if tenant.tenant_id == tenant_id:
                    tenant_found = tenant

            for apartment in apartments:
                if apartment.property_id == property_id:
                    apartment_found = apartment

            if tenant_found is None:
                print("Tenant not found.")

            elif apartment_found is None:
                print("Apartment not found.")

            elif not apartment_found.check_availability():
                print("Apartment is already rented.")

            elif tenant_found.check_rental():
                print("Tenant already has an apartment.")

            else:
                rental_period = input(
                    "Enter Rental Period (Monthly/Yearly): "
                )

                while rental_period not in ["Monthly", "Yearly"]:
                    print("Invalid rental period.")
                    rental_period = input(
                        "Enter Rental Period (Monthly/Yearly): "
                    )

                rental = Rental(
                    rental_id, tenant_found,
                    apartment_found, rental_period
                )

                rentals.append(rental)
                tenant_found.assign_apartment(property_id)
                apartment_found.mark_as_rented()
                save_rentals(rentals)

                print("Rental agreement created successfully!")
                rental.display_details()



        
        elif choice == "7":
            rental_id = input("Enter Rental ID: ")
            rental_found = None

            for rental in rentals:
                if rental.rental_id == rental_id:
                    rental_found = rental

            if rental_found is None:
                print("Rental agreement not found.")

            elif not rental_found.active:
                print("This rental agreement is no longer active.")

            else:
                try:
                    amount = float(input("Enter Payment Amount: "))

                except ValueError:
                    print("Invalid amount! Please enter a number.")
                    continue

                rental_found.record_payment(amount)
                save_rentals(rentals)
                print("Payment recorded successfully!")
                print("Total Paid: €", rental_found.calculate_total_paid())

   
        elif choice == "8":
            if len(rentals) == 0:
                 print("No rental agreements found.")

            else:
                for rental in rentals:
                    rental.display_details()
                    print("Total Paid: €", rental.calculate_total_paid())


        elif choice == "9":
            print("\nThank you for using PrimeStay!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
