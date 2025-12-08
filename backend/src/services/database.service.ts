/**
 * Vehicle Database Service
 * Loads and manages vehicle data with caching and filtering
 * Production-ready with advanced queries
 */

import * as fs from "fs";
import * as path from "path";
import { fileURLToPath } from "url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

interface Vehicle {
  Marque: string;
  Modele: string;
  Annee: string;
  Config: string;
  Transmission?: string;
  Carburant: string;
  Puissance: string;
  Vitesse: string;
  Acceleration?: string;
  Consommation?: string;
  PrixEstime?: number;
  PuissanceNum?: number;
  VitesseNum?: number;
  Source?: string;
  DateScrape?: string;
}

interface QueryOptions {
  marque?: string;
  modele?: string;
  annee?: string;
  config?: string;
  carburant?: string;
  priceMin?: number;
  priceMax?: number;
  puissanceMin?: number;
  puissanceMax?: number;
  anneeMin?: number;
  anneeMax?: number;
  transmission?: string;
  limit?: number;
  offset?: number;
}

interface Metadata {
  total_vehicles: number;
  unique_brands: number;
  unique_models: number;
  year_range: { min: number; max: number };
  fuels: string[];
  configs: string[];
  loaded_at: string;
  file_hash: string;
}

interface Stats {
  is_loaded: boolean;
  total_vehicles: number;
  metadata: Metadata;
  cache_size: number;
}

class VehicleDatabase {
  private vehicles: Vehicle[] = [];
  private isLoaded: boolean = false;
  private cache: Map<string, Vehicle[]> = new Map();
  private metadata: Metadata | null = null;
  private dataFilePath: string;

  constructor(dataFilePath: string) {
    this.dataFilePath = dataFilePath;
  }

  /**
   * Initialize and load data
   */
  public async initialize(): Promise<boolean> {
    try {
      console.log("[INFO] Loading vehicle database...");

      if (!fs.existsSync(this.dataFilePath)) {
        console.error(`[ERROR] Data file not found: ${this.dataFilePath}`);
        return false;
      }

      const fileSize = fs.statSync(this.dataFilePath).size / (1024 * 1024);
      console.log(`[INFO] File size: ${fileSize.toFixed(2)} MB`);

      const rawData = fs.readFileSync(this.dataFilePath, "utf-8");
      this.vehicles = JSON.parse(rawData);

      if (!Array.isArray(this.vehicles) || this.vehicles.length === 0) {
        console.error("[ERROR] Invalid data format");
        return false;
      }

      this.isLoaded = true;
      this._generateMetadata();

      console.log(
        `[OK] Database loaded: ${this.vehicles.length} vehicles`
      );
      return true;
    } catch (error) {
      console.error(`[ERROR] Failed to load database: ${error}`);
      return false;
    }
  }

  /**
   * Generate metadata from vehicles
   */
  private _generateMetadata(): void {
    try {
      const brands = new Set(this.vehicles.map((v) => v.Marque));
      const models = new Set(this.vehicles.map((v) => v.Modele));
      const years = this.vehicles
        .map((v) => parseInt(v.Annee))
        .filter((y) => !isNaN(y));
      const fuels = new Set(this.vehicles.map((v) => v.Carburant));
      const configs = new Set(this.vehicles.map((v) => v.Config));

      this.metadata = {
        total_vehicles: this.vehicles.length,
        unique_brands: brands.size,
        unique_models: models.size,
        year_range: {
          min: Math.min(...years),
          max: Math.max(...years),
        },
        fuels: Array.from(fuels),
        configs: Array.from(configs),
        loaded_at: new Date().toISOString(),
        file_hash: this._getFileHash(),
      };

      console.log(
        `[INFO] Metadata: ${brands.size} brands, ${models.size} models`
      );
    } catch (error) {
      console.warn(`[WARN] Error generating metadata: ${error}`);
    }
  }

  /**
   * Get file hash for integrity checking
   */
  private _getFileHash(): string {
    try {
      const crypto = require("crypto");
      const fileBuffer = fs.readFileSync(this.dataFilePath);
      return crypto.createHash("md5").update(fileBuffer).digest("hex");
    } catch {
      return "";
    }
  }

