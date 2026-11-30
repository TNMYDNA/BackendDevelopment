---
layout: default
title: Lecture 8 — Server-Side Rendering and Static Content
permalink: /Theory/Lecture%208/
---



# Lecture 8 — Server-Side Rendering and Static Content

**SAP ID:** 590014609

This lecture compares server-side rendering approaches in Node.js and Python, and demonstrates how Express serves static assets alongside rendered views.

## Sections

- **Part B — Node, Express, and EJS:** Renders home and student pages with EJS templates.
- **Part C — FastAPI and Jinja2:** Renders a student table with Jinja2 templates.
- **Part D — Express Static Content:** Serves files from a `public` directory and renders a student list with EJS.

## Node.js SSR example

From `Part-B-Node-Express-EJS/ssr-demo`, install dependencies and start the server:

```bash
npm install
npm start
```

Open 'http://localhost:3000' for the home page or 'http://localhost:3000/students' for the rendered student list.

## FastAPI and Jinja2 example

From `Part-C-FastAPI-Jinja2/ssr-python`, install the Python dependencies and run the application:

```bash
python -m pip install fastapi uvicorn jinja2
python main.py
```

Open 'http://127.0.0.1:8000' to view the rendered page.

## Static-content example

From `Part-D-Static-Content/express-static-demo`, install the dependencies and start the app:

```bash
npm install
node app.js
```

Open 'http://localhost:3000/students' to view the EJS-rendered student list. Files placed in the `public` directory are served as static content.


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

