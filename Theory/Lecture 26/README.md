---
layout: default
title: Lecture 26 — Django Student Management API
permalink: /Theory/Lecture%2026/
---



# Lecture 26 — Django Student Management API

**SAP ID:** 590014609

This lecture contains a minimal Django project that exposes a JSON welcome endpoint for a student management system.

## Project structure

- `student_system/manage.py` — Django command-line entry point.
- `student_system/student_system/` — project settings, URL configuration, and WSGI/ASGI setup.
- `student_system/students/` — the students application, including its view and future model/admin files.

## Installation

From the `student_system` directory, install Django:

```bash
python -m pip install django
```

## Run the development server

```bash
python manage.py migrate
python manage.py runserver
```

Open 'http://127.0.0.1:8000/'. The root endpoint returns a JSON response containing the API message, version, and running status.

The Django admin is available at 'http://127.0.0.1:8000/admin/' after creating a superuser:

```bash
python manage.py createsuperuser
```

## API endpoint

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Returns the Student Management API status as JSON. |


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

