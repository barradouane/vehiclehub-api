# 🚗 API Véhicules - Guide de Démarrage

## ⚡ Démarrage Rapide

### Option 1: Node.js Natif (RECOMMANDÉ)
```powershell
cd c:\Users\amine\Desktop\API_Vehicules-main\backend
node node_modules/typescript/bin/tsc
node build/index.js
```

### Option 2: Script Node
```powershell
cd c:\Users\amine\Desktop\API_Vehicules-main\backend
node start-api.js
```

### Option 3: npm start (Si nodemon fonctionne)
```powershell
cd c:\Users\amine\Desktop\API_Vehicules-main\backend
npm start
```

---

## 🌐 Endpoints Disponibles

### Récupérer tous les véhicules
```
GET http://127.0.0.1:5000/students
```

### Récupérer par marque
```
GET http://127.0.0.1:5000/students/bmw
GET http://127.0.0.1:5000/students/renault
GET http://127.0.0.1:5000/students/peugeot
```

### Récupérer par marque + modèle
```
GET http://127.0.0.1:5000/students/bmw/serie%201%20f20%205%20portes
GET http://127.0.0.1:5000/students/renault/clio%205
```

### Récupérer par marque + modèle + année
```
GET http://127.0.0.1:5000/students/bmw/serie%201%20f20%205%20portes/2011
```

### Récupérer configuration spécifique
```
GET http://127.0.0.1:5000/students/bmw/serie%201%20f20%205%20portes/2011/(f20)%20116d%20116%20business%205p
```

---

## ✅ Tester avec PowerShell

```powershell
# Test endpoint racine
Invoke-WebRequest http://127.0.0.1:5000/ -UseBasicParsing | Select-Object -ExpandProperty Content

# Test BMW
Invoke-WebRequest http://127.0.0.1:5000/students/bmw -UseBasicParsing | Select-Object -ExpandProperty Content | ConvertFrom-Json | Select-Object -First 3
```

---

## ❌ Erreurs Courantes

### "address already in use"
```powershell
# Tuer les processus Node
Get-Process node | Stop-Process -Force
```

### "Cannot find module"
```powershell
# Réinstaller les dépendances
npm install
```

### TypeScript not found
```powershell
# Utiliser le chemin complet
node node_modules/typescript/bin/tsc
```

---

## 📊 Structure de Réponse

```json
[
  {
    "index": "0",
    "Marque": "bmw",
    "Modèle": "serie 1 f20 5 portes",
    "Année": "2011",
    "Config": "(f20) 116d 116 business 5p"
  },
  {
    "index": "1",
    "Marque": "bmw",
    "Modèle": "serie 1 f20 5 portes",
    "Année": "2011",
    "Config": "(f20) 116i 136 lounge 5p"
  }
]
```

---

## 🔧 Configuration

- **Port:** 5000
- **Host:** 127.0.0.1
- **Framework:** Express.js
- **Langage:** TypeScript → JavaScript

**Modifiez `src/index.ts` pour changer le port!**

---

**Développé avec ❤️ en TypeScript**
