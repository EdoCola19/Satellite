import math

def geodetic_to_ecef(phi_deg, lam_deg, h, a, e2):
    """Trasforma coordinate geografiche in cartesiane ECEF."""
    phi = math.radians(phi_deg)
    lam = math.radians(lam_deg)
    W = math.sqrt(1 - e2 * math.sin(phi)**2)
    N = a / W
    
    X = (N + h) * math.cos(phi) * math.cos(lam)
    Y = (N + h) * math.cos(phi) * math.sin(lam)
    Z = (N * (1 - e2) + h) * math.sin(phi)      
    return X, Y, Z

def calculate_distance(p1, p2):
    """Calcola la distanza euclidea tra due punti 3D."""
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p1, p2)))

if __name__ == '__main__':
    # Definiamo gli ellissoidi richiesti 
    ELLIPSOIDS = {
        'WGS84':   {'a': 6378137.0, 'e2': 0.00669437999014},
        'HAYFORD': {'a': 6378388.0, 'e2': 0.0067226700}
    }

    # Definiamo i punti del laboratorio (lat, lon, h) - questi sono i valori di input che ci servono per il calcolo
    # Nota: lat e lon sono in gradi decimali, h in metri
    # Inseriamo anche il caso h + 2000
    input_points = [
        {'id': 'Punto 1', 'lat': 44.75028869, 'lon': 7.40811204, 'h': 322.490},
        {'id': 'Punto 2', 'lat': 44.78636251, 'lon': 7.507372053, 'h': 305.736},
        {'id': 'Punto 1 (h+2000)', 'lat': 44.75028869, 'lon': 7.40811204, 'h': 2322.490}
    ]

    # Ciclo di calcolo e stampa automatizzata
    for pt in input_points:
        print(f"\n--- {pt['id']} ---")
        results = {}
        
        for name, par in ELLIPSOIDS.items():
            xyz = geodetic_to_ecef(pt['lat'], pt['lon'], pt['h'], par['a'], par['e2'])
            results[name] = xyz
            print(f"{name:<8}: X={xyz[0]:>12.3f}, Y={xyz[1]:>12.3f}, Z={xyz[2]:>12.3f}")
        
        # Calcolo automatico della differenza spaziale 
        dist = calculate_distance(results['WGS84'], results['HAYFORD'])
        print(f"Differenza tra modelli: {dist:.3f} metri")
