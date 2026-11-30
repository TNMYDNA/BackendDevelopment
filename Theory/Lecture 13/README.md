---
layout: default
title: Lecture 13 — Relational and NoSQL Databases
permalink: /Theory/Lecture%2013/
---



# Lecture 13 — Relational and NoSQL Databases

**SAP ID:** 590014609

This lecture introduces database fundamentals by comparing PostgreSQL, a relational database, with MongoDB, a NoSQL document database. The examples use the same student-management scenario in both systems.

## Files

- `student_management.sql` — PostgreSQL database, table, insert, select, update, and delete operations.
- `mongodb_students.js` — MongoDB collection creation, document insertion, and student queries.
- `postgresql-quick-reference.md` — PostgreSQL command-line reference.
- `sql-vs-mongodb.md` — space for SQL and MongoDB comparison notes.

## PostgreSQL example

Create the database and open it with `psql`:

```bash
createdb student_management
psql student_management
```

Run the contents of `student_management.sql` in the PostgreSQL client:

```bash
psql student_management -f student_management.sql
```

The script creates a `students` table and demonstrates filtering CSE students, querying enrollment dates, updating a branch, and deleting a record.

## MongoDB example

Open the MongoDB shell and run the script:

```bash
mongosh
load("mongodb_students.js")
```

The script uses the `student_management` database, inserts three student documents into the `students` collection, and queries students by branch and enrollment date.

## Key difference

PostgreSQL stores structured rows in tables with a defined schema. MongoDB stores flexible JSON-like documents in collections. Both examples implement similar student queries using their respective query languages.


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

