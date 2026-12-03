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
				print("1. Generate monthly member rewards")
				print("2. Generate employee reward checks")
				print("3. Record a new transaction")

				billing_choice = prompt_for_int("Enter 1, 2, or 3: ")

				if billing_choice == 1:
					generate_member_rewards(conn)
				elif billing_choice == 2:
					generate_staff_rewards(conn)
				elif billing_choice == 3:
					run_transaction(conn)
				else:
					print("Invalid choice.")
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
			update_run(conn, query, change, customerid)
		if "2" in choice_str:
			change = prompt_for_string("Last Name: ")
			query = """
					UPDATE Customer
					SET lastName = %s
					WHERE customerid = %s;
					"""
			update_run(conn, query, change, customerid)

		if "3" in choice_str:
			change = prompt_for_string("Email: ")
			query = """
					UPDATE Customer
					SET email = %s
					WHERE customerid = %s;
					"""
			update_run(conn, query, change, customerid)

		if "4" in choice_str:
			change = prompt_for_string("Phone Number: ")
			query = """
					UPDATE Customer
					SET phone = %s
					WHERE customerid = %s;
					"""
			update_run(conn, query, change, customerid)

		if "5" in choice_str:
			change = prompt_for_string("Address: ")
			query = """
					UPDATE Customer
					SET Address = %s
					WHERE customerid = %s;
					"""
			update_run(conn, query, change, customerid)

		if "6" in choice_str:
			change = prompt_for_int("Status: ")
			query = """
					UPDATE Customer
					SET status = %s
					WHERE customerid = %s;
					"""
			update_run(conn, query, change, customerid)

	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not update customer (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Customer updated successfully.")


def update_run(conn, query, change, id):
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
	""" 
	Handles all logic to update a staff member in the database
	Params:
		conn: Connection object
	"""
	PARAMETERS = {
		1: "Change Name",
		2: "Change Age",
		3: "Change Address",
		4: "Change Title",
		5: "Change Phone Number",
		6: "Change Email",
	}
	
	try:
		change = ""
		print("\nWhat operations would you like to perform, list them in answer?")
		for key, value in PARAMETERS.items():
			print(f"  {key}. {value}")
		choice = prompt_for_int("Enter operation numbers with no spaces (e.g. 0123): ")
		choice_str = str(choice)
		staffid = prompt_for_int("\nPlease enter the Staff ID you want information changed for: ")

		conn.begin()
		
		if "1" in choice_str:
			change = prompt_for_string("Name: ")
			query = """
					UPDATE Staff
					SET name = %s
					WHERE staffID = %s;
					"""
			update_run(conn, query, change, staffid)
		if "2" in choice_str:
					change = prompt_for_int("Age: ")
					query = """
							UPDATE Staff
							SET age = %s
							WHERE staffID = %s;
							"""
					update_run(conn, query, change, staffid)

		if "3" in choice_str:
			change = prompt_for_string("Address: ")
			query = """
					UPDATE Staff
					SET address = %s
					WHERE staffID = %s;
					"""
			update_run(conn, query, change, staffid)

		if "4" in choice_str:
			change = prompt_for_string("Title: ")
			query = """
					UPDATE Staff
					SET title = %s
					WHERE staffID = %s;
					"""
			update_run(conn, query, change, staffid)

		if "5" in choice_str:
			change = prompt_for_string("Phone Number: ")
			query = """
					UPDATE Staff
					SET phoneNumber = %s
					WHERE staffID = %s;
					"""
			update_run(conn, query, change, staffid)

		if "6" in choice_str:
			change = prompt_for_string("Email: ")
			query = """
					UPDATE Staff
					SET email = %s
					WHERE staffID = %s;
					"""
			update_run(conn, query, change, staffid)


	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not update staff profile (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Staff profile updated successfully.")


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
	""" 
		Handles all logic to search for a staff member from the database
		Params:
			conn: Connection object
	"""
	STAFFOPS = {
		1: "Search by Staff ID",
		2: "Search by Name",
		3: "Search by Age",
		4: "Search by Address",
		5: "Search by Title",
		6: "Search by Phone",
		7: "Search by Email",
		8: "Search by Employment Date",
	}
	try:
		choice = -1
		print("\nWhat operation would you like to perform?")
		for key, value in STAFFOPS.items():
			print(f"  {key}. {value}")
		choice = prompt_for_int(f"Enter the number between 1 and 8 corresponding to your choice: ")
		if choice == 1:
			lookup = prompt_for_int(f"Enter the Staff ID to look for: ")
			query = """SELECT * FROM Staff WHERE staffID = %s"""
		if choice == 2:
			lookup = prompt_for_string(f"Enter the Name to look for: ")
			query = """SELECT * FROM Staff WHERE name = %s"""
		if choice == 3:
			lookup = prompt_for_int(f"Enter the Age to look for: ")
			query = """SELECT * FROM Staff WHERE age = %s"""
		if choice == 4:
			lookup = prompt_for_string(f"Enter the Address to look for: ")
			query = """SELECT * FROM Staff WHERE address = %s"""
		if choice == 5:
			lookup = prompt_for_string(f"Enter the Title to look for: ")
			query = """SELECT * FROM Staff WHERE title = %s"""
		if choice == 6:
			lookup = prompt_for_string(f"Enter the Phone Number to look for: ")
			query = """SELECT * FROM Staff WHERE phoneNumber = %s"""
		if choice == 7:
			lookup = prompt_for_string(f"Enter the Email to look for: ")
			query = """SELECT * FROM Staff WHERE email = %s"""
		if choice == 8:
			lookup = prompt_for_string(f"Enter the Employment Date to look for: ")
			query = """SELECT * FROM Staff WHERE employDate = %s"""
		conn.begin()
		with conn.cursor() as cur:
			cur.execute(query,(lookup,))
			result = cur.fetchall() 
			if result:
				print("Staff member found!", result)
			else:
				print("No staff found with that information\n")
	except (pymysql.MySQLError, ValueError) as e:
		print("Error, try again")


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
	""" 
	Handles all logic to update a product in the database
	Params:
		conn: Connection object
	"""
	PARAMETERS = {
		1: "Change Product Name",
		2: "Change Buy Price",
		3: "Change Sell Price",
	}
	
	try:
		change = ""
		print("\nWhat operations would you like to perform, list them in answer?")
		for key, value in PARAMETERS.items():
			print(f"  {key}. {value}")
		choice = prompt_for_int("Enter operation numbers with no spaces (e.g. 0123): ")
		choice_str = str(choice)
		prodid = prompt_for_int("\nPlease enter the Product ID you want information changed for: ")

		conn.begin()
		
		if "1" in choice_str:
			change = prompt_for_string("Product Name: ")
			query = """
					UPDATE Merchandise
					SET productName = %s
					WHERE productID = %s;
					"""
			update_run(conn, query, change, prodid)
		if "2" in choice_str:
					change = prompt_for_int("Buy Price: ")
					query = """
							UPDATE Merchandise
							SET buyPrice = %s
							WHERE productID = %s;
							"""
					update_run(conn, query, change, prodid)

		if "3" in choice_str:
			change = prompt_for_string("Sell Price: ")
			query = """
					UPDATE Merchandise
					SET sellPrice = %s
					WHERE productID = %s;
					"""
			update_run(conn, query, change, prodid)

	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not update product (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Product updated successfully.")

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
	""" 
		Handles all logic to search for a product from the database
		Params:
			conn: Connection object
	"""
	PRODOPS = {
		1: "Search by Product ID",
		2: "Search by Product Name",
		3: "Search by Buy Price",
		4: "Search by Sell Price"
	}
	try:
		choice = -1
		print("\nWhat operation would you like to perform?")
		for key, value in PRODOPS.items():
			print(f"  {key}. {value}")
		choice = prompt_for_int(f"Enter the number between 1 and 4 corresponding to your choice: ")
		if choice == 1:
			lookup = prompt_for_int(f"Enter the Product ID to look for: ")
			query = """SELECT * FROM Merchandise WHERE productID = %s"""
		if choice == 2:
			lookup = prompt_for_string(f"Enter the address to look for: ")
			query = """SELECT * FROM Merchandise WHERE productName = %s"""
		if choice == 3:
			lookup = prompt_for_string(f"Enter the phone number to look for: ")
			query = """SELECT * FROM Merchandise WHERE buyPrice = %s"""
		if choice == 4:
			lookup = prompt_for_string(f"Enter the phone number to look for: ")
			query = """SELECT * FROM Merchandise WHERE sellPrice = %s"""
		conn.begin()
		with conn.cursor() as cur:
			cur.execute(query,(lookup,))
			result = cur.fetchone() 
			if result:
				print("Product found!", result)
			else:
				print("No product found with that information\n")
	except (pymysql.MySQLError, ValueError) as e:
		print("Error, try again")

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
	""" 
	Handles all logic to update a discount in the database
	I'm guessing the start Date and productID can't be changed b/c pk
	Params:
		conn: Connection object
	"""
	PARAMETERS = {
		1: "Change End Date",
		2: "Change Dollars Off",
		3: "Change Percent Off",
	}
	
	try:
		change = ""
		print("\nWhat operations would you like to perform, list them in answer?")
		for key, value in PARAMETERS.items():
			print(f"  {key}. {value}")
		choice = prompt_for_int("Enter operation numbers with no spaces (e.g. 0123): ")
		choice_str = str(choice)
		prodid = prompt_for_int("\nPlease enter the Product ID you want information changed for: ")
		startDate = prompt_for_int("\nPlease enter the Start Date you want information changed for: ")

		conn.begin()
		
		if "1" in choice_str:
			change = prompt_for_string("End Date: ")
			query = """
					UPDATE Discount
					SET endDate = %s
					WHERE productID = %s AND startDate = %s;
					"""
			update_run(conn, query, change, prodid, startDate)
		if "2" in choice_str:
			change = prompt_for_int("Dollars Off: ")
			query = """
					UPDATE Discount
					SET dollarsOff = %s
					WHERE productID = %s AND startDate = %s;
					"""
			update_run(conn, query, change, prodid, startDate)

		if "3" in choice_str:
			change = prompt_for_string("Percent Off: ")
			query = """
					UPDATE Discount
					SET percentOff = %s
					WHERE productID = %s AND startDate = %s;
					"""
			update_run(conn, query, change, prodid, startDate)

	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not update discount (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Discount updated successfully.")

def update_discount_run(conn, query, change, id, startDate):
	""" 
		Handles all logic to actually put the different queries of updates
		 to a customer into the database
		Params:
			conn: Connection object
			query: the SQL query being run
			change: what the value is being changed to
			id: ID of customer/staff/product being changed
	"""
	with conn.cursor() as cur:
		lines_affected = cur.execute(query, (change, id, startDate))
	if lines_affected != 1:
			raise ValueError("Updating customer did not effect row.")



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
	""" 
		Handles all logic to search for a discount from the database
		Params:
			conn: Connection object
	"""
	DISCOPS = {
		1: "Search by Start Date",
		2: "Search by End Date",
		3: "Search by Dollars Off",
		4: "Search by Percent Off",
		5: "Search by Product ID",
	}
	try:
		choice = -1
		print("\nWhat operation would you like to perform?")
		for key, value in DISCOPS.items():
			print(f"  {key}. {value}")
		choice = prompt_for_int(f"Enter the number between 1 and 5 corresponding to your choice: ")
		if choice == 1:
			lookup = prompt_for_int(f"Enter the Start Date to look for: ")
			query = """SELECT * FROM Discount WHERE startDate = %s"""
		if choice == 2:
			lookup = prompt_for_string(f"Enter the End Date to look for: ")
			query = """SELECT * FROM Discount WHERE endDate = %s"""
		if choice == 3:
			lookup = prompt_for_string(f"Enter the Dollars Off to look for: ")
			query = """SELECT * FROM Discount WHERE dollarsOff = %s"""
		if choice == 4:
			lookup = prompt_for_string(f"Enter the Percent Off to look for: ")
			query = """SELECT * FROM Discount WHERE percentOff = %s"""
		if choice == 5:
				lookup = prompt_for_string(f"Enter the Product ID to look for: ")
				query = """SELECT * FROM Discount WHERE productID = %s"""
		conn.begin()
		with conn.cursor() as cur:
			cur.execute(query,(lookup,))
			result = cur.fetchall() 
			if result:
				print("Discount found!", result)
			else:
				print("No discount found with that information\n")
	except (pymysql.MySQLError, ValueError) as e:
		print("Error, try again")


# 2.c
def increase_inventory(conn):
	""" 
	Handles all logic to increase the inventory for new products and returns
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the following information about the Inventory to increase: ")
		productid = prompt_for_int("Product Id: "),
		storeid = prompt_for_int("Store ID: "),
		increase = prompt_for_int("Increase in Quantity"),
		
		conn.begin()
		with conn.cursor() as cur:
			query = """
				INSERT INTO StoreStock (productID, quantity, storeID)
				VALUES (%s, %s, %s)
				ON DUPLICATE KEY UPDATE quantity = quantity + %s;
				"""
			lines_affected = cur.execute(query, (productid, quantity, storeid, quantity))
			if lines_affected != 1:
				raise ValueError("Increasing quantity did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not increase quantity (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Product inventory increased successfully.")

def remove_inventory(conn):
	""" 
	Handles all logic to decrease the inventory for purchases and losses
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the following information about the Inventory to decrease: ")
		productid = prompt_for_int("Product Id: "),
		storeid = prompt_for_int("Store ID: "),
		increase = prompt_for_int("Decrease in Quantity"),
		
		conn.begin()
		with conn.cursor() as cur:
			query = """
				UPDATE StoreStock
				SET quantity = quantity - %s
				WHERE productID = %s AND storeID = %s;
				"""
			lines_affected = cur.execute(query, (quantity, productid, storeid))
			if lines_affected != 1:
				raise ValueError("Increasing quantity did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not increase quantity (rolled back): {e}")
	else:
		input("Press enter to commit...")
		conn.commit()
		print(f"Product inventory increased successfully.")

def search_inventory(conn):
	""" 
	Handles all logic to search the inventory for a specific item
	Params:
		conn: Connection object
	"""
	try:
		productid = prompt_for_int("Product Id to search for: "),
		
		conn.begin()
		with conn.cursor() as cur:
			query = """
				SELECT Store.storeID, Store.storeAddress, Merchandise.productName,StoreStock.quantity
				FROM StoreStock
				INNER JOIN Store
				ON StoreStock.storeID = Store.storeID
				INNER JOIN Merchandise
				ON StoreStock.productID = Merchandise.productID
				WHERE StoreStock.productID = %s;

				"""
		cur.execute(query, (productid,))
		result = cur.fetchall() 
		if result:
			print("Discount found!", result)
		else:
			print("No discount found with that information\n")
	except (pymysql.MySQLError, ValueError) as e:
		print("Error, try again")

# 3.a
def generate_member_rewards(conn):
	"""
	Prints monthly purchases and reward points for each active member
	who made a purchase during the selected month.
	Params:
		conn: Open database connection
	"""
	month = prompt_for_int("Month (1-12): ")
	year = prompt_for_int("Year: ")

	if month < 1 or month > 12:
		print("Please enter a month between 1 and 12.")
		return

	start_date = f"{year}-{month}-01"
	if month == 12:
		end_date = f"{year + 1}-01-01"
	else:
		end_date = f"{year}-{month + 1}-01"

	query = """
		SELECT Customer.customerID, Customer.firstName, Customer.lastName,
		       Customer.email, SUM(`Transaction`.totalPrice)
		FROM Customer, `Transaction`
		WHERE Customer.customerID = `Transaction`.customerID
		  AND Customer.status = 1
		  AND `Transaction`.purchaseDate >= %s
		  AND `Transaction`.purchaseDate < %s
		GROUP BY Customer.customerID, Customer.firstName,
		         Customer.lastName, Customer.email
	"""

	try:
		with conn.cursor() as cur:
			cur.execute(query, (start_date, end_date))
			members = cur.fetchall()

		if not members:
			print("No active members made purchases that month.")

		for customer_id, first, last, email, total in members:
			points = total * 2 / 100
			print(f"Reward notice for {first} {last} during {month}/{year}")
			print(f"Customer ID: {customer_id}")
			print(f"Email: {email}")
			print(f"Monthly purchases: ${total:.2f}")
			print(f"Reward points: {points:.2f}")

	except pymysql.MySQLError as e:
		print("Could not generate member rewards:", e)


# 3.b
def generate_staff_rewards(conn):
	"""
	Prints a check for each employee who helped with a sign up
	during the selected quarter.
	Params:
		conn: Open database connection
	"""
	start_date = prompt_for_string("Quarter start date (YYYY-MM-DD): ")
	end_date = prompt_for_string("Quarter end date (YYYY-MM-DD): ")

	query = """
		SELECT Staff.staffID, Staff.name, COUNT(*)
		FROM Staff, SignUp
		WHERE Staff.staffID = SignUp.staffID
		  AND SignUp.`date` >= %s
		  AND SignUp.`date` <= %s
		GROUP BY Staff.staffID, Staff.name
	"""

	try:
		with conn.cursor() as cur:
			cur.execute(query, (start_date, end_date))
			employees = cur.fetchall()

		if not employees:
			print("No employees helped with sign-ups during that quarter.")

		for staff_id, name, signups in employees:
			amount = signups * 25
			print(f"Reward check for {name} from {start_date} to {end_date}")
			print(f"Staff ID: {staff_id}")
			print(f"Sign-ups: {signups}")
			print(f"Check amount: ${amount:.2f}")

	except pymysql.MySQLError as e:
		print("Could not generate employee reward checks:", e)


# 3.c NOTE: this is a bit different then all the others
#run_transaction should use the below operations in it and maybe even more
def run_transaction(conn):
	"""
	Op 26: Records a transaction, its items, updates stock, and calculates the total.
	Params:
		conn: Connection object
	"""
	try:
		transaction_id = prompt_for_int("Transaction ID: ")
		purchase_date = prompt_for_string("Purchase date (YYYY-MM-DD): ")
		store_id = prompt_for_int("Store ID: ")
		customer_id = prompt_for_int("Customer ID: ")

		items = {}
		print("\nEnter each product bought. Enter 0 for the Product ID when you are done.")
		while True:
			product_id = prompt_for_int("  Product ID: ")
			if product_id == 0:
				if items:
					break
				print("  A transaction needs at least one product.")
				continue
			quantity = prompt_for_int("  Quantity: ")
			if quantity < 1:
				print("  Quantity must be at least 1.")
				continue
			items[product_id] = items.get(product_id, 0) + quantity

		total_query = """
			UPDATE `Transaction` t
			SET t.totalPrice = (
				SELECT COALESCE(ROUND(SUM(tq.quantity * m.sellPrice
					* (100 - COALESCE(d.percentOff, 0)) / 100), 2), 0)
				FROM TransactQuant tq
				INNER JOIN Merchandise m ON m.productID = tq.productID
				LEFT JOIN Discount d
					ON d.productID = tq.productID
					AND t.purchaseDate BETWEEN d.startDate AND d.endDate
				WHERE tq.transactionID = t.transactionID
			)
			WHERE t.transactionID = %s;
			"""

		conn.begin()
		with conn.cursor() as cur:
			cur.execute("""
				INSERT INTO `Transaction` (transactionID, purchaseDate, totalPrice, storeID, customerID)
				VALUES (%s, %s, 0, %s, %s);
				""", (transaction_id, purchase_date, store_id, customer_id))

			for product_id, quantity in items.items():
				cur.execute("""
					INSERT INTO TransactQuant (quantity, productID, transactionID)
					VALUES (%s, %s, %s);
					""", (quantity, product_id, transaction_id))
				lines_affected = cur.execute("""
					UPDATE StoreStock
					SET quantity = quantity - %s
					WHERE productID = %s AND storeID = %s AND quantity >= %s;
					""", (quantity, product_id, store_id, quantity))
				if lines_affected != 1:
					raise ValueError(f"Store {store_id} does not have {quantity} of product {product_id} in stock.")

			cur.execute(total_query, (transaction_id,))
			cur.execute("SELECT totalPrice FROM `Transaction` WHERE transactionID = %s;", (transaction_id,))
			total = cur.fetchone()[0]
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not record transaction (rolled back): {e}")
	else:
		conn.commit()
		print(f"\nTransaction {transaction_id} recorded successfully. Total after discounts: ${total:.2f}")
	

def check_sale(conn):
	"""
	Op 27: Checks if a product is on sale on a given date.
	Params:
		conn: Connection object
	"""
	try:
		product_id = prompt_for_int("Product ID: ")
		check_date = prompt_for_string("Date (YYYY-MM-DD): ")
		with conn.cursor() as cur:
			cur.execute("""
				SELECT startDate, endDate, percentOff
				FROM Discount
				WHERE productID = %s
				AND startDate <= %s
				AND endDate >= %s;
				""", (product_id, check_date, check_date))
			result = cur.fetchone()
		if result is None:
			print(f"\nProduct {product_id} is not on sale on {check_date}.")
		else:
			start_date, end_date, percent_off = result
			print(f"\nProduct {product_id} is on sale: {percent_off}% off from {start_date} to {end_date}.")
	except pymysql.MySQLError as e:
		print(f"\nCould not check sale: {e}")


def apply_discount(conn):
	def apply_discount(conn):
		"""
		Op 28: Shows a product's price before and after any active discount.
		Params:
			conn: Connection object
		"""
	try:
		product_id = prompt_for_int("Product ID: ")
		quantity = prompt_for_int("Quantity: ")
		purchase_date = prompt_for_string("Purchase date (YYYY-MM-DD): ")
		query = """
			SELECT m.productName, m.sellPrice,
				COALESCE(d.percentOff, 0),
				ROUND(%s * m.sellPrice * (100 - COALESCE(d.percentOff, 0)) / 100, 2)
			FROM Merchandise m
			LEFT JOIN Discount d
				ON d.productID = m.productID
				AND %s BETWEEN d.startDate AND d.endDate
			WHERE m.productID = %s;
			"""
		with conn.cursor() as cur:
			cur.execute(query, (quantity, purchase_date, product_id))
			result = cur.fetchone()
		if result is None:
			print(f"\nNo product found with ID {product_id}.")
		else:
			name, sell_price, percent_off, discounted_total = result
			print(f"\nProduct: {name}")
			print(f"Original price: ${sell_price:.2f} each")
			print(f"Discount applied: {percent_off}% off")
			print(f"Discounted price for {quantity}: ${discounted_total:.2f}")
	except pymysql.MySQLError as e:
		print(f"\nCould not apply discount: {e}")


def calculate_total_of_transaction(conn):
	def calculate_total_of_transaction(conn):
		"""
		Op 29: Calculates and saves a transaction's total, with discounts.
		Params:
			conn: Connection object
		"""
	try:
		transaction_id = prompt_for_int("Transaction ID: ")
		update_query = """
			UPDATE `Transaction` t
			SET t.totalPrice = (
				SELECT COALESCE(ROUND(SUM(tq.quantity * m.sellPrice
					* (100 - COALESCE(d.percentOff, 0)) / 100), 2), 0)
				FROM TransactQuant tq
				INNER JOIN Merchandise m ON m.productID = tq.productID
				LEFT JOIN Discount d
					ON d.productID = tq.productID
					AND t.purchaseDate BETWEEN d.startDate AND d.endDate
				WHERE tq.transactionID = t.transactionID
			)
			WHERE t.transactionID = %s;
			"""
		conn.begin()
		with conn.cursor() as cur:
			cur.execute("SELECT COUNT(*) FROM `Transaction` WHERE transactionID = %s;", (transaction_id,))
			if cur.fetchone()[0] == 0:
				raise ValueError(f"No transaction found with ID {transaction_id}.")
			cur.execute(update_query, (transaction_id,))
			cur.execute("SELECT totalPrice FROM `Transaction` WHERE transactionID = %s;", (transaction_id,))
			total = cur.fetchone()[0]
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not calculate total (rolled back): {e}")
	else:
		conn.commit()
		print(f"\nTotal price of transaction {transaction_id}: ${total:.2f}")




# 4.a
def total_sales(conn):
	def total_sales(conn):
		"""
		Op 30: Shows total sales by day, month, or year.
		Params:
			conn: Connection object
		"""
	PERIODS = {
		1: "By Day",
		2: "By Month",
		3: "By Year",
	}
	queries = {
		1: """SELECT purchaseDate, SUM(totalPrice)
			FROM `Transaction`
			GROUP BY purchaseDate
			ORDER BY purchaseDate;""",
		2: """SELECT CONCAT(YEAR(purchaseDate), '-', LPAD(MONTH(purchaseDate), 2, '0')), SUM(totalPrice)
			FROM `Transaction`
			GROUP BY YEAR(purchaseDate), MONTH(purchaseDate)
			ORDER BY YEAR(purchaseDate), MONTH(purchaseDate);""",
		3: """SELECT YEAR(purchaseDate), SUM(totalPrice)
			FROM `Transaction`
			GROUP BY YEAR(purchaseDate)
			ORDER BY YEAR(purchaseDate);""",
	}
	try:
		print("\nHow would you like to group total sales?")
		for key, value in PERIODS.items():
			print(f"  {key}. {value}")
		choice = -1
		while choice not in PERIODS:
			choice = prompt_for_int("Enter the number between 1 and 3 corresponding to your choice: ")
		with conn.cursor() as cur:
			cur.execute(queries[choice])
			rows = cur.fetchall()
		if not rows:
			print("\nNo sales found.")
		else:
			print(f"\nTotal Sales {PERIODS[choice]}:")
			for period, total in rows:
				print(f"  {period}: ${total:.2f}")
	except pymysql.MySQLError as e:
		print(f"\nCould not generate sales report: {e}")


# 4.b
def merch_stock(conn):
	def merch_stock(conn):
		"""
		Op 31: Shows stock for one store or one product.
		Params:
			conn: Connection object
		"""
	OPTIONS = {
		1: "Stock for one store",
		2: "Stock for one product",
	}
	try:
		print("\nWhich stock report would you like?")
		for key, value in OPTIONS.items():
			print(f"  {key}. {value}")
		choice = -1
		while choice not in OPTIONS:
			choice = prompt_for_int("Enter the number between 1 and 2 corresponding to your choice: ")

		with conn.cursor() as cur:
			if choice == 1:
				store_id = prompt_for_int("Store ID: ")
				cur.execute("""
					SELECT m.productID, m.productName, ss.quantity
					FROM StoreStock ss
					INNER JOIN Merchandise m ON m.productID = ss.productID
					WHERE ss.storeID = %s
					ORDER BY m.productID;
					""", (store_id,))
				rows = cur.fetchall()
				if not rows:
					print(f"\nNo stock found for store {store_id}.")
				else:
					print(f"\nStock at store {store_id}:")
					for product_id, name, quantity in rows:
						print(f"  Product {product_id} ({name}): {quantity}")
			else:
				product_id = prompt_for_int("Product ID: ")
				cur.execute("""
					SELECT st.storeID, st.storeAddress, ss.quantity
					FROM StoreStock ss
					INNER JOIN Store st ON st.storeID = ss.storeID
					WHERE ss.productID = %s
					ORDER BY st.storeID;
					""", (product_id,))
				rows = cur.fetchall()
				if not rows:
					print(f"\nNo store has product {product_id} in stock.")
				else:
					print(f"\nStock of product {product_id}:")
					for store_id, address, quantity in rows:
						print(f"  Store {store_id} ({address}): {quantity}")
	except pymysql.MySQLError as e:
		print(f"\nCould not generate stock report: {e}")




# 4.c
def customers_total(conn):
	def customers_total(conn):
		"""
		Op 32: Shows how much a customer spent between two dates.
		Params:
			conn: Connection object
		"""
	try:
		customer_id = prompt_for_int("Customer ID: ")
		start_date = prompt_for_string("Start date (YYYY-MM-DD): ")
		end_date = prompt_for_string("End date (YYYY-MM-DD): ")
		conn.begin()
		with conn.cursor() as cur:
			cur.execute("SELECT firstName, lastName FROM Customer WHERE customerID = %s;", (customer_id,))
			customer = cur.fetchone()
			if customer is None:
				raise ValueError(f"No customer found with ID {customer_id}.")
			cur.execute("""
				SELECT COALESCE(SUM(totalPrice), 0)
				FROM `Transaction`
				WHERE customerID = %s
				AND purchaseDate BETWEEN %s AND %s;
				""", (customer_id, start_date, end_date))
			total = cur.fetchone()[0]
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not get customer total (rolled back): {e}")
	else:
		conn.commit()
		first, last = customer
		print(f"\n{first} {last} spent ${total:.2f} from {start_date} to {end_date}.")


if __name__ == "__main__":
	main()
