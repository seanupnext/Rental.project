"""Handles saving and loading PrimeStay data using text files."""

from classes.property import Property
from classes.tenant import Tenant
from classes.landlord import Landlord
from classes.rental import Rental


def save_apartments(apartments):
    """Save apartment records to a text file."""

    with open("data/apartments.txt", "w") as file:
        for apartment in apartments:
            file.write(
                f"{apartment.property_id}|{apartment.address}|"
                f"{apartment.bedrooms}|{apartment.monthly_rent}|"
                f"{apartment.available}\n"
            )


def load_apartments():
    """Load apartment records from a text file."""
    
    apartments = []

    try:
        with open("data/apartments.txt", "r") as file:
            for line in file:
                details = line.strip().split("|")

                property_id = details[0]
                address = details[1]
                bedrooms = int(details[2])
                monthly_rent = float(details[3])
                available = details[4] == "True"

                apartment = Property(
                    property_id, address, bedrooms, monthly_rent
                )

                apartment.available = available
                apartments.append(apartment)

    except FileNotFoundError:
        pass

    return apartments



def save_tenants(tenants):
    with open("data/tenants.txt", "w") as file:
        for tenant in tenants:
            file.write(
                f"{tenant.tenant_id}|{tenant.full_name}|"
                f"{tenant.rented_apartment_id}\n"
            )

def load_tenants():
    tenants = []

    try:
        with open("data/tenants.txt", "r") as file:
            for line in file:
                details = line.strip().split("|")

                tenant_id = details[0]
                full_name = details[1]
                rented_apartment_id = details[2]

                if rented_apartment_id == "None":
                    rented_apartment_id = None

                tenant = Tenant(
                    tenant_id, full_name, rented_apartment_id
                )

                tenants.append(tenant)

    except FileNotFoundError:
        pass

    return tenants


def save_landlords(landlords):
    with open("data/landlords.txt", "w") as file:
        for landlord in landlords:
            file.write(
                f"{landlord.landlord_id}|{landlord.full_name}|"
                f"{landlord.phone_number}|{landlord.email}\n"
            )

def load_landlords():
    landlords = []

    try:
        with open("data/landlords.txt", "r") as file:
            for line in file:
                details = line.strip().split("|")

                landlord_id = details[0]
                full_name = details[1]
                phone_number = details[2]
                email = details[3]

                landlord = Landlord(
                    landlord_id, full_name, phone_number, email
                )

                landlords.append(landlord)

    except FileNotFoundError:
        pass

    return landlords


def save_rentals(rentals):
    with open("data/rentals.txt", "w") as file:
        for rental in rentals:
            payments = ",".join(str(amount) for amount in rental.payments)

            file.write(
                f"{rental.rental_id}|{rental.tenant.tenant_id}|"
                f"{rental.property.property_id}|{rental.rental_period}|"
                f"{rental.active}|{payments}\n"
            )

def load_rentals(apartments, tenants):
    rentals = []

    try:
        with open("data/rentals.txt", "r") as file:
            for line in file:
                details = line.strip().split("|")

                rental_id = details[0]
                tenant_id = details[1]
                property_id = details[2]
                rental_period = details[3]
                active = details[4] == "True"
                payments = details[5]

                tenant_found = None
                apartment_found = None

                for tenant in tenants:
                    if tenant.tenant_id == tenant_id:
                        tenant_found = tenant

                for apartment in apartments:
                    if apartment.property_id == property_id:
                        apartment_found = apartment

                if tenant_found is not None and apartment_found is not None:
                    rental = Rental(
                        rental_id, tenant_found,
                        apartment_found, rental_period
                    )

                    rental.active = active

                    if payments:
                        rental.payments = [
                            float(amount) for amount in payments.split(",")
                        ]

                    if active:
                        tenant_found.assign_apartment(property_id)
                        apartment_found.mark_as_rented()

                    rentals.append(rental)

    except FileNotFoundError:
        pass

    return rentals