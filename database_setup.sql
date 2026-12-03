USE network_monitoring;


CREATE TABLE devices(
    id INT AUTO_INCREMENT PRIMARY KEY,
    device_name VARCHAR(100) NOT NULL,
    ip_address VARCHAR(45 ) NOT NULL
);