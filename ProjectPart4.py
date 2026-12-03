import sys
import pymysql
from getpass import getpass

# This code is borrowing a bit from our NoSQL Chinook in-class activitiy


####################
# GLOBAL CONSTANTS #
####################

OPERATIONS = {
	1: "Information Processing",
	2: "Inventory Records",
	3: "Billing and Transaction Records",
	4: "Reports", 
	5: "Quit",
}
QUIT = 5
DATABASE = 'MuskieCo'
HOST = 'localhost'

####################
# Information Processing Display #
####################

# This is for every operation in the information processing section
# Allows the user to see what they can do
INFORMATION = {
	1: "Enter/Update/Delete/Search Store Information",
	2: "Enter/Update/Delete/Search Customer Information",
	3: "Enter/Update/Delete/Search Staff Information",
}

# This is for the subcategories of INFORMATION
SUBINFO = {
	1: "Enter Information",
	2: "Update Information",
	3: "Delete Information",
	4: "Search Information"
}

####################
# Inventory Management Display #
####################

INVENTORY = {
	1: "Enter/Update/Delete/Search Product Information",
	2: "Enter/Update/Delete/Search Discount Information",
	3: "Increase/Remove/Search Inventory",
}
# This is for the subcategories of INVENTORY 1-2
SUBINVINTORYINFO = {
	1: "Enter Information",
	2: "Update Information",
	3: "Delete Information",
	4: "Search Information"
}

# This is for the subcategories of INVENTORY 3
SUBINVITORY = {
	1: "Increase Inventory",
	2: "Remove Inventory",
	3: "Search Inventory",
}

####################
# Billing and Transaction Records Display #
####################
BILLING = {
	1: "Generate Monthly Member Reward Notice",
	2: "Generate Employee Reward Check",
	3: "Record New Transaction",
}

####################
# Reports Display #
####################
REPORTS = {
	1: "Total Sales",
	2: "Merchandise Stock",
	3: "Customer Total Purchase Amount",
}

########
# MAIN #
########


def main():
	# establish DB connection
	conn = create_connection()
	if conn is None:
		sys.exit()

	print(f"\nConnected to the {DATABASE} database.\n")
	print("Welcome to MuskieCo.\n")

	try:
		choice = -1
		while choice != QUIT: 
			choice = get_user_choice()

			print("Which task would you like to perform?\n")
			print(f"--- {OPERATIONS[choice]} ---\n")

			if choice == 1:
				choice_a = -1
				print("\nWhat operation would you like to perform?")
				for key, value in INFORMATION.items():
					print(f"  {key}. {value}")
				choice_a = prompt_for_int(f"Enter the number between 1 and 3 corresponding to your choice: ")

				
				if choice_a == 1:
					choice_b = -1
					for key, value in SUBINFO.items():
						print(f"  {key}. {value}")
					choice_b = prompt_for_int(f"Enter the number between 1 and 4 corresponding to your choice: ")
					print(f"--- {SUBINFO[choice_b]} ---")
					if choice_b == 1:
						enter_store_info(conn)
					elif choice_b == 2:
						update_store_info(conn)
					elif choice_b == 3:
						delete_store_info(conn)
					elif choice_b == 4:
						search_store_info(conn)

				elif choice_a == 2:
					choice_b = -1
					for key, value in SUBINFO.items():
						print(f"  {key}. {value}")
					choice_b = prompt_for_int(f"Enter the number between 1 and 4 corresponding to your choice: ")
					print(f"--- {SUBINFO[choice_b]} ---")
					if choice_b == 1:
						enter_customer_info(conn)
					elif choice_b == 2:
						update_customer_info(conn)
					elif choice_b == 3:
						delete_customer_info(conn)
					elif choice_b == 4:
						search_customer_info(conn)

				elif choice_a == 3:
					choice_b = -1
					for key, value in SUBINFO.items():
						print(f"  {key}. {value}")
					choice_b = prompt_for_int(f"Enter the number between 1 and 4 corresponding to your choice: ")
					print(f"--- {SUBINFO[choice_b]} ---")
					if choice_b == 1:
						enter_staff_info(conn)
					elif choice_b == 2:
						update_staff_info(conn)
					elif choice_b == 3:
						delete_staff_info(conn)
					elif choice_b == 4:
						search_staff_info(conn)

			elif choice == 2:
				choice_a = -1
				print("\nWhat operation would you like to perform?")
				for key, value in INVENTORY.items():
					print(f"  {key}. {value}")
				choice_a = prompt_for_int(f"Enter the number between 1 and 3 corresponding to your choice: ")

				
				if choice_a == 1:
					choice_b = -1
					for key, value in SUBINVINTORYINFO.items():
						print(f"  {key}. {value}")
					choice_b = prompt_for_int(f"Enter the number between 1 and 4 corresponding to your choice: ")
					print(f"--- {SUBINVINTORYINFO[choice_b]} ---")
					if choice_b == 1:
						enter_product_info(conn)
					elif choice_b == 2:
						update_product_info(conn)
					elif choice_b == 3:
						delete_product_info(conn)
					elif choice_b == 4:
						search_product_info(conn)

				elif choice_a == 2:
					choice_b = -1
					for key, value in SUBINVINTORYINFO.items():
						print(f"  {key}. {value}")
					choice_b = prompt_for_int(f"Enter the number between 1 and 4 corresponding to your choice: ")
					print(f"--- {SUBINVINTORYINFO[choice_b]} ---")
					if choice_b == 1:
						enter_discount_info(conn)
					elif choice_b == 2:
						update_discount_info(conn)
					elif choice_b == 3:
						delete_discount_info(conn)
					elif choice_b == 4:
						search_discount_info(conn)

				elif choice_a == 3:
					choice_b = -1
					for key, value in SUBINVITORY.items():
						print(f"  {key}. {value}")
					choice_b = prompt_for_int(f"Enter the number between 1 and 3 corresponding to your choice: ")
					print(f"--- {SUBINVITORY[choice_b]} ---")
					if choice_b == 1:
						increase_inventory(conn)
					elif choice_b == 2:
						remove_inventory(conn)
					elif choice_b == 3:
						search_inventory(conn)

			elif choice == 3:
				sleep(1)
			elif choice == 4:
				sleep(1)


	finally:
		conn.close()
		print("Goodbye.")


