---
layout: default
title: Lecture 4 — API Testing and HTTP Requests
permalink: /Theory/Lecture%204/
---



# Lecture 4 — API Testing and HTTP Requests

**SAP ID:** 590014609

This lecture demonstrates how to test backend APIs and inspect HTTP requests using browser developer tools, `curl`, Postman, and JavaScript's `fetch` API.

## Exercises

- **Exercise 1:** Inspect API requests with browser DevTools.
- **Exercise 2:** Test API endpoints from the command line with `curl`.
- **Exercise 3:** Send requests and inspect responses with Postman.
- **Exercise 4:** Compare browser DevTools and Postman while testing APIs.
- **Exercise 5:** Use verbose `curl` output and Postman to inspect request details.

The screenshots in this folder show the completed requests and responses for each exercise.

## Fetch example

The `Lab Exercise 4/fetch-students.js` file requests students from a local API and filters the response to only CSE students:

```bash
node "Lab Exercise 4/fetch-students.js"
```

The API must be running at `http://localhost:3000/students` before executing the script. The endpoint should return a JSON array of student objects containing a `branch` field.

## Useful commands

```bash
# Make a basic GET request
curl http://localhost:3000/students

# Display request and response details
curl -v http://localhost:3000/students
```

Postman can be used for the same endpoints when a graphical interface is preferred.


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

