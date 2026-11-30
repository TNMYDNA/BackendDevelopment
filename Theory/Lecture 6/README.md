---
layout: default
title: Lecture 6 — Sessions, Cookies, and Query Strings
permalink: /Theory/Lecture%206/
---

# Lecture 6 — Sessions, Cookies, and Query Strings

**SAP ID:** 590014609

This lecture demonstrates common ways to maintain user state and read client-supplied values in Express.js applications.

## Examples

- `Task-1-Sessions.js` — starts a session, displays a profile, and logs the user out using `express-session`.
- `Task-2-Cookies.js` — sets, reads, and deletes a cookie using `cookie-parser`.
- `Task-3-Query-Strings.js` — reads `user` and `role` values from a URL query string.

## Installation

From this directory, install the required packages:

```bash
npm init -y
npm install express express-session cookie-parser
```

<p style="text-align:center; margin-top:32px;"><a href="./README.pdf" download="README.pdf" style="display:inline-block; padding:18px 32px; border:2px solid #9aa7b2; border-radius:10px; background:#ffffff; color:#1f2937; font-size:24px; text-decoration:none;">PDF</a></p>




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


## Run an example

Start one script at a time:

```bash
node Task-1-Sessions.js
```

The examples listen on port `3000`. Stop the running server before starting another example.

## Routes

### Sessions

- `GET /login` — starts a session for `JohnDoe`.
- `GET /profile` — displays the active session user.
- `GET /logout` — destroys the session.

### Cookies

- `GET /setcookie` — creates a username cookie.
- `GET /getcookie` — reads the username cookie.
- `GET /deletecookie` — removes the cookie.

### Query strings

Open the following URL after starting `Task-3-Query-Strings.js`:

```text
http://localhost:3000/welcome?user=Aarav&role=student
```
