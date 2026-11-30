---
layout: default
title: Lecture 5 — FastAPI CRUD and API Documentation
permalink: /Theory/Lecture%205/
---



# Lecture 5 — FastAPI CRUD and API Documentation

**SAP ID:** 590014609

This lecture introduces FastAPI through in-memory CRUD APIs, query filtering, request validation with Pydantic, and automatically generated API documentation.

## Examples

- `Task-1-FastAPI-CRUD.py` — Student Management API with list, retrieve, create, update, delete, and branch-filtering endpoints.
- `Lab Exercise/Task-1-Course-API.py` — Course Management API with department filtering and full CRUD operations.
- `Task-1-Swagger.png` — Swagger UI documentation example.
- `Lab Exercise/Lab-Exercise-3-Swagger.png` — Swagger UI exercise result.
- `Lab Exercise/Lab-Exercise-4-ReDoc.png` — ReDoc documentation example.
- `Lab Exercise/Lab-Exercise-5-Department-Filter.png` — Department-filtering result.

## Installation

Install the required Python packages:

```bash
python -m pip install fastapi uvicorn pydantic
```

## Run an API

From this directory, start either application with Uvicorn:

```bash
uvicorn Task-1-FastAPI-CRUD:app --reload --port 5000
```

For the course API:

```bash
uvicorn "Lab Exercise.Task-1-Course-API:app" --reload --port 5001
```

The student API is available at 'http://127.0.0.1:5000', and the course API at 'http://127.0.0.1:5001'.

## API documentation

FastAPI generates interactive documentation automatically:

- Swagger UI: `/docs`
- ReDoc: `/redoc`

For example, open 'http://127.0.0.1:5000/docs' after starting the student API.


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

