-- Sample data: a few realistic spends, all times in SG (+08:00)
INSERT INTO expenses (name, amount, spent_at, payment_method, notes) VALUES
    ('PGP lunch',        3.60, '2026-12-10 12:30:00+08:00', 'cash', NULL),
    ('Grab to Clementi', 12.00, '2026-12-10 18:05:00+08:00', 'bank', 'raining'),
    ('Kopi',             1.40, '2026-12-11 08:10:00+08:00', 'cash', NULL),
    ('Gym day pass',     5.00, '2026-12-12 09:00:00+08:00', 'bank', NULL),
    ('Textbook',        45.90, '2026-11-28 15:20:00+08:00', 'bank', 'CS2106');
