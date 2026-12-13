## Project Overview

PrimeStay is a command-line Apartment Rental Management System developed using Python.

The system is designed to help a rental agency manage apartments, tenants, landlords, rental agreements and monthly rental payments.

It provides an interactive menu that allows an employee to perform the main rental management operations.

## Key Features

- Add and view apartments.
- Register and view tenants.
- Register landlords.
- Create monthly or yearly rental agreements.
- Calculate security deposits based on three months' rent.
- Record monthly rental payments.
- View rental agreements and total payments received.
- Save and load information using text files.


## Installation and Execution

### Requirements

- Python 3
- Visual Studio Code or another Python-compatible editor.

### Running the Program

1. Download or clone the PrimeStay repository from GitHub.
2. Open the project folder in Visual Studio Code.
3. Open the terminal inside the project folder.
4. Run the following command:

```bash
python3 main.py



## Example Usage

When the program starts, the employee is presented with a menu containing nine options.

For example, an employee can:

1. Select option 1 to add an apartment.
2. Select option 3 to register a tenant.
3. Select option 5 to register a landlord.
4. Select option 6 to create a rental agreement.
5. Select option 7 to record a monthly payment.
6. Select option 8 to view rental agreements and total payments received.
7. Select option 9 to exit the program.

The system saves the records in text files so that information can be loaded again when the program restarts.

## Project Structure

- `main.py` – Runs the main program and displays the menu.
- `file_handler.py` – Handles saving and loading data.
- `classes/property.py` – Contains the Property class.
- `classes/tenant.py` – Contains the Tenant class.
- `classes/landlord.py` – Contains the Landlord class.
- `classes/rental.py` – Contains the Rental class.
- `data/` – Stores apartment, tenant, landlord and rental records.
- `requirements.txt` – Lists project dependencies.
- `README.md` – Provides project documentation.