  /**
   * Query vehicles with advanced filtering
   */
  public query(options: QueryOptions): Vehicle[] {
    // Check cache
    const cacheKey = JSON.stringify(options);
    if (this.cache.has(cacheKey)) {
      return this.cache.get(cacheKey) || [];
    }

    let results = [...this.vehicles];

    // Filter by brand
    if (options.marque) {
      results = results.filter(
        (v) => v.Marque.toLowerCase() === options.marque!.toLowerCase()
      );
    }

    // Filter by model
    if (options.modele) {
      results = results.filter(
        (v) => v.Modele.toLowerCase() === options.modele!.toLowerCase()
      );
    }

    // Filter by year
    if (options.annee) {
      results = results.filter((v) => v.Annee === options.annee);
    }

    // Filter by year range
    if (options.anneeMin) {
      results = results.filter((v) => parseInt(v.Annee) >= options.anneeMin!);
    }
    if (options.anneeMax) {
      results = results.filter((v) => parseInt(v.Annee) <= options.anneeMax!);
    }

    // Filter by config
    if (options.config) {
      results = results.filter(
        (v) => v.Config.toLowerCase() === options.config!.toLowerCase()
      );
    }

    // Filter by fuel
    if (options.carburant) {
      results = results.filter(
        (v) => v.Carburant.toLowerCase() === options.carburant!.toLowerCase()
      );
    }

    // Filter by transmission
    if (options.transmission) {
      results = results.filter(
        (v) =>
          v.Transmission &&
          v.Transmission.toLowerCase() === options.transmission!.toLowerCase()
      );
    }

    // Filter by price range
    if (options.priceMin || options.priceMax) {
      results = results.filter((v) => {
        const price = v.PrixEstime || 0;
        if (options.priceMin && price < options.priceMin) return false;
        if (options.priceMax && price > options.priceMax) return false;
        return true;
      });
    }

    // Filter by power range
    if (options.puissanceMin || options.puissanceMax) {
      results = results.filter((v) => {
        const power = v.PuissanceNum || 0;
        if (options.puissanceMin && power < options.puissanceMin)
          return false;
        if (options.puissanceMax && power > options.puissanceMax)
          return false;
        return true;
      });
    }

    // Apply pagination
    const offset = options.offset || 0;
    const limit = options.limit || 100;

    const paginatedResults = results.slice(offset, offset + limit);

    // Cache results
    this.cache.set(cacheKey, paginatedResults);

    return paginatedResults;
  }

  /**
   * Get all vehicles
   */
  public getAll(limit?: number, offset?: number): Vehicle[] {
    return this.query({ limit, offset });
  }

  /**
   * Get vehicles by brand
   */
  public getByBrand(brand: string): Vehicle[] {
    return this.query({ marque: brand });
  }

  /**
   * Get vehicles by brand and model
   */
  public getByModel(brand: string, model: string): Vehicle[] {
    return this.query({ marque: brand, modele: model });
  }

  /**
   * Get vehicles by year
   */
  public getByYear(year: number): Vehicle[] {
    return this.query({ annee: year.toString() });
  }

  /**
   * Search vehicles
   */
  public search(query: string): Vehicle[] {
    const q = query.toLowerCase();
    return this.vehicles.filter(
      (v) =>
        v.Marque.toLowerCase().includes(q) ||
        v.Modele.toLowerCase().includes(q) ||
        v.Config.toLowerCase().includes(q)
    );
  }

  /**
   * Get metadata
   */
  public getMetadata(): Metadata | null {
    return this.metadata;
  }

  /**
   * Get statistics
   */
  public getStats(): Stats {
    return {
      is_loaded: this.isLoaded,
      total_vehicles: this.vehicles.length,
      metadata: this.metadata || ({} as Metadata),
      cache_size: this.cache.size,
    };
  }

  /**
   * Get distinct values
   */
  public getDistinct(field: keyof Vehicle): string[] {
    const values = new Set(
      this.vehicles
        .map((v) => v[field])
        .filter((v) => v !== undefined && v !== null)
        .map((v) => String(v))
    );
    return Array.from(values).sort();
  }

  /**
   * Clear cache
   */
  public clearCache(): void {
    this.cache.clear();
  }
}

// Export singleton instance
// Resolve data.json from project root
const getDataPath = () => {
  // Try multiple possible paths
  const possiblePaths = [
    path.resolve(__dirname, "../../ETL/Output/data.json"),
    path.resolve(__dirname, "../../../ETL/Output/data.json"),
    path.join("C:\\Users\\amine\\Desktop\\API_Vehicules-main\\ETL\\Output\\data.json"),
  ];

  for (const filePath of possiblePaths) {
    if (fs.existsSync(filePath)) {
      return filePath;
    }
  }

  return possiblePaths[0]; // Return first path as fallback
};

const dataFilePath = getDataPath();
const vehicleDB = new VehicleDatabase(dataFilePath);

export { VehicleDatabase, vehicleDB, Vehicle, QueryOptions, Stats, Metadata };
