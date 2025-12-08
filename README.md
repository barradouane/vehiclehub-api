# 🚗 VehicleHub - Advanced Vehicle Database API

> **A production-ready full-stack application for comprehensive vehicle data management, featuring web scraping, ETL pipeline, and RESTful API with advanced filtering capabilities.**

![Status](https://img.shields.io/badge/status-active-success.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Version](https://img.shields.io/badge/version-2.0-brightgreen.svg)

## 📋 Overview

VehicleHub is an enterprise-grade vehicle database platform built with **Node.js + TypeScript** backend and a **Python-based ETL pipeline**. It provides:

- **63,000+ vehicle records** from automated web scraping
- **Advanced filtering** (price, fuel type, year range, transmission, etc.)
- **RESTful API** with pagination, search, and aggregations
- **Production-ready** architecture with error handling and validation
- **Scalable design** supporting growth to millions of records

## 🎯 Features

### Backend API (Node.js/TypeScript)
- ✅ **Multiple filter endpoints** - Filter by brand, model, year, price, fuel type, etc.
- ✅ **Advanced query system** - POST-based complex filtering with caching
- ✅ **Search functionality** - Full-text search across vehicle attributes
- ✅ **Statistics & metadata** - Real-time database stats and available filters
- ✅ **Pagination** - Offset-based pagination with configurable limits
- ✅ **CORS support** - Cross-origin requests enabled
- ✅ **Error handling** - Comprehensive error management and logging

### ETL Pipeline (Python)
- ✅ **Automated web scraping** - Extract data from multiple vehicle databases
- ✅ **Data transformation** - Clean, deduplicate, and enrich vehicle data
- ✅ **JSON & CSV export** - Multiple output formats for integration
- ✅ **Data validation** - JSON schema validation and integrity checks
- ✅ **Configurable pipeline** - Centralized configuration for easy customization

## 🚀 Quick Start

### Prerequisites
- **Node.js** 16+ 
- **Python** 3.8+
- **npm** or **yarn**

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/vehiclehub.git
cd vehiclehub

# Install backend dependencies
cd backend
npm install

# Install ETL dependencies
cd ../ETL
pip install -r requirements.txt
```

### Running the Application

#### Start the Backend API
```bash
cd backend
npm start
# Server runs at http://localhost:5000
```

#### Run the ETL Pipeline
```bash
cd ETL
python run_pipeline.py
```

## 📚 API Endpoints

### Base URL
```
http://localhost:5000
```

### Vehicles
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Root endpoint with available endpoints |
| GET | `/health` | Health check with database status |
| GET | `/vehicles` | Get all vehicles with filters & pagination |
| GET | `/vehicles/filters` | Get available filters and metadata |
| GET | `/vehicles/stats` | Get database statistics |
| GET | `/vehicles/search?q=BMW` | Search vehicles by query |
| POST | `/vehicles/query` | Advanced query with complex filters |
| GET | `/vehicles/brand/:marque` | Get vehicles by brand |
| GET | `/vehicles/brand/:marque/model/:modele` | Get vehicles by brand and model |
| GET | `/vehicles/year/:year` | Get vehicles by year |
| GET | `/vehicles/:marque/:modele/:annee/:config` | Get specific vehicle |

### Example Requests

**Get BMW vehicles with price range:**
```bash
curl "http://localhost:5000/vehicles?marque=BMW&priceMin=20000&priceMax=50000&limit=10"
```

**Advanced POST query:**
```bash
curl -X POST http://localhost:5000/vehicles/query \
  -H "Content-Type: application/json" \
  -d '{
    "marque": "Peugeot",
    "carburant": "Diesel",
    "anneeMin": 2020,
    "anneeMax": 2025,
    "priceMax": 30000,
    "limit": 5
  }'