def sleep():
	return

##############
# CONNECTION #
##############

def create_connection():
	""" 
	Create a connection to the given database 
	Returns:
		conn: Connection object (or None if unsuccessful)
	"""
	username = prompt_for_string("Username: ")
	password = getpass("Password: ")

	try:
		conn = pymysql.connect(
			host=HOST,
			user=username,
			password=password,
			database=DATABASE,
		) # note that autocommit is False by default!
	except pymysql.MySQLError as e:
		print('Cannot connect to database:', e)
		conn = None

	return conn

####################
# get to the different definitions
####################

def get_to_processing():
	sleep(1)

def get_to_merch():
	sleep(1)

def get_to_inventory():
	sleep(1)


####################
# USER INPUT HELPERS
####################

def get_user_choice():
	""" 
	Gets the operation the user wants to perform 
	Returns:
		choice: the number corresponding to the operation
	"""
	choice = -1
	min_choice = min(OPERATIONS.keys())
	max_choice = max(OPERATIONS.keys())

	print("\nWhat operation would you like to perform?")
	for key, value in OPERATIONS.items():
		print(f"  {key}. {value}")
		
	while choice < min_choice or choice > max_choice:
		choice = prompt_for_int(f"Enter the number between {min_choice} and {max_choice} corresponding to your choice: ")

	return choice

def prompt_for_string(prompt):
	""" 
	Reads a string from the user 
	Returns:
		the string entered
	"""
	return input(prompt).strip()


def prompt_for_int(prompt):
	""" 
	Reads an int from the user 
	Returns:
		the int entered
	"""
	value = None
	while value is None:
		try:
			value = int(input(prompt))
		except ValueError:
			print("Please enter an int.")

	return value


def prompt_for_float(prompt):
	""" 
	Reads a float from the user 
	Returns:
		the float entered
	"""
	value = None
	while value is None:
		try:
			value = float(input(prompt))
		except ValueError:
			print("Please enter a float.")
	return value


##############
# OPERATIONS #
##############

def print_table(conn):
	"""
	Prints all contents of a selected table
	Params:
		conn: Connection object
	"""
	try:
		with conn.cursor() as cur:
			cur.execute("SHOW TABLES;")
			tables = cur.fetchall() # fetchone()

			i = 0
			for row in tables:
				print(f" {i}. {row[0]}")
				i += 1

			# let's avoid SQL injection here...
			table_num = prompt_for_int("Which table would you like to print? (enter the corresponding number) ")
			table_name = tables[table_num][0]
			sql_select_all = f"SELECT * FROM `{table_name}`;"
			print(sql_select_all)
			cur.execute(sql_select_all)

			row = cur.fetchone()
			while row is not None:
				print(row)
				row = cur.fetchone()

	except pymysql.MySQLError as e:
		print("Could not read table:", e)

	
