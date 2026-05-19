INSERT INTO pd_clientes 
(tipo_documento, num_documento, nombre, telefono, correo)
VALUES 
('CC', '100000001', 'Andres Salazar', '3001112233', 'andres.salazar@gmail.com');

INSERT INTO pd_clientes 
(tipo_documento, num_documento, nombre, telefono, correo)
VALUES 
('CC', '100000002', 'Juliana Cardenas', '3002223344', 'juliana.cardenas@gmail.com');

INSERT INTO pd_clientes 
(tipo_documento, num_documento, nombre, telefono, correo)
VALUES 
('CC', '100000003', 'Sebastian Molina', '3003334455', 'sebastian.molina@gmail.com');

INSERT INTO pd_clientes 
(tipo_documento, num_documento, nombre, telefono, correo)
VALUES 
('CE', '200000004', 'Valeria Ocampo', '3004445566', 'valeria.ocampo@gmail.com');

INSERT INTO pd_clientes 
(tipo_documento, num_documento, nombre, telefono, correo, estado)
VALUES 
('CC', '100000005', 'Mateo Rios', '3005556677', 'mateo.rios@gmail.com', 'INACTIVO');

COMMIT;

SELECT *
FROM pd_clientes;

INSERT INTO pd_canchas 
(nombre_cancha, tipo_cancha, precio_hora)
VALUES 
('Cancha 1', 'INTERIOR', 80000);

INSERT INTO pd_canchas 
(nombre_cancha, tipo_cancha, precio_hora)
VALUES 
('Cancha 2', 'EXTERIOR', 70000);

INSERT INTO pd_canchas 
(nombre_cancha, tipo_cancha, precio_hora)
VALUES 
('Cancha 3', 'INTERIOR', 85000);

INSERT INTO pd_canchas 
(nombre_cancha, tipo_cancha, precio_hora)
VALUES 
('Cancha 4', 'EXTERIOR', 65000);

INSERT INTO pd_canchas 
(nombre_cancha, tipo_cancha, precio_hora, estado)
VALUES 
('Cancha 5', 'INTERIOR', 90000, 'MANTENIMIENTO');

COMMIT;

SELECT *
FROM pd_canchas;

INSERT INTO pd_entrenadores 
(nombre, telefono, correo, nivel, tarifa_hora)
VALUES 
('Carlos Ramirez', '3011112233', 'carlos.ramirez@padelclub.com', 'AVANZADO', 60000);

INSERT INTO pd_entrenadores 
(nombre, telefono, correo, nivel, tarifa_hora)
VALUES 
('Laura Gomez', '3012223344', 'laura.gomez@padelclub.com', 'INTERMEDIO', 50000);

INSERT INTO pd_entrenadores 
(nombre, telefono, correo, nivel, tarifa_hora)
VALUES 
('Miguel Torres', '3013334455', 'miguel.torres@padelclub.com', 'BASICO', 40000);

INSERT INTO pd_entrenadores 
(nombre, telefono, correo, nivel, tarifa_hora)
VALUES 
('Natalia Mejia', '3014445566', 'natalia.mejia@padelclub.com', 'AVANZADO', 65000);

INSERT INTO pd_entrenadores 
(nombre, telefono, correo, nivel, tarifa_hora, estado)
VALUES 
('Daniel Restrepo', '3015556677', 'daniel.restrepo@padelclub.com', 'INTERMEDIO', 48000, 'INACTIVO');

COMMIT;

SELECT *
FROM pd_entrenadores;

INSERT INTO pd_reservas 
(cliente_id, cancha_id, entrenador_id, fecha_inicio, fecha_fin, valor_total, estado)
VALUES 
(1, 1, 1, TIMESTAMP '2026-05-20 08:00:00', TIMESTAMP '2026-05-20 09:00:00', 140000, 'ACTIVA');

