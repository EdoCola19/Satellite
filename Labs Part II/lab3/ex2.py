import math

def decimal_to_dms(decimal_deg):
    """Converte gradi decimali in Gradi, Minuti e Secondi per il report."""
    d = int(decimal_deg)
    m = int((decimal_deg - d) * 60)
    s = (decimal_deg - d - m/60) * 3600
    return d, m, s

def hirvonen_direct(lat_deg, lat_min, lat_sec, lon_deg, lon_min, lon_sec, lon_mc_deg):
    # 1. Costanti WGS84
    a = 6378137.0
    f = 1 / 298.257223563
    e2 = 2*f - f**2
    e4 = e2**2
    e6 = e2**3
    
    # 2. Conversione in radianti
    phi = math.radians(lat_deg + lat_min/60 + lat_sec/3600)
    lam = math.radians(lon_deg + lon_min/60 + lon_sec/3600)
    lam_mc = math.radians(lon_mc_deg)
    lam_prime = lam - lam_mc
    
    # 3. Calcolo coefficienti Ai (Slide 6)
    A1 = 1 - (1/4)*e2 - (3/64)*e4 - (5/256)*e6 # Approssimazione slide
    A2 = (3/8)*(e2 + (e2**2)/4 + (15/128)*e6)
    A3 = (15/256)*(e4 + (3/4)*e6)
    A4 = (35/3072)*e6
    
    # 4. Calcolo xi e parametri ausiliari (Slide 5)
    xi = math.atan(math.tan(phi) / math.cos(lam_prime))
    
    # Raggio di curvatura polare c
    c = a / math.sqrt(1 - e2)
    
    # V2 (grandezza ausiliaria)
    v2 = 1 + (e2/(1-e2)) * math.cos(phi)**2
    
    # 5. Calcolo x e y
    y_term = a * (A1*xi - A2*math.sin(2*xi) + A3*math.sin(4*xi) - A4*math.sin(6*xi))
    
    # Formula x semplificata Hirvonen (Slide 5)
    x_term = c * math.asinh(math.cos(xi) * math.tan(lam_prime) / math.sqrt(v2))
    
    # 6. Coordinate Cartografiche UTM (mc = 0.9996)
    mc = 0.9996
    East = x_term * mc + 500000
    North = y_term * mc
    
    return East, North

def hirvonen_inverse(east, north, lon_mc_deg):
    # 1. Costanti WGS84 (Slide 6)
    a = 6378137.0
    f = 1 / 298.257223563
    e2 = 2*f - f**2
    e4 = e2**2
    e6 = e2**3
    mc = 0.9996  # Modulo di contrazione UTM
    
    # Raggio di curvatura polare c
    c = a / math.sqrt(1 - e2)
    
    # 2. Rimozione mc e False Easting
    x = (east - 500000) / mc
    y = north / mc
    
    # 3. Calcolo coefficienti Ai (Slide 6)
    A1 = 1 - (1/4)*e2 - (3/64)*e4 - (5/256)*e6
    A2 = (3/8)*(e2 + (e2**2)/4 + (15/128)*e6)
    A3 = (15/256)*(e4 + (3/4)*e6)
    A4 = (35/3072)*e6
    
    # 4. Calcolo iterativo di xi (Inverso della serie di y)
    xi = y / (a * A1)  # Valore iniziale approssimato
    for _ in range(10):
        xi = (y/a + A2*math.sin(2*xi) - A3*math.sin(4*xi) + A4*math.sin(6*xi)) / A1
    
    # 5. Calcolo della Longitudine (lam_prime)
    # v2 ausiliario (calcolato su xi come prima approssimazione)
    v2_xi = 1 + (e2/(1-e2)) * math.cos(xi)**2
    
    # Inversione della formula x = c * asinh(...)
    term_sinh = math.sinh(x / c)
    lam_prime = math.atan((term_sinh * math.sqrt(v2_xi)) / math.cos(xi))
    
    # 6. Calcolo della Latitudine (phi)
    phi_rad = math.atan(math.tan(xi) * math.cos(lam_prime))
    
    # 7. Risultati finali in gradi
    lat_final = math.degrees(phi_rad)
    lon_final = math.degrees(lam_prime) + lon_mc_deg
    
    return lat_final, lon_final

# Test per P1 e P2
p1_e, p1_n = hirvonen_direct(45, 3, 45.717, 7, 47, 26.292, 9)
p2_e, p2_n = hirvonen_direct(38, 32, 34.649, 16, 50, 6.493, 15)

print(f"P1 (UTM 32N): E={p1_e:.3f}, N={p1_n:.3f}")
print(f"P2 (UTM 33N): E={p2_e:.3f}, N={p2_n:.3f}")

east_p = 470139.66
north_p = 5031468.37
lon_mc = 9.0  # Fuso 32

lat_p, lon_p = hirvonen_inverse(east_p, north_p, lon_mc)

print("-" * 50)
print("RISULTATI ESERCIZIO 3 (INVERSO)")
print("-" * 50)
lat_d, lat_m, lat_s = decimal_to_dms(lat_p)
lon_d, lon_m, lon_s = decimal_to_dms(lon_p)

print(f"Latitudine:  {lat_d}° {lat_m}' {lat_s:.4f}'' N")
print(f"Longitudine: {lon_d}° {lon_m}' {lon_s:.4f}'' E")
print("-" * 50)