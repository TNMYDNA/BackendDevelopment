# Docker Build Example

**SAP ID:** 590014609

This folder demonstrates two ways to run an Nginx web server with Docker:

- `Dockerfile` builds an Ubuntu-based image and installs Nginx.
- `compose.yaml` starts the official Nginx image with Docker Compose.

## Build and run the Dockerfile image

From this directory, run:

```bash
docker build -t theory-nginx .
docker run --rm -p 8082:80 theory-nginx
```

<p><a href="./README.pdf" download="README.pdf">⬇️ Download this README as PDF</a></p>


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


Open [http://localhost:8082](http://localhost:8082) in a browser.

## Run with Docker Compose

```bash
docker compose up
```

The Compose configuration starts a container named `compose-nginx` and maps port `8082` on the host to port `80` in the container. Stop it with:

```bash
docker compose down
```
