<b/>Part 4 CSCI 335</b>

<b/>Major Decisions:</b><br/>
-Code organization is in one file just to keep it all accessible since the main function would require the specifics from other files, it makes it a bit easier to work with and instead there are sections for each of the four different categories.<br/>
-Code operations organized at bottom of file based on their grouping and in order of the number that they go with in the menu<br/>
-Rows that acted as foreign keys for other tables couldn't be deleted to not lose transactions/rewards (like a customer who is a member can't be deleted because that would remove the employee rewards)<br/>
-Discounts are input based on percentage instead of dollars off<br/>
-Large functions and repeated code like the update commit were divided into multiple functions while still remaining in their grouping<br/>
-Each transaction starts with conn.begin() and transactions that update have either a commit or rollback to ensure ACID transactions<br/>


<b/>Ingrid:</b><br/>
-did first half of integration <br/>
-Wrote code for 1.a - 2.c<br/>

<b/>Isabel:</b><br/>
 -Fixing project part 2 issues and creating last 7 functions<br/>

<b/>Saman:</b><br/>
-did second half of integration<br/>
-worked on remaining functions<br/>

<b/>Ken:</b><br/>
-debugged<br/>
-worked a bit on integration<br/>

------------------------------------------

<b/>Assumptions</b><br/>
-each member only has one sign-up<br/>
-staff can work at multiple stores<br/>
-no wage data/hours worked for staff<br/>
-all discounts happen across stores<br/>
-there can only be an unsigned amount of stores (not super big chain)<br/>
-address is 100 characters long<br/>
	-each title, name is only the assigned characters long and not longer<br/>
-one email per member<br/>
-customer defaults to a non-member<br/>
	-0 is non-member, 1 is member<br/>
-not product can have discount start at same time<br/>
		-This is assuming that the customer doesn’t actually initiate a transaction and that it is a separate entity even though the transaction is linked to the customer. This is for security and if a customer could INSERT transactions it could lead to them adding transactions that never happened. <br/>
		-The customer can see the amount each item cost on receipt, but not in database <br/>
