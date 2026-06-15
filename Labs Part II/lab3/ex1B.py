import math
from pyproj import Transformer

def dms_to_dd(degrees, minutes, seconds):
    """Converte Gradi, Minuti e Secondi in Gradi Decimali."""
    return degrees + (minutes / 60.0) + (seconds / 3600.0)

def main():
    #Coordinate DMS fornite
    # Politecnico Corso Duca
    lat1_dd = dms_to_dd(45, 3, 45.05)
    lon1_dd = dms_to_dd(7, 39, 43.84)
    
    # Valentino
    lat2_dd = dms_to_dd(45, 3, 15.52)
    lon2_dd = dms_to_dd(7, 41, 9.02)
    
    # 2. TRASFORMAZIONE IN UTM (E, N) -
    # Definiamo il trasformatore da WGS84 (EPSG:4326) a UTM Fuso 32N (EPSG:32632)
    transformer = Transformer.from_crs("epsg:4326", "epsg:32632")
    
    # In pyproj, l'ordine standard(lat, lon)
    e1, n1 = transformer.transform(lat1_dd, lon1_dd)
    e2, n2 = transformer.transform(lat2_dd, lon2_dd)
    
    print(f" COORDINATE UTM (Fuso 32N)")
    print(f"Politecnico (Duca): E = {e1:.3f} m, N = {n1:.3f} m")
    print(f"Valentino:          E = {e2:.3f} m, N = {n2:.3f} m")
    
    # DISTANZA CARTOGRAFICA (Euclidea) -
    dist_cartografica = math.sqrt((e2 - e1)**2 + (n2 - n1)**2)
    print(f"\nDistanza Cartografica (Dc): {dist_cartografica:.4f} m")
    
    # CALCOLO MODULO DI DEFORMAZIONE (m) -
    # Parametri per Torino
    lat_media_rad = math.radians((lat1_dd + lat2_dd) / 2)
    lon_media_deg = (lon1_dd + lon2_dd) / 2
    lon_mc_deg = 9.0  # Meridiano Centrale Fuso 32 -
    
    # lambda_prime in radianti (distanza dal meridiano centrale)
    lambda_prime_rad = math.radians(lon_media_deg - lon_mc_deg)
    
    # Formula dalla Slide 2: m = 0.9996 * (1 + (lambda'^2 / 2) * cos^2(phi))
    m = 0.9996 * (1 + (lambda_prime_rad**2 / 2) * (math.cos(lat_media_rad)**2))
    print(f"Modulo di deformazione (m) calcolato: {m:.7f}")
    
    # DISTANZA REALE (Dr) -
    dist_reale = dist_cartografica / m
    print(f"Distanza Reale (Dr): {dist_reale:.4f} m")
    
    # CONFRONTO -
    differenza = dist_reale - dist_cartografica
    print(f"\nDifferenza (Dr - Dc): {differenza:.4f} m ({differenza*100:.1f} cm)")

if __name__ == "__main__":
    main()