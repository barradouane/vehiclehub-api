# VehicleHub

**Python ETL · Node.js · Express · TypeScript**

VehicleHub turns a vehicle catalogue into a searchable HTTP API. The [dataset summary](ETL/Output/data_summary.json) records **63,000 vehicle entries**. A client can discover available filters, search by make and model, and inspect catalogue statistics.

| Vehicle entries | Distinct brand labels | Model labels | Model years |
| ---: | ---: | ---: | ---: |
| 63,000 | 89 | 234 | 1990–2025 |

## How a lookup works

```mermaid
flowchart TD
    A["Python ETL"] --> B["JSON catalogue"]
    B --> C["In-memory data service"]
    D["Client request"] --> E["Express router"]
    E --> F["Vehicle controller"]
    F --> C
    C --> G["Filtered JSON response"]
```

## Try the API

From the repository root, start the backend with the included dataset.

```bash
cd backend
npm install
npm start
```

In a second terminal, inspect the catalogue before building a query.

```bash
curl http://localhost:5000/vehicles/stats
curl http://localhost:5000/vehicles/filters
```

## From source data to a response

| Component | Responsibility |
| --- | --- |
| [Python pipeline](ETL/run_pipeline.py) | Coordinates dataset preparation. |
| [Data service](backend/src/services/database.service.ts) | Loads the JSON catalogue and implements lookups and statistics. |
| [Express router](backend/src/routes/vehicules.routes.ts) | Maps HTTP methods and paths to the [controllers](backend/src/controllers/vehicles.controller.ts). |

The [Express application](backend/src/index.ts) mounts the router at `/vehicles` and keeps `/students` as a compatibility alias. The catalogue routes accept requests without a login or bearer token. Browser CORS headers govern cross-origin access.

## Query guide

| Request | Purpose |
| --- | --- |
| `GET /vehicles/` | Browse the catalogue |
| `GET /vehicles/brand/:marque` | Select a manufacturer |
| `GET /vehicles/brand/:marque/model/:modele` | Narrow the selection to a model |
| `GET /vehicles/year/:year` | Select a year |
| `POST /vehicles/query` | Submit a structured query |

[Backend startup notes](backend/STARTUP.md) · [ETL configuration](ETL/config.json)

## Author

[Amine Barradouane](https://github.com/barradouane)