def add_employee(conn):
	""" 
	Handles all logic to add an employee to the database
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the following information about the employee.")
		new_tuple = (
			prompt_for_int("Employee ID: "),
			prompt_for_string("Last name: "),
			prompt_for_string("First name: "),
			prompt_for_string("Title: "),
			prompt_for_int("Supervisor's Employee ID: "),
			prompt_for_string("Birth date: "),
			prompt_for_string("Hire date: "),
			prompt_for_string("Address: "),
			prompt_for_string("City: "),
			prompt_for_string("State: "),
			prompt_for_string("Country: "),
			prompt_for_string("Postal code: "),
			prompt_for_string("Phone: "),
			prompt_for_string("Fax: "),
			prompt_for_string("Email: ")
		)
		conn.begin()
		with conn.cursor() as cur:
			sql_insert_emp = """
				INSERT INTO Employee
				VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
				"""
			lines_affected = cur.execute(sql_insert_emp, new_tuple)
			if lines_affected != 1:
				raise ValueError("Adding one tuple to Employee did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not add employee (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"\nEmployee added successfully.")



def add_album(conn):
	""" 
	Handles all logic to add a new album to the database,
	including its corresponding tracks
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the following information about the album.")
		album_id = prompt_for_int("Album ID: ")
		new_tuple = (
			album_id,
			prompt_for_string("Title: "),
			prompt_for_int("Artist ID: ")
		)

		conn.begin()
		with conn.cursor() as cur:
			sql_insert_album = """
				INSERT INTO Album 
				VALUES (%s, %s, %s);
				"""
			cur.execute(sql_insert_album, new_tuple)

			# Tracks
			print("\nNext enter the following information about the album's tracks.")
			num_tracks = prompt_for_int("How many tracks are there? ")
			for x in range(num_tracks):
				new_tuple = (
					prompt_for_string("Name: "),
					album_id,
					prompt_for_int("Media Type ID: "),
					prompt_for_int("Genre ID: "),
					prompt_for_string("Composer: "),
					prompt_for_int("Length in milliseconds: "),
					prompt_for_int("Size in bytes: "),
					prompt_for_float("Unit price: "),
				)
				
				sql_insert_track = """
					INSERT INTO Track
					VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s);
					"""
				cur.execute(sql_insert_track, new_tuple)
	
	except pymysql.MySQLError as e:
		conn.rollback()
		print(f"\nCould not add album and/or tracks (rolled back): {e}")

	else:
		conn.commit()
		print(f"\nAlbum added with {num_tracks} track(s) successfully.")

# ###########################

# Code for Each Operation (see part 2)


