CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT NOT NULL CHECK (length(name) BETWEEN 1 AND 29),
    amount NUMERIC(10, 2) NOT NULL CHECK (amount > 0),
    spent_at TIMESTAMPTZ NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    payment_method TEXT NOT NULL DEFAULT 'bank' 
    CHECK (payment_method IN ('cash', 'bank')),
    notes TEXT CHECK (length(notes) < 300)
);




