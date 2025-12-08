import express from "express";
import bodyParser from "body-parser";
import { router } from "./routes/vehicules.routes.js";
import { vehicleDB } from "./services/database.service.js";

const hostname = "0.0.0.0";
const port = 5000;
const app = express();

// Middleware
app.use(bodyParser.json({ limit: "50mb" }));
app.use(bodyParser.urlencoded({ limit: "50mb", extended: true }));

// CORS headers
app.use((req, res, next) => {
  res.header("Access-Control-Allow-Origin", "*");
  res.header("Access-Control-Allow-Headers", "Origin, X-Requested-With, Content-Type, Accept");
  next();
});

// Root endpoint
app.get("/", (req, res) => {
  res.json({
    name: "Vehicle API",
    version: "2.0",
    description: "Complete vehicle database API with advanced filtering",
    endpoints: {
      "/vehicles": "Get all vehicles (with filtering and pagination)",
      "/vehicles/filters": "Get available filters",
      "/vehicles/stats": "Get database statistics",
      "/vehicles/search?q=BMW": "Search vehicles",
      "/vehicles/brand/:marque": "Get vehicles by brand",
      "/vehicles/brand/:marque/model/:modele": "Get vehicles by brand and model",
      "/vehicles/year/:year": "Get vehicles by year",
      "/vehicles/query": "Advanced query (POST)",
    },
  });
});

// Mount routes
app.use("/vehicles", router);
app.use("/students", router); // Backward compatibility

// Health check
app.get("/health", (req, res) => {
  const stats = vehicleDB.getStats();
  res.json({
    status: "ok",
    database: {
      loaded: stats.is_loaded,
      vehicles: stats.total_vehicles,
    },
  });
});

// Error handling
app.use((err: any, req: express.Request, res: express.Response, next: express.NextFunction) => {
  console.error("[ERROR]", err);
  res.status(500).json({
    success: false,
    error: "Internal server error",
  });
});

// Start server
const startServer = async () => {
  console.log("\n[INFO] Vehicle API v2.0");
  console.log("[INFO] Initializing database...\n");

  const initialized = await vehicleDB.initialize();

  if (!initialized) {
    console.error("[ERROR] Failed to initialize database!");
    process.exit(1);
  }

  app.listen(port, hostname, () => {
    console.log(`\n[OK] Server running at http://localhost:${port}/`);
    console.log(`[OK] API ready for requests\n`);
  });
};

startServer();