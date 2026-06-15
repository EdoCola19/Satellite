import math

def ecef_to_geodetic_iterative(X, Y, Z, a, f):
    """
    Implementazione rigorosa della procedura iterativa.
    """
    # Calcolo eccentricità al quadrato
    e2 = 2*f - f**2
    
    # Step 1
    # Longitudine
    lon_rad = math.atan2(Y, X)
    
    # Raggio nel piano equatoriale
    r = math.sqrt(X**2 + Y**2)
    
    # Latitudine approssimata iniziale
    phi_rad = math.atan2(Z, r)
    h = 0.0 # Valore iniziale di quota
    
    # Parametri di controllo per la condizione di stop
    tol = 1e-8
    converged = False
    iterations = 0
    
    while not converged:
        iterations += 1
        phi_old = phi_rad
        h_old = h
        
        W = math.sqrt(1 - e2 * math.sin(phi_rad)**2)
        N = a / W # Gran Normale
        

        # Calcolo quota h
        h = (X / (math.cos(phi_rad) * math.cos(lon_rad))) - N
        
        # Calcolo nuova latitudine phi
        # phi = arctg( Z / (r * (1 - (e2*N)/(N+h))) )
        denom = r * (1 - (e2 * N) / (N + h))
        phi_rad = math.atan2(Z, denom)
        
        # CONDIZIONE DI STOP 
        diff_h = abs(h - h_old)
        diff_phi = abs(phi_rad - phi_old)
        
        if diff_h < tol and diff_phi < tol:
            converged = True
            
    return math.degrees(phi_rad), math.degrees(lon_rad), h, iterations

def main():
    # Parametri Ellissoidi 
    # WGS84: a=6378137.0, f=1/298.257223563
    # HAYFORD: a=6378388.0, f=1/297.0
    ELLIPSOIDS = {
        'WGS84':   {'a': 6378137.0, 'f': 1/298.257223563},
        'HAYFORD': {'a': 6378388.0, 'f': 1/297.0}
    }
    
    input_filename = 'lab2/values2.txt'#ricordati di controllare il path, questo era con il solo folder del lab2
    
    print(f"{'ID':<4} {'Modello':<10} {'Latitudine [deg]':<18} {'Longitudine [deg]':<18} {'Quota h [m]':<12} {'Iter'}")
    
    try:
        with open(input_filename, 'r') as file:
            # Salta l'intestazione
            file.readline()
            
            for line in file:
                line = line.strip()
                if not line: continue
                
                # Split dei dati (Punto;X;Y;Z)
                parts = line.split(';')
                X_val = float(parts[0])
                Y_val = float(parts[1])
                Z_val = float(parts[2])
                
                # Calcola per ogni ellissoide richiesto
                for name, par in ELLIPSOIDS.items():
                    lat, lon, h, n_iter = ecef_to_geodetic_iterative(X_val, Y_val, Z_val, par['a'], par['f'])
                    print(f"{name:<10} {lat:>18.12f} {lon:>18.12f} {h:>12.3f} {n_iter:>4}")
                print("-" * 88)
                
    except FileNotFoundError:
        print(f"Errore: il file '{input_filename}' non è stato trovato.")

if __name__ == '__main__':
    main()