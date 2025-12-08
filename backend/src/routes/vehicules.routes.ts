/**
 * Vehicle Routes - Complete API with advanced filtering
 */

import express, { Router } from "express";
import {
  getAllVehicles,
  getByBrand,
  getByModel,
  getByYear,
  searchVehicles,
  getFilters,
  getStats,
  advancedQuery,
  getSpecific,
} from "../controllers/vehicles.controller.js";

export const router: Router = express.Router();

// Root endpoint - get all with filtering and pagination
router.get("/", getAllVehicles);

// Advanced query endpoint
router.post("/query", advancedQuery);

// Get available filters and metadata
router.get("/filters", getFilters);

// Get statistics and database info
router.get("/stats", getStats);

// Search endpoint
router.get("/search", searchVehicles);

// Get by brand
router.get("/brand/:marque", getByBrand);

// Get by brand and model
router.get("/brand/:marque/model/:modele", getByModel);

// Get by year
router.get("/year/:year", getByYear);

// Get specific vehicle (brand/model/year/config)
router.get("/:marque/:modele/:annee/:config", getSpecific);

// Fallback for compatibility with old routes
router.get("/:marque", getByBrand);
router.get("/:marque/:modele", getByModel);
router.get("/:marque/:modele/:annee", (req, res) => {
  const { marque, modele, annee } = req.params;
  const { vehicleDB } = require("../services/database.service.js");
  const results = vehicleDB.query({
    marque,
    modele,
    annee,
    limit: 100,
  });
  res.status(200).json({
    success: true,
    count: results.length,
    data: results,
  });
});
