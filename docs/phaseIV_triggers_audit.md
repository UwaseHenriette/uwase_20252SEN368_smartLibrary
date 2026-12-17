# Phase VI: Database Triggers and Audit Implementation

## 1. Introduction

This phase implements database triggers for the Smart Library Circulation and Reservation System using Oracle Database 21c.

## 2. Audit Table

Created the "BORROWER_AUDIT" table to record borrower institution activities.

The table stores:

- Audit ID
- Borrower Code
- Action Type
- Action Date
- Action User

## 3. INSERT Audit Trigger

Created "TRG_BORROWER_INSERT_AUDIT" to automatically record INSERT operations on the "BORROWER_INSTITUTION" table.

## 4. UPDATE Audit Trigger

Created "TRG_BORROWER_UPDATE_AUDIT" to automatically record UPDATE operations.

## 5. Validation Trigger

Created "TRG_VALIDATE_BORROWER_COUNTS" to prevent negative circulation and library holdings values during INSERT and UPDATE operations.

## 6. Testing and Results

The three triggers compiled successfully and were enabled.

The audit test successfully recorded:

- INSERT — TEST_AUDIT_001
- UPDATE — TEST_AUDIT_001

The database recorded "SMART_LIBRARY" as the action user.

The temporary test records were rolled back after testing.

The validation trigger was tested using a negative circulation value and rejected the invalid operation.

## 7. Conclusion

Phase VI successfully implemented database auditing and validation using Oracle PL/SQL triggers. The triggers provide automatic activity tracking and help maintain data integrity in the Smart Library system.
