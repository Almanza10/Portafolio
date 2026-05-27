-- =========================
-- CREAR BASE DE DATOS
-- =========================
CREATE DATABASE IF NOT EXISTS gestion_pedidos;
USE gestion_pedidos;

-- =========================
-- TABLA CLIENTES
-- =========================
CREATE TABLE clientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    telefono VARCHAR(20),
    direccion VARCHAR(150)
);

-- =========================
-- TABLA PRODUCTOS
-- =========================
CREATE TABLE productos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio DECIMAL(10,2) NOT NULL,
    stock INT NOT NULL
);

-- =========================
-- TABLA PEDIDOS
-- =========================
CREATE TABLE pedidos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT,
    fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
    total DECIMAL(10,2),
    FOREIGN KEY (cliente_id) REFERENCES clientes(id)
);

-- =========================
-- TABLA DETALLE PEDIDOS
-- =========================
CREATE TABLE detalle_pedidos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    pedido_id INT,
    producto_id INT,
    cantidad INT NOT NULL,
    subtotal DECIMAL(10,2),
    FOREIGN KEY (pedido_id) REFERENCES pedidos(id) ON DELETE CASCADE,
    FOREIGN KEY (producto_id) REFERENCES productos(id)
);

-- =========================
-- TABLA FACTURAS
-- =========================
CREATE TABLE facturas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    pedido_id INT UNIQUE,
    fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
    total DECIMAL(10,2),
    FOREIGN KEY (pedido_id) REFERENCES pedidos(id)
);

-- =========================
-- DATOS DE PRUEBA
-- =========================
INSERT INTO clientes (nombre, telefono, direccion) VALUES
('Juan Pérez', '3001234567', 'Calle 10 #5-20, Bogotá'),
('María López', '3109876543', 'Carrera 7 #45-12, Bogotá'),
('Carlos Gómez', '3205551234', 'Avenida 68 #30-15, Bogotá');

INSERT INTO productos (nombre, precio, stock) VALUES
('Cuaderno universitario', 4500.00, 50),
('Lapicero azul', 1200.00, 100),
('Resaltador amarillo', 2800.00, 75),
('Calculadora científica', 35000.00, 20),
('Carpeta plástica', 3500.00, 40);
