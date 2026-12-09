-- v1.6 : regroupements de pseudos faits par le staff avec /fusion
CREATE TABLE IF NOT EXISTS bluesky_aliases (name TEXT PRIMARY KEY, target TEXT NOT NULL, author TEXT, time TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(), data JSONB);
