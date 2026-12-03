Part 4 CSCI 335

Major Decisions:
-Code organization is in one file just to keep it all accessible since the main function would require the specifics from other files, it makes it a bit easier to work with and instead there are sections for each of the four different categories.
-Code operations organized at bottom of file based on their grouping and in order of the number that they go with in the menu
-Rows that acted as foreign keys for other tables couldn't be deleted to not lose transactions/rewards (like a customer who is a member can't be deleted because that would remove the employee rewards)
-Discounts are input based on percentage instead of dollars off
-Large functions and repeated code like the update commit were divided into multiple functions while still remaining in their grouping
-Each transaction starts with conn.begin() and transactions that update have either a commit or rollback to ensure ACID transactions


Ingrid:
-did first half of integration
-Wrote code for 1.a - 2.c

Isabel:
 -Fixing project part 2 issues and creating last 7 functions

Saman:
-did second half of integration
-worked on remaining functions

Ken:
-debugged
-worked a bit on integration

------------------------------------------

Assumptions
-each member only has one sign-up
-staff can work at multiple stores
-no wage data/hours worked for staff
-all discounts happen across stores
-there can only be an unsigned amount of stores (not super big chain)
-address is 100 characters long
	-each title, name is only the assigned characters long and not longer
-one email per member
-customer defaults to a non-member
	-0 is non-member, 1 is member
-not product can have discount start at same time
		-This is assuming that the customer doesn’t actually initiate a transaction and that it is a separate entity even though the transaction is linked to the customer. This is for security and if a customer could INSERT transactions it could lead to them adding transactions that never happened. 
		-The customer can see the amount each item cost on receipt, but not in database 
