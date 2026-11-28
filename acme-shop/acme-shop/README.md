# Acme Shop: "customer in a box" demo for Black Duck scans

A small online store made of three services, each in its own container, built with
deliberately old libraries so an SCA scan has realistic findings.

| Service | Language | Port | Role |
|---|---|---|---|
| orders-api | Java 17 + Maven | 8081 | Sample orders as JSON |
| recommendations | Python 3.9 + Flask | 8082 | "Customers also bought", reads the Orders API |
| storefront | Node 18 + Express | 8080 | The web page, reads both services |

## Safety

- The old library versions are **pinned on purpose**. The code never logs or parses user input, so it does not exercise the flaws.
- Ports bind to `127.0.0.1` only. Run this inside the VM and never expose it to a real network.
- Never commit `.env` (it holds your Black Duck token).

## Run it

```bash
scripts/up.sh          # build and start
# open http://localhost:8080 in Firefox inside the VM
scripts/reset.sh       # back to the starting state
docker compose down    # stop
```

The first build downloads base images and libraries, so allow a few minutes.

## Scan it with Black Duck

1. Copy `.env.example` to `.env`; fill in your instance URL and API token.
2. Download Detect using the current steps at docs.blackduck.com and set `DETECT_CMD`.
3. Run `scripts/scan-all.sh`. Each service is scanned as source and as a container image, giving six projects in Black Duck.

## What you should expect to see (confirm in the UI; IDs vary by data source)

- **orders-api:** log4j-core 2.14.1 (Log4Shell family), jackson-databind 2.9.8 (several deserialization CVEs), commons-collections 3.2.1. jackson-core and jackson-annotations arrive as transitive dependencies.
- **storefront:** lodash 4.17.15 (prototype pollution and template issues), plus qs 6.7.0 and body-parser 1.19.0 pulled in transitively by express 4.17.1.
- **recommendations:** Flask 1.1.2, Werkzeug 1.0.1, Jinja2 2.11.3, requests 2.25.0, urllib3 1.26.4, cryptography 3.3.2, all with published advisories.
- **Images:** base image findings (old Node, Python and Java images, plus OS packages) that no developer chose.

## Suggested demo flow (10 minutes)

1. Show the running store, then say: three teams, three languages, one product.
2. Run the scans and open the portfolio of projects in Black Duck.
3. Open `orders-api`: show a transitive dependency and how it got in.
4. Show the image scan: risk in layers nobody wrote.
5. Fix story: bump one dependency, rebuild with `scripts/reset.sh`, rescan, show the difference.

## Notes and limits

- Base images use floating tags (`node:18-alpine`, `python:3.9-slim`, `eclipse-temurin:17-jdk`). Once the demo works, pin them by digest so it never changes under you.
- The build was checked by reading and compile-checking the code in a sandbox that cannot reach Maven Central or Docker Hub. The first `docker compose up --build` on the VM is the first real full build; fix anything it surfaces.