```

**Search for vehicles:**
```bash
curl "http://localhost:5000/vehicles/search?q=Tesla%20Model%203"
```

## 📊 Project Structure

```
vehiclehub/
├── backend/
│   ├── src/
│   │   ├── index.ts                    # Express server
│   │   ├── controllers/
│   │   │   └── vehicles.controller.ts  # Request handlers
│   │   ├── routes/
│   │   │   └── vehicules.routes.ts     # Route definitions
│   │   ├── services/
│   │   │   └── database.service.ts     # Database & queries
│   │   └── mocks/
│   │       └── vehicules.mocks.ts      # Fallback data
│   ├── build/                          # Compiled JavaScript
│   ├── package.json
│   ├── tsconfig.json
│   └── nodemon.json
│
├── ETL/
│   ├── DEV/
│   │   ├── scrapp_indiv_1.py           # Web scraping
│   │   ├── data_vehicule_v1.5.py       # Data transformation
│   │   ├── json_repair.py              # Validation
│   │   └── data_loader.py              # Local testing
│   ├── Output/
│   │   ├── data.json                   # Final dataset (63,000 records)
│   │   ├── data.csv                    # CSV export
│   │   └── data_summary.json           # Metadata
│   ├── run_pipeline.py                 # Pipeline orchestrator
│   ├── config.json                     # Configuration
│   ├── requirements.txt                # Python dependencies
│   └── README.md                       # ETL documentation
│
└── README.md                           # This file
```

## 🛠️ Technology Stack

### Backend
- **Runtime:** Node.js
- **Language:** TypeScript 5.0
- **Framework:** Express.js 4.18
- **Body Parser:** body-parser 1.20
- **Development:** nodemon, ts-node

### ETL Pipeline
- **Language:** Python 3.8+
- **Web Scraping:** requests, BeautifulSoup4
- **Data Processing:** pandas
- **HTML Parsing:** lxml

### Data
- **Format:** JSON (in-memory database)
- **Size:** ~26 MB (63,000+ vehicles)
- **Schema:** Vehicle object with 15+ attributes

## 📈 Dataset Overview

| Metric | Value |
|--------|-------|
| Total Vehicles | 63,000+ |
| Unique Brands | 89 |
| Unique Models | 234+ |
| Year Range | 1990 - 2025 |
| File Size | 26.05 MB |
| CSV Export | 7.12 MB |

## 🔧 Configuration

Edit `ETL/config.json` for pipeline settings:

```json
{
  "scraping": {
    "timeout": 5000,
    "retry_attempts": 3,
    "delay_between_requests": 1000
  },
  "output": {
    "format": ["json", "csv"],
    "directory": "Output"
  }
}
```

## 🔒 Security Considerations

- CORS headers configured for production use
- Input validation for query parameters
- Error handling prevents information leakage
- Proper HTTP status codes
- Rate limiting recommended for production

## 🚀 Deployment

### Docker (Recommended)

```bash
# Build and run with Docker
docker build -t vehiclehub .
docker run -p 5000:5000 vehiclehub
```

### Production Checklist

- [ ] Environment variables configured
- [ ] Database moved to MongoDB/PostgreSQL
- [ ] Redis cache implemented
- [ ] Rate limiting enabled
- [ ] Logging system in place
- [ ] Unit tests passing
- [ ] API documentation deployed
- [ ] SSL/HTTPS configured
- [ ] CDN for static assets
- [ ] Database backups scheduled

## 📝 API Usage Examples

### Using cURL
```bash
# Get all filters
curl http://localhost:5000/vehicles/filters

# Get top 10 vehicles
curl "http://localhost:5000/vehicles?limit=10"

# Search and filter
curl "http://localhost:5000/vehicles?carburant=Electric&priceMax=50000"
```

### Using Python
```python
import requests

# Get vehicles
response = requests.get('http://localhost:5000/vehicles', params={
    'marque': 'Tesla',
    'limit': 5
})
vehicles = response.json()
print(f"Found {vehicles['count']} vehicles")
```

### Using JavaScript/Node.js
```javascript
const fetch = require('node-fetch');

const response = await fetch('http://localhost:5000/vehicles?limit=10');
const data = await response.json();
console.log(`Found ${data.count} vehicles`);
```

## 🧪 Testing

```bash
# Run backend tests (when implemented)
cd backend
npm test

# Run ETL tests
cd ETL
pytest

# Integration tests
npm run test:integration
```

## 📚 Documentation

- [Backend API Documentation](./backend/README.md)
- [ETL Pipeline Guide](./ETL/README.md)
- [Architecture Overview](./ARCHITECTURE.md)

## 🎯 Roadmap

- [ ] MongoDB integration for scalability
- [ ] Redis caching for performance
- [ ] JWT authentication
- [ ] GraphQL endpoint
- [ ] WebSocket real-time updates
- [ ] Mobile app (React Native)
- [ ] Analytics dashboard
- [ ] Advanced export formats (Excel, PDF)
- [ ] CI/CD pipeline (GitHub Actions)
- [ ] Kubernetes deployment




## 👨‍💻 Author

**Barradouane Amine**
- Email: amine.barradouane@gmail.com
- GitHub: [@barradouane](https://github.com/barradouane)

