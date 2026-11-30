# Docker Bind Mount Example



**SAP ID:** 590014609

This folder demonstrates how to share a file from the host machine with a Docker container using a bind mount.

## Files

- `test.txt` — a host file containing `Hello from Mac`.

## Run the example

From this directory, run:

```bash
docker run --rm \
  --mount type=bind,source="$(pwd)",target=/app,readonly \
  ubuntu:latest \
  cat /app/test.txt
```

Expected output:

```text
Hello from Mac
```

The folder is mounted at `/app` inside a temporary Ubuntu container. The `readonly` option prevents the container from modifying the host files, and `--rm` removes the container after the command finishes.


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

