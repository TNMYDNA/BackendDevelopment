---
layout: default
title: Lecture 7 — Browser Storage and JSON
permalink: /Theory/Lecture%207/
---



# Lecture 7 — Browser Storage and JSON

**SAP ID:** 590014609

This lecture explores browser storage APIs and JSON serialization. The examples use `localStorage`, `sessionStorage`, `JSON.stringify()`, and `JSON.parse()` to save and retrieve data in the browser.

## Topics covered

- Saving, reading, removing, and clearing `localStorage` values.
- Using temporary `sessionStorage` data.
- Converting JavaScript objects to JSON strings and back again.
- Storing simple objects, nested objects, and arrays of objects.
- Creating reusable `save()` and `load()` storage helpers.
- Inspecting stored values with browser DevTools.
- Building a Notes/Todo app backed by `localStorage`.

## Run the examples

Open any HTML file directly in a browser, or serve this folder with a local web server. For example:

```bash
python3 -m http.server 8000
```

Then open 'http://localhost:8000' and select an exercise.

Open the browser developer tools to view the console output and inspect stored values under the browser's Storage or Application panel.

## Final task

Open `Final-Task-Notes-App.html` to use the Notes/Todo app. It supports:

- Adding notes
- Editing notes
- Marking notes complete
- Deleting notes
- Persisting notes in `localStorage`

Stored notes remain available after refreshing the page until the site's storage is cleared.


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

