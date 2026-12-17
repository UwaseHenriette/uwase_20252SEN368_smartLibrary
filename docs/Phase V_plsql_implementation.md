# Phase V: PL/SQL Implementation

## 1. Introduction

Phase V focuses on implementing PL/SQL programming features in the Smart Library Circulation and Reservation System using Oracle Database 21c.

The objective is to demonstrate procedures, functions, explicit cursors, and packages for database operations and reporting.

## 2. Stored Procedure

Procedure name: "COUNT_ILL_TRANSACTIONS"

This procedure counts all records in the "ILL_TRANSACTION" table and displays the total using "DBMS_OUTPUT.PUT_LINE".

Execution result: 169,890 ILL transactions.

## 3. Stored Function

Function name: "GET_TOTAL_BORROWERS"

This function counts the borrower institutions stored in the "BORROWER_INSTITUTION" table and returns the total number.

Execution result: 2,884 borrower institutions.

## 4. Explicit Cursor

An explicit cursor was implemented to retrieve borrower institution codes and their countries.

The cursor displays the first ten borrower records, demonstrating cursor declaration, opening, fetching, and closing.

## 5. PL/SQL Package

Package name: "LIBRARY_REPORTS"

The package contains:

- "SHOW_TRANSACTION_COUNT" — displays the total number of ILL transactions.
- "SHOW_BORROWER_COUNT" — returns the total number of borrower institutions.

Both the package specification and package body were created and tested.

## 6. Testing and Results

The PL/SQL components were tested using Oracle SQL Developer.

Component| Result
Stored procedure| Successful
Stored function| Successful
Explicit cursor| Successful
Package specification| Created
Package body| Compiled
Package execution| Tested

## 7. Conclusion

Phase V demonstrates the use of Oracle PL/SQL procedures, functions, explicit cursors, and packages. These components support database reporting and demonstrate procedural programming within the Smart Library project.