# 1.a
def enter_store_info(conn):
	""" 
	Handles all logic to add a store to the database
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the following information about the store.")
		new_tuple = (
			prompt_for_int("Store ID: "),
			prompt_for_string("Address: "),
			prompt_for_string("Phone: "),
		)
		conn.begin()
		with conn.cursor() as cur:
			sql_insert_emp = """
				INSERT INTO Store
				VALUES (%s, %s, %s);
				"""
			lines_affected = cur.execute(sql_insert_emp, new_tuple)
			if lines_affected != 1:
				raise ValueError("Adding one tuple to Store did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not add store (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Store added successfully.")


def update_store_info(conn):
	""" 
	Handles all logic to update a store in the database
	Params:
		conn: Connection object
	"""
	PARAMETERS = {
		1: "Change Address",
		2: "Change Phone",
		3: "Change Both",
	}
	
	try:
		choice = -1
		print("\nWhat operation would you like to perform?")
		for key, value in PARAMETERS.items():
			print(f"  {key}. {value}")
		choice = prompt_for_int(f"Enter the number between 1 and 3 corresponding to your choice: ")
		storeid = prompt_for_int("\nPlease enter the Store ID you want information changed for: ")
		address = -1
		phone = -1
		
		if choice == 1:
			change = prompt_for_string("Address: ")
			query = """
					UPDATE Store
					SET storeAddress = %s
					WHERE storeID = %s;
					"""
	
		elif choice == 2:
			change = prompt_for_string("Phone: ")
			query = """
							UPDATE Store
							SET phoneNumber = %s
							WHERE storeID = %s;
					"""

		elif choice == 3:
			address = prompt_for_string("Address: ")
			phone = prompt_for_string("Phone: ")
			query = """
							UPDATE Store
							SET storeAddress = %s,
							phoneNumber = %s
							WHERE storeID = %s;
							"""

		conn.begin()
		with conn.cursor() as cur:
			if choice == 1 or choice == 2:
				lines_affected = cur.execute(query, (change, storeid))
			else:
				lines_affected = cur.execute(query, (address, phone, storeid))
			if lines_affected != 1:
				raise ValueError("Adding one tuple to Store did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not update store (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Store updated successfully.")		


def delete_store_info(conn):
	""" 
	Handles all logic to remove a store to the database
	Params:
		conn: Connection object
	"""
	try:
		storeid = prompt_for_int("\nPlease enter the Store ID you want deleted: ")
		conn.begin()
		with conn.cursor() as cur:
			lines_affected = cur.execute("DELETE FROM Store WHERE storeID = %s;",(storeid,))
			if lines_affected != 1:
				raise ValueError("Deleting one tuple to Store did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not delete store (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Store deleted successfully.")


def search_store_info(conn):
	STOREOPS = {
		1: "Search by Store ID",
		2: "Search by Address",
		3: "Search by Phone",
	}
	try:
		choice = -1
		print("\nWhat operation would you like to perform?")
		for key, value in STOREOPS.items():
			print(f"  {key}. {value}")
		choice = prompt_for_int(f"Enter the number between 1 and 3 corresponding to your choice: ")
		if choice == 1:
			lookup = prompt_for_int(f"Enter the Store ID to look for: ")
			query = """SELECT * FROM Store WHERE storeID = %s"""
		if choice == 2:
			lookup = prompt_for_string(f"Enter the address to look for: ")
			query = """SELECT * FROM Store WHERE storeAddress = %s"""
		if choice == 3:
			lookup = prompt_for_string(f"Enter the phone number to look for: ")
			query = """SELECT * FROM Store WHERE phoneNumber = %s"""
		conn.begin()
		with conn.cursor() as cur:
			cur.execute(query,(lookup,))
			result = cur.fetchone() 
			if result:
				print("Store found!", result)
			else:
				print("No store found with that information\n")
	except (pymysql.MySQLError, ValueError) as e:
		print("Error, try again")

# 1.b
def enter_customer_info(conn):
	""" 
	Handles all logic to add a customer to the database
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the following information about the customer.")
		new_tuple = (
			prompt_for_int("Customer ID: "),
			prompt_for_string("First Name: "),
			prompt_for_string("Last Name: "),
			prompt_for_string("Email: "),
			prompt_for_string("Phone: "),
			prompt_for_string("Address: "),
			prompt_for_int("Status (1 = Member or 0 = Not): ")
		)
		if new_tuple[6] == 1:
			signup_date = prompt_for_string("Sign-up date (YYYY-MM-DD): ")
			store_id = prompt_for_int("Store ID where they signed up: ")
			staff_id = prompt_for_int("Staff ID who signed them up: ")
		conn.begin()
		with conn.cursor() as cur:
			cur.execute("INSERT INTO Customer VALUES (%s, %s, %s, %s, %s, %s, %s);", new_tuple)
			if new_tuple[6] == 1:
				cur.execute("INSERT INTO SignUp VALUES (%s, %s, %s, %s);",
					(signup_date, new_tuple[0], store_id, staff_id))
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not add customer (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Customer added successfully.")

def update_customer_info(conn):
	""" 
	Handles all logic to update a customer in the database
	Params:
		conn: Connection object
	"""
	PARAMETERS = {
		1: "Change First Name",
		2: "Change Last Name",
		3: "Change Email",
		4: "Change Phone",
		5: "Change Address",
		6: "Change Status",
	}
	
	try:
		change = ""
		print("\nWhat operations would you like to perform, list them in answer?")
		for key, value in PARAMETERS.items():
			print(f"  {key}. {value}")
		choice = prompt_for_int("Enter operation numbers with no spaces (e.g. 0123): ")
		choice_str = str(choice)
		customerid = prompt_for_int("\nPlease enter the Customer ID you want information changed for: ")

		conn.begin()
		
		if "1" in choice_str:
			change = prompt_for_string("First Name: ")
			query = """
					UPDATE Customer
					SET firstName = %s
					WHERE customerid = %s;
					"""
			update_customer_run(conn, query, change, customerid)
		if "2" in choice_str:
					change = prompt_for_string("Last Name: ")
					query = """
							UPDATE Customer
							SET lastName = %s
							WHERE customerid = %s;
							"""
					update_customer_run(conn, query, change, customerid)

		if "3" in choice_str:
			change = prompt_for_string("Email: ")
			query = """
					UPDATE Customer
					SET email = %s
					WHERE customerid = %s;
					"""
			update_customer_run(conn, query, change, customerid)

		if "4" in choice_str:
			change = prompt_for_string("Phone Number: ")
			query = """
					UPDATE Customer
					SET phone = %s
					WHERE customerid = %s;
					"""
			update_customer_run(conn, query, change, customerid)

		if "5" in choice_str:
			change = prompt_for_string("Address: ")
			query = """
					UPDATE Customer
					SET Address = %s
					WHERE customerid = %s;
					"""
			update_customer_run(conn, query, change, customerid)

		if "6" in choice_str:
			change = prompt_for_int("Status: ")
			query = """
					UPDATE Customer
					SET status = %s
					WHERE customerid = %s;
					"""
			update_customer_run(conn, query, change, customerid)

	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not update customer (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Customer updated successfully.")


def update_customer_run(conn, query, change, customerid):
	""" 
		Handles all logic to actually put the different queries of updates
		 to a customer into the database
		Params:
			conn: Connection object
			query: the SQL query being run
			change: what the value is being changed to
			customerid: Customer ID of customer being changed
	"""
	with conn.cursor() as cur:
		lines_affected = cur.execute(query, (change, customerid))
	if lines_affected != 1:
			raise ValueError("Updating customer did not effect row.")


def delete_customer_info(conn):
	""" 
	Handles all logic to remove a customer from the database
	Params:
		conn: Connection object
	"""
	try:
		customerid = prompt_for_int("\nPlease enter the Customer ID you want deleted: ")
		conn.begin()
		with conn.cursor() as cur:
			lines_affected = cur.execute("DELETE FROM Customer WHERE customerID = %s;",(customerid,))
			if lines_affected != 1:
				raise ValueError("Deleting one tuple to Store did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not delete customer (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Customer deleted successfully.")


def search_customer_info(conn):
	""" 
		Handles all logic to search for a customer from the database
		Params:
			conn: Connection object
	"""
	CUSTOPS = {
		1: "Search by Customer ID",
		2: "Search by First Name",
		3: "Search by Last Name",
		4: "Search by Email",
		5: "Search by Phone",
		6: "Search by Address",
		7: "Search by Status",
	}
	try:
		choice = -1
		print("\nWhat operation would you like to perform?")
		for key, value in CUSTOPS.items():
			print(f"  {key}. {value}")
		choice = prompt_for_int(f"Enter the number between 1 and 7 corresponding to your choice: ")
		if choice == 1:
			lookup = prompt_for_int(f"Enter the Store ID to look for: ")
			query = """SELECT * FROM Customer WHERE customerID = %s"""
		if choice == 2:
			lookup = prompt_for_string(f"Enter the address to look for: ")
			query = """SELECT * FROM Customer WHERE firstName = %s"""
		if choice == 3:
			lookup = prompt_for_string(f"Enter the phone number to look for: ")
			query = """SELECT * FROM Customer WHERE lastName = %s"""
		if choice == 4:
			lookup = prompt_for_int(f"Enter the Store ID to look for: ")
			query = """SELECT * FROM Customer WHERE email = %s"""
		if choice == 5:
			lookup = prompt_for_string(f"Enter the address to look for: ")
			query = """SELECT * FROM Customer WHERE phone = %s"""
		if choice == 6:
			lookup = prompt_for_string(f"Enter the phone number to look for: ")
			query = """SELECT * FROM Customer WHERE address = %s"""
		if choice == 7:
			lookup = prompt_for_string(f"Enter the status to look for: ")
			query = """SELECT * FROM Customer WHERE status = %s"""
		conn.begin()
		with conn.cursor() as cur:
			cur.execute(query,(lookup,))
			result = cur.fetchall() 
			if result:
				print("Customer found!", result)
			else:
				print("No customer found with that information\n")
	except (pymysql.MySQLError, ValueError) as e:
		print("Error, try again")


# 1.c
def enter_staff_info(conn):
	""" 
	Handles all logic to add a customer to the database
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the following information about the staff member.")
		new_tuple = (
			prompt_for_int("Staff ID: "),
			prompt_for_string("Name: "),
			prompt_for_int("Age: "),
			prompt_for_string("Address: "),
			prompt_for_string("Title: "),
			prompt_for_string("Phone: "),
			prompt_for_string("Email: "),
			prompt_for_int("Employment Date: ")
		)
		conn.begin()
		with conn.cursor() as cur:
			sql_insert_emp = """
				INSERT INTO Staff
				VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
				"""
			lines_affected = cur.execute(sql_insert_emp, new_tuple)
			if lines_affected != 1:
				raise ValueError("Adding one tuple to Staff did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not add staff member (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Staff member added successfully.")


def update_staff_info(conn):
	sleep()


def delete_staff_info(conn):
	""" 
	Handles all logic to remove a staff member to the database
	Params:
		conn: Connection object
	"""
	try:
		staffid = prompt_for_int("\nPlease enter the Staff ID you want deleted: ")
		conn.begin()
		with conn.cursor() as cur:
			lines_affected = cur.execute("DELETE FROM Staff WHERE staffID = %s;",(staffid,))
			if lines_affected != 1:
				raise ValueError("Deleting one tuple to Store did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not delete staff member (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Staff member deleted successfully.")

def search_staff_info(conn):
	sleep()


# 2.a
def enter_product_info(conn):
	""" 
	Handles all logic to add a product to the database
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the following information about the product.")
		new_tuple = (
			prompt_for_int("Product ID: "),
			prompt_for_string("Product Name: "),
			prompt_for_string("Buy Price: "),
			prompt_for_string("Sell Price: "),
		)
		conn.begin()
		with conn.cursor() as cur:
			sql_insert_emp = """
				INSERT INTO Merchandise
				VALUES (%s, %s, %s, %s);
				"""
			lines_affected = cur.execute(sql_insert_emp, new_tuple)
			if lines_affected != 1:
				raise ValueError("Adding one tuple to Merchandise did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not add product (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Product added successfully.")


def update_product_info(conn):
	sleep()


def delete_product_info(conn):
	""" 
	Handles all logic to remove a product to the database
	Params:
		conn: Connection object
	"""
	try:
		productid = prompt_for_int("\nPlease enter the Product ID you want deleted: ")
		conn.begin()
		with conn.cursor() as cur:
			lines_affected = cur.execute("DELETE FROM Merchandise WHERE productID = %s;",(productid,))
			if lines_affected != 1:
				raise ValueError("Deleting one tuple to Product did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not delete product (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Product deleted successfully.")

def search_product_info(conn):
	sleep()

#Might want to adjust code for dollars/percent off
# 2.b
def enter_discount_info(conn):
	""" 
	Handles all logic to add a discount to the database
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the following information about the discount.")
		new_tuple = (
			prompt_for_string("Start Date: "),
			prompt_for_string("End Date: "),
			prompt_for_int("Percent Off: "),
			prompt_for_int("Product ID: "),
		)
		conn.begin()
		with conn.cursor() as cur:
			sql_insert_emp = """
				INSERT INTO Discount
				VALUES (%s, %s, %s, %s);
				"""
			lines_affected = cur.execute(sql_insert_emp, new_tuple)
			if lines_affected != 1:
				raise ValueError("Adding one tuple to Discount did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not add discount (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Discount added successfully.")

def update_discount_info(conn):
	sleep()


def delete_discount_info(conn):
	""" 
	Handles all logic to remove a Discount from the database
	Params:
		conn: Connection object
	"""
	try:
		startdate = prompt_for_int("\nPlease enter the discount start date you want deleted: ")
		productID = prompt_for_int("\nPlease enter the Product ID of the discount you want deleted: ")
		conn.begin()
		with conn.cursor() as cur:
			lines_affected = cur.execute("DELETE FROM Discount WHERE productID = %s AND startDate = %s;",(productID, startDate,))
			if lines_affected != 1:
				raise ValueError("Deleting one tuple from Discount did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not delete product (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Discount deleted successfully.")

def search_discount_info(conn):
	sleep()


# 2.c
def increase_inventory(conn):
	sleep()


def remove_inventory(conn):
	sleep()


def search_inventory(conn):
	sleep()


# 3.a
def generate_member_rewards(conn):
	sleep()


# 3.b
def generate_staff_rewards(conn):
	sleep()


# 3.c NOTE: this is a bit different then all the others
#run_transaction should use the below operations in it and maybe even more
def run_transaction(conn):
	sleep()

def check_sale(conn): 
	sleep()


def apply_discount(conn):
	sleep()


def calculate_total_of_transaction(conn):
	sleep()


# 4.a
def total_sales(conn):
	sleep()


# 4.b
def merch_stock(conn):
	sleep()


# 4.c
def customers_total(conn):
	sleep()


if __name__ == "__main__":
	main()
