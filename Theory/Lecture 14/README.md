---
layout: default
title: Lecture 14 — Database Design and Normalization
permalink: /Theory/Lecture%2014/
---



# Lecture 14 — Database Design and Normalization

**SAP ID:** 590014609

This lecture covers relational schema design, entity relationships, normalization, primary keys, foreign keys, and junction tables.

## Library management system

- `library_er_diagram.md` — entities and relationships for authors, books, members, and loans.
- `library_schema_design.md` — detailed table and relationship definitions.
- `library_schema.sql` — SQL statements that create the normalized library schema.

The library schema includes:

- `Author` and `Book` with a many-to-many relationship through `Book_Author`.
- `Member` and `Loan` with a one-to-many relationship.
- `Book` and `Loan` with a one-to-many relationship.

## Order normalization

- `order_normalization.md` — works through first, second, and third normal forms.
- `normalized_orders.sql` — creates and populates the final 3NF schema.

The normalized order design separates data into:

- `Customers`
- `Orders`
- `Products`
- `Order_Details`

## Run the SQL examples

Use a PostgreSQL database or another compatible relational database, then execute the scripts with your database client. For PostgreSQL:

```bash
psql your_database -f library_schema.sql
psql your_database -f normalized_orders.sql
```

The scripts demonstrate how primary keys, foreign keys, unique constraints, and composite keys preserve data integrity while reducing duplication.


## How to Make (Step by Step)

1. Create the project folder and the files listed in this README.
2. Define the data, routes, queries, templates, or application logic described above.
3. Install the required runtime packages and configure any database or service.
4. Test the example using the commands and sample inputs provided in this folder.

## Steps to Run

1. Open a terminal in this folder.
2. Install dependencies and start any required database or service.
3. Run the command shown in this README.
4. Open the local URL, execute the database query, or inspect the generated output.
5. Stop the server or container when finished.

<p style="text-align:center; margin-top:32px;"><a href="./README.pdf" download="README.pdf" style="display:inline-block; padding:18px 32px; border:2px solid #9aa7b2; border-radius:10px; background:#ffffff; color:#1f2937; font-size:24px; text-decoration:none;">PDF</a></p>

