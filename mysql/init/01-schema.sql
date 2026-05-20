CREATE TABLE IF NOT EXISTS predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    latitud FLOAT NOT NULL,
    longitud FLOAT NOT NULL,
    bulk_density_used FLOAT NULL,
    predicted_soc FLOAT NOT NULL,
    soc_level VARCHAR(10) NOT NULL,
    error_estimado FLOAT NULL,
    country VARCHAR(100) NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_latitud (latitud),
    INDEX idx_longitud (longitud)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS dataset_points (
    id INT AUTO_INCREMENT PRIMARY KEY,
    wosis_id INT NULL,
    country VARCHAR(100) NOT NULL,
    latitud FLOAT NOT NULL,
    longitud FLOAT NOT NULL,
    soil_organic_carbon FLOAT NULL,
    bulk_density FLOAT NULL,
    coarse_fragments FLOAT NULL,
    soc_stocks FLOAT NULL,
    socs_mean_error FLOAT NULL,
    INDEX idx_country (country),
    INDEX idx_latitud (latitud),
    INDEX idx_longitud (longitud)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS consultas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    latitud FLOAT NOT NULL,
    longitud FLOAT NOT NULL,
    ip_address VARCHAR(45) NULL,
    user_agent VARCHAR(255) NULL,
    requested_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
