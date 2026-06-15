import numpy as np

def solve_helmert(data_file):
    # Caricamento dati ignorando i commenti con %
    data = np.loadtxt(data_file, comments='%')
    coords_A = data[:, 0:3]
    coords_B = data[:, 3:6]
    n_points = len(coords_A)

    # Istruzioni Prof. Piras: normalizzazione
    scale_factor = 1e6
    A_norm = coords_A / scale_factor
    B_norm = coords_B / scale_factor
    L = (B_norm - A_norm).flatten()

    # Costruzione Matrice di Design A
    mat_A = np.zeros((3 * n_points, 7))
    for i in range(n_points):
        XA, YA, ZA = A_norm[i]
        mat_A[3*i]     = [1, 0, 0, XA,  0, -ZA,  YA]
        mat_A[3*i + 1] = [0, 1, 0, YA,  ZA,  0, -XA]
        mat_A[3*i + 2] = [0, 0, 1, ZA, -YA,  XA,   0]

    # Risoluzione Minimi Quadrati
    ATA = mat_A.T @ mat_A
    ATL = mat_A.T @ L
    x = np.linalg.solve(ATA, ATL)

    # Denormalizzazione dei parametri
    translations = x[0:3] * scale_factor
    scale_delta = x[3]
    rotations_rad = x[4:7]
    
    # Calcolo Residui individuali v = Ax - L 
    # Li riportiamo subito in metri moltiplicando per 1e6
    v_flat = (mat_A @ x - L) * scale_factor
    v_matrix = v_flat.reshape(n_points, 3)

    return translations, scale_delta, rotations_rad, v_matrix

if __name__ == "__main__":
    cities = ["ALES", "ASTI", "BIEL", "CAST", "CUNE", "GRAV", 
              "MOND", "NOVA", "PAVI", "SAVI", "TORI", "VERC"]
    
    try:
        t, s, r, v_mat = solve_helmert('lab2/points_helmert.txt')
        
        # Stampa Parametri Globali
        print("="*60)
        print("   PARAMETRI DI TRASFORMAZIONE DI HELMERT (7 PARAMETRI)")
        print("="*60)
        print(f"Traslazioni [m]: TX={t[0]:.4f}, TY={t[1]:.4f}, TZ={t[2]:.4f}")
        print(f"Scala [ppm]:      {s*1e6:.4f}")
        r_arcsec = r * (180/np.pi) * 3600
        print(f"Rotazioni [sec]:  RX={r_arcsec[0]:.4f}, RY={r_arcsec[1]:.4f}, RZ={r_arcsec[2]:.4f}")
        
        #  Stampa Tabella Residui
        print("\n" + "="*75)
        print(f"{'CITTÀ':<10} | {'Vx [m]':>12} | {'Vy [m]':>12} | {'Vz [m]':>12} | {'V_tot [mm]':>12}")
        print("-" * 75)
        
        for i, city in enumerate(cities):
            vx, vy, vz = v_mat[i]
            v_tot_mm = np.sqrt(vx**2 + vy**2 + vz**2) * 1000 # conversione in mm per dettaglio
            print(f"{city:<10} | {vx:>12.4f} | {vy:>12.4f} | {vz:>12.4f} | {v_tot_mm:>12.1f}")
        
        print("-" * 75)
        rms = np.sqrt(np.mean(v_mat**2))
        print(f"ERRORE MEDIO QUADRATICO (RMS) GLOBALE: {rms:.4f} metri")
        print("="*75)

    except Exception as e:
        print(f"Errore: {e}")