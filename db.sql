create database life_predictor;
USE life_predictor;

CREATE TABLE IF NOT EXISTS users (
  user_id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100),
  age INT,
  gender VARCHAR(10),
  email VARCHAR(120) UNIQUE,
  password VARCHAR(200),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS health_records (
  record_id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NULL,
  age INT,
  bmi FLOAT,
  smoking INT,
  exercise FLOAT,
  alcohol INT,
  chronic INT,
  predicted_years FLOAT,
  predicted_death_date DATE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(user_id)
);
