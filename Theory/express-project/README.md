# Express Project

**SAP ID:** 590014609

A small Express.js server with a welcome route and a sample students API.

## Installation

From this directory, install the dependencies:

```bash
npm install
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


## Run the server

Start the application with:

```bash
npm start
```

The server listens on port `3000`. Open [http://localhost:3000](http://localhost:3000).

For development with automatic restarts, run:

```bash
npm run dev
```

## API endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Returns a welcome message. |
| `GET` | `/api/students` | Returns a JSON list of sample students. |

Example:

```bash
curl http://localhost:3000/api/students
```
