INSERT INTO expenses (name, amount, spent_at) VALUES ('', 3.00, now());                -- empty name
INSERT INTO expenses (name, amount, spent_at) VALUES (repeat('a', 31), 3.00, now());   -- name too long
INSERT INTO expenses (name, amount, spent_at) VALUES ('Refund?', -3.60, now());        -- negative
INSERT INTO expenses (name, amount, spent_at) VALUES ('Free', 0, now());               -- zero
INSERT INTO expenses (name, amount) VALUES ('No time', 3.00);                          -- missing spent_at
INSERT INTO expenses (name, amount, spent_at, payment_method)
    VALUES ('Coin', 3.00, now(), 'crypto');                                            -- bad payment method
INSERT INTO expenses (id, name, amount, spent_at) VALUES (100, 'Hack', 3.00, now());   -- typed-in id
INSERT INTO expenses (name, amount, spent_at) VALUES ('Yacht', 100000000, now());      -- too big for NUMERIC(10,2)
INSERT INTO expenses (name, amount, spent_at) VALUES ('Weird', 3.605, now()) RETURNING amount;