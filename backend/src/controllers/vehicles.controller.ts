/**
 * Vehicle Controller
 * Handles all vehicle API requests with advanced filtering
 */

import { Request, Response } from "express";
import { vehicleDB, QueryOptions } from "../services/database.service.js";

/**
 * Get all vehicles with pagination and filtering
 * GET /vehicles?limit=20&offset=0&carburant=Essence&priceMin=10000&priceMax=30000
 */
export const getAllVehicles = (req: Request, res: Response) => {
  try {
    const options: QueryOptions = {
      limit: parseInt(req.query.limit as string) || 100,
      offset: parseInt(req.query.offset as string) || 0,
      marque: req.query.marque as string,
      modele: req.query.modele as string,
      annee: req.query.annee as string,
      config: req.query.config as string,
      carburant: req.query.carburant as string,
      transmission: req.query.transmission as string,
      priceMin: req.query.priceMin ? parseInt(req.query.priceMin as string) : undefined,
      priceMax: req.query.priceMax ? parseInt(req.query.priceMax as string) : undefined,
      puissanceMin: req.query.puissanceMin ? parseInt(req.query.puissanceMin as string) : undefined,
      puissanceMax: req.query.puissanceMax ? parseInt(req.query.puissanceMax as string) : undefined,
      anneeMin: req.query.anneeMin ? parseInt(req.query.anneeMin as string) : undefined,
      anneeMax: req.query.anneeMax ? parseInt(req.query.anneeMax as string) : undefined,
    };

    const results = vehicleDB.query(options);

    res.status(200).json({
      success: true,
      count: results.length,
      pagination: {
        limit: options.limit,
        offset: options.offset,
      },
      filters: {
        marque: options.marque || null,
        modele: options.modele || null,
        carburant: options.carburant || null,
        anneeMin: options.anneeMin || null,
        anneeMax: options.anneeMax || null,
        priceMin: options.priceMin || null,
        priceMax: options.priceMax || null,
      },
      data: results,
    });
  } catch (error) {
    res.status(500).json({ success: false, error: String(error) });
  }
};

/**
 * Get vehicles by brand
 * GET /vehicles/brand/BMW
 */
export const getByBrand = (req: Request, res: Response) => {
  try {
    const { marque } = req.params;
    const results = vehicleDB.getByBrand(marque);

    res.status(200).json({
      success: true,
      brand: marque,
      count: results.length,
      data: results.slice(0, 100), // Limit to 100
    });
  } catch (error) {
    res.status(500).json({ success: false, error: String(error) });
  }
};

/**
 * Get vehicles by brand and model
 * GET /vehicles/brand/BMW/model/3-Series
 */
export const getByModel = (req: Request, res: Response) => {
  try {
    const { marque, modele } = req.params;
    const results = vehicleDB.getByModel(marque, modele);

    res.status(200).json({
      success: true,
      brand: marque,
      model: modele,
      count: results.length,
      data: results,
    });
  } catch (error) {
    res.status(500).json({ success: false, error: String(error) });
  }
};

/**
 * Get vehicles by year
 * GET /vehicles/year/2020
 */
export const getByYear = (req: Request, res: Response) => {
  try {
    const { year } = req.params;
    const results = vehicleDB.getByYear(parseInt(year));

    res.status(200).json({
      success: true,
      year: parseInt(year),
      count: results.length,
      data: results.slice(0, 100), // Limit to 100
    });
  } catch (error) {
    res.status(500).json({ success: false, error: String(error) });
  }
};

/**
 * Search vehicles
 * GET /vehicles/search?q=BMW
 */
export const searchVehicles = (req: Request, res: Response) => {
  try {
    const { q } = req.query;

    if (!q || typeof q !== "string" || q.length < 2) {
      return res.status(400).json({
        success: false,
        error: "Search query must be at least 2 characters",
      });
    }

    const results = vehicleDB.search(q);

    res.status(200).json({
      success: true,
      query: q,
      count: results.length,
      data: results.slice(0, 100), // Limit to 100
    });
  } catch (error) {
    res.status(500).json({ success: false, error: String(error) });
  }
};

/**
 * Get advanced filters
 * GET /vehicles/filters
 */
export const getFilters = (req: Request, res: Response) => {
  try {
    const metadata = vehicleDB.getMetadata();

    res.status(200).json({
      success: true,
      filters: {
        brands: vehicleDB.getDistinct("Marque"),
        fuels: vehicleDB.getDistinct("Carburant"),
        configs: vehicleDB.getDistinct("Config"),
        transmissions: vehicleDB.getDistinct("Transmission"),
        years: metadata?.year_range,
        totalModels: metadata?.unique_models,
      },
    });
  } catch (error) {
    res.status(500).json({ success: false, error: String(error) });
  }
};

/**
 * Get API statistics and metadata
 * GET /vehicles/stats
 */
export const getStats = (req: Request, res: Response) => {
  try {
    const stats = vehicleDB.getStats();

    res.status(200).json({
      success: true,
      stats,
    });
  } catch (error) {
    res.status(500).json({ success: false, error: String(error) });
  }
};

/**
 * Advanced query endpoint
 * POST /vehicles/query
 * Body: { marque, modele, anneeMin, anneeMax, carburant, priceMin, priceMax, limit, offset }
 */
export const advancedQuery = (req: Request, res: Response) => {
  try {
    const options: QueryOptions = req.body;

    // Validate options
    if (options.limit && options.limit > 1000) {
      options.limit = 1000;
    }

    const results = vehicleDB.query(options);

    res.status(200).json({
      success: true,
      count: results.length,
      filters: options,
      data: results,
    });
  } catch (error) {
    res.status(500).json({ success: false, error: String(error) });
  }
};

/**
 * Get vehicle by specific criteria (brand, model, year, config)
 * GET /vehicles/BMW/3-Series/2020/Sport
 */
export const getSpecific = (req: Request, res: Response) => {
  try {
    const { marque, modele, annee, config } = req.params;

    const results = vehicleDB.query({
      marque,
      modele,
      annee,
      config,
      limit: 100,
    });

    res.status(200).json({
      success: true,
      criteria: { marque, modele, annee, config },
      count: results.length,
      data: results,
    });
  } catch (error) {
    res.status(500).json({ success: false, error: String(error) });
  }
};
