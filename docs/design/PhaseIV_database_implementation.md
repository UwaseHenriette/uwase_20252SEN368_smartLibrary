# Phase IV: Database Implementation and Data Loading

## 1. Introduction

Phase IV focused on implementing the Smart Library Circulation and Reservation System database using Oracle Database 21c. The database tables were created and populated using the University of Illinois Interlibrary Loan Lending Dataset (2009–2013).

## 2. Database Implementation

Five main tables were created:

1. BORROWER_INSTITUTION – Stores borrower institution information.
2. AUTHOR – Stores publication author information.
3. IMPRINT – Stores publication imprint and publishing information.
4. PUBLICATION – Stores bibliographic information about publications.
5. ILL_TRANSACTION – Stores interlibrary loan transaction records.

Primary keys and foreign key relationships were implemented to establish connections between related tables.

## 3. Data Import and Loading

The original dataset was imported into a staging table named "RAW_ILL_DATA".

The raw dataset contained 169,890 records. Data was then transferred into the five main tables.

Table| Records loaded
BORROWER_INSTITUTION| 2,884
AUTHOR| 77,044
IMPRINT| 90,053
PUBLICATION| 143,499
ILL_TRANSACTION| 169,890

## 4. Data Cleaning and Transformation

Several data preparation activities were performed:

- Removed leading and trailing spaces from text values.
- Selected distinct author and publication imprint records.
- Grouped borrower institution records by borrower code.
- Converted cost and lending charge values into numeric values where possible.
- Removed non-numeric characters when extracting numeric cost values.
- Used staging data to populate the normalized tables.

For cost fields containing instructions or multiple amounts, the first recognizable numeric amount was extracted. The original raw dataset was retained for reference.

## 5. Relationships and Verification

The following relationships were implemented:

- PUBLICATION references AUTHOR.
- PUBLICATION references IMPRINT.
- ILL_TRANSACTION references BORROWER_INSTITUTION.
- ILL_TRANSACTION references PUBLICATION.

Transaction verification confirmed:

- Total transactions: 169,890
- Linked borrowers: 169,890
- Linked publications: 169,890

Some publication records have no linked author or imprint because the source data did not provide a matching record for every publication. Ambiguous publication matches were assigned a representative publication ID.

## 6. Conclusion

Phase IV successfully established and populated the main database tables for the Smart Library Circulation and Reservation System. The imported data and implemented relationships provide the foundation for the next development phase.
