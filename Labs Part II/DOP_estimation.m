% Laboratorio ICT4SS - Esercizio 3: Stima del DOP
% Studente: Edoardo Colaneri

clear all; clc;


% Coordinate stazione: 43° 3' 48" N, 7° 28' 41" E, h=0
lat_deg = 43 + 3/60 + 48/3600; 
lon_deg = 7 + 28/60 + 41/3600; 
h = 0;

% Conversione in radianti
phi = deg2rad(lat_deg);
lam = deg2rad(lon_deg);

% Caricamento satelliti dal file esterno
data = load('pos_sat.txt');
sat_ID = data(:,1);
X_sat = data(:,2);
Y_sat = data(:,3);
Z_sat = data(:,4);
n_sat = length(sat_ID);

%% 2. Coordinate ECEF Ricevitore
% Parametri WGS84
a = 6378137.0;
f = 1/298.257223563;
e2 = 2*f - f^2; 

W = sqrt(1 - e2 * (sin(phi))^2);
Xi = (a / W) * cos(phi) * cos(lam);
Yi = (a / W) * cos(phi) * sin(lam);
Zi = (a * (1-e2) / W) * sin(phi);

%% 3. Costruzione Matrice di Design D
D = zeros(n_sat, 4);

for j = 1:n_sat
    % Distanza geometrica stazione-satellite rho
    rho = sqrt((X_sat(j)-Xi)^2 + (Y_sat(j)-Yi)^2 + (Z_sat(j)-Zi)^2);
    
    % Coseni direttori 
    D(j, 1) = (X_sat(j) - Xi) / rho;
    D(j, 2) = (Y_sat(j) - Yi) / rho;
    D(j, 3) = (Z_sat(j) - Zi) / rho;
    D(j, 4) = -1; % Termine errore di clock 
end

%% 4. Calcolo Matrici di Cofattore Qxx e Quu
Qxx = inv(D' * D); % Matrice globale 

% Matrice di rotazione R (da ECEF a Locale ENU) 
R = [ -sin(lam),           cos(lam),          0;
     -sin(phi)*cos(lam), -sin(phi)*sin(lam), cos(phi);
      cos(phi)*cos(lam),  cos(phi)*sin(lam), sin(phi) ];

% Estrazione sub-matrice 3x3 (X,Y,Z) e rotazione in locale
Qxx_star = Qxx(1:3, 1:3);
Quu_star = R * Qxx_star * R'; 

%% 5. Stima dei Valori DOP 
XDOP = sqrt(Quu_star(1,1)); % Est
YDOP = sqrt(Quu_star(2,2)); % Nord 
VDOP = sqrt(Quu_star(3,3)); % Verticale
TDOP = sqrt(Qxx(4,4));      % Tempo

HDOP = sqrt(XDOP^2 + YDOP^2); % Orizzontale
PDOP = sqrt(XDOP^2 + YDOP^2 + VDOP^2); % Posizione 3D
GDOP = sqrt(PDOP^2 + TDOP^2); % Totale 

%% 6. Output Risultati
fprintf(' Risultati Esercizio 3\n');
fprintf('GDOP: %.3f\n', GDOP);
fprintf('PDOP: %.3f\n', PDOP);
fprintf('HDOP: %.3f\n', HDOP);
fprintf('VDOP: %.3f\n', VDOP);
fprintf('TDOP: %.3f\n', TDOP);