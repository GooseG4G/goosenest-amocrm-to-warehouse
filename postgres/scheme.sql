CREATE TYPE task_status AS ENUM (
    'pending',
    'running',
    'success',
    'failure'
);

CREATE TABLE amocrm_lead_upsert_events (
    lead_id BIGINT PRIMARY KEY,
    revision BIGINT NOT NULL DEFAULT 1,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE amocrm_lead_link_tasks (
    lead_id BIGINT PRIMARY KEY
        REFERENCES amocrm_lead_upsert_events (lead_id) ON DELETE CASCADE,
    status task_status NOT NULL DEFAULT 'pending',
    revision BIGINT NOT NULL,
    error TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX amocrm_lead_upsert_events_updated_at_idx
    ON amocrm_lead_upsert_events (updated_at);

CREATE INDEX amocrm_lead_link_tasks_status_updated_at_idx
    ON amocrm_lead_link_tasks (status, updated_at);
