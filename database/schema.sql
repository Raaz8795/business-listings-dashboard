CREATE DATABASE IF NOT EXISTS business_listings
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE business_listings;

CREATE TABLE IF NOT EXISTS listing_master (
  id INT AUTO_INCREMENT PRIMARY KEY,
  business_name VARCHAR(255) NOT NULL,
  category VARCHAR(120) NOT NULL,
  city VARCHAR(120) NOT NULL,
  address VARCHAR(500) NOT NULL,
  phone VARCHAR(40) NULL,
  source VARCHAR(100) NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  UNIQUE KEY uq_listing_identity (business_name, city, address),
  INDEX idx_city (city),
  INDEX idx_category (category),
  INDEX idx_source (source)
);
