import numpy as np
import matplotlib.pyplot as plt

def calcola_modulo_deformazione():
    # Parametri di input 
    m0 = 0.9996  # Coefficiente di contrazione del meridiano centrale
    latitudini_deg = [30, 37, 45, 60]
    
    # Range di longitudine da 0° a 3° con risoluzione 0.5°
    lambda_prime_deg = np.arange(0, 3.5, 0.5)
    
    # Conversione lambda_prime in radianti per la formula
    lambda_prime_rad = np.radians(lambda_prime_deg)
    
    plt.figure(figsize=(10, 6))
    
    # Calcolo e Plotting per ogni caso
    for phi_deg in latitudini_deg:
        phi_rad = np.radians(phi_deg)
        
        # Formula: m = m0 * (1 + (lambda'^2 / 2) * cos^2(phi))
        m = m0 * (1 + (lambda_prime_rad**2 / 2) * (np.cos(phi_rad)**2))
        
        # Plot dei risultati
        plt.plot(lambda_prime_deg, m, marker='o', label=f'Latitudine {phi_deg}°')
        
        # Stampa dei valori in console per il report
        print(f"\nCaso Latitudine {phi_deg}°:")
        for lp, mv in zip(lambda_prime_deg, m):
            print(f"  lambda' = {lp}° -> m = {mv:.7f}")

    #Formattazione del grafico
    plt.title("Modulo di deformazione lineare (UTM) - Ex 1 Lab 3")
    plt.xlabel("Distanza dal meridiano centrale lambda' [gradi]")
    plt.ylabel("Modulo di deformazione m")
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.show()

if __name__ == "__main__":
    calcola_modulo_deformazione()