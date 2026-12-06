CREATE TABLE IF NOT EXISTS requisitions (
    req_id     TEXT PRIMARY KEY,
    title      TEXT NOT NULL,
    department TEXT NOT NULL,
    recruiter  TEXT NOT NULL,
    opened_on  TEXT NOT NULL,          -- ISO date: 'YYYY-MM-DD'
    status     TEXT NOT NULL,          -- 'open', 'filled', 'cancelled'
    stage      TEXT,
    sla_days   INTEGER NOT NULL DEFAULT 45
);