INSERT INTO pd_reservas 
(cliente_id, cancha_id, entrenador_id, fecha_inicio, fecha_fin, valor_total, estado)
VALUES 
(2, 2, NULL, TIMESTAMP '2026-05-20 09:00:00', TIMESTAMP '2026-05-20 10:00:00', 70000, 'ACTIVA');

INSERT INTO pd_reservas 
(cliente_id, cancha_id, entrenador_id, fecha_inicio, fecha_fin, valor_total, estado)
VALUES 
(3, 3, 2, TIMESTAMP '2026-05-21 18:00:00', TIMESTAMP '2026-05-21 19:00:00', 135000, 'ACTIVA');

INSERT INTO pd_reservas 
(cliente_id, cancha_id, entrenador_id, fecha_inicio, fecha_fin, valor_total, estado)
VALUES 
(4, 4, NULL, TIMESTAMP '2026-05-22 20:00:00', TIMESTAMP '2026-05-22 21:00:00', 65000, 'CANCELADA');

INSERT INTO pd_reservas 
(cliente_id, cancha_id, entrenador_id, fecha_inicio, fecha_fin, valor_total, estado)
VALUES 
(1, 2, 3, TIMESTAMP '2026-05-23 07:00:00', TIMESTAMP '2026-05-23 08:00:00', 110000, 'FINALIZADA');

COMMIT;

SELECT *
FROM pd_reservas;

INSERT INTO pd_pagos 
(reserva_id, metodo_pago, monto_pago, estado_pago)
VALUES 
(1, 'TARJETA', 140000, 'PAGADO');

INSERT INTO pd_pagos 
(reserva_id, metodo_pago, monto_pago, estado_pago)
VALUES 
(2, 'EFECTIVO', 0, 'PENDIENTE');

INSERT INTO pd_pagos 
(reserva_id, metodo_pago, monto_pago, estado_pago)
VALUES 
(3, 'TRANSFERENCIA', 135000, 'PAGADO');

INSERT INTO pd_pagos 
(reserva_id, metodo_pago, monto_pago, estado_pago)
VALUES 
(4, 'TARJETA', 65000, 'REEMBOLSADO');

INSERT INTO pd_pagos 
(reserva_id, metodo_pago, monto_pago, estado_pago)
VALUES 
(5, 'EFECTIVO', 110000, 'PAGADO');

COMMIT;

SELECT *
FROM pd_pagos;

INSERT INTO pd_mantenimientos 
(cancha_id, fecha_inicio, fecha_fin, descripcion, costo, estado)
VALUES 
(5, TIMESTAMP '2026-05-19 07:00:00', TIMESTAMP '2026-05-19 12:00:00', 'Cambio de vidrio lateral', 350000, 'FINALIZADO');

INSERT INTO pd_mantenimientos 
(cancha_id, fecha_inicio, fecha_fin, descripcion, costo, estado)
VALUES 
(1, TIMESTAMP '2026-05-24 06:00:00', TIMESTAMP '2026-05-24 08:00:00', 'Limpieza profunda del cesped sintetico', 120000, 'PROGRAMADO');

INSERT INTO pd_mantenimientos 
(cancha_id, fecha_inicio, fecha_fin, descripcion, costo, estado)
VALUES 
(2, TIMESTAMP '2026-05-25 06:00:00', TIMESTAMP '2026-05-25 07:30:00', 'Revision de iluminacion', 90000, 'PROGRAMADO');

INSERT INTO pd_mantenimientos 
(cancha_id, fecha_inicio, fecha_fin, descripcion, costo, estado)
VALUES 
(3, TIMESTAMP '2026-05-26 10:00:00', NULL, 'Mantenimiento de malla perimetral', 180000, 'EN_PROCESO');

INSERT INTO pd_mantenimientos 
(cancha_id, fecha_inicio, fecha_fin, descripcion, costo, estado)
VALUES 
(4, TIMESTAMP '2026-05-27 06:00:00', TIMESTAMP '2026-05-27 09:00:00', 'Pintura de lineas y limpieza general', 150000, 'PROGRAMADO');

COMMIT;

SELECT *
FROM pd_mantenimientos;