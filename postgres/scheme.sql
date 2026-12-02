CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TYPE task_status AS ENUM (
    'pending',
    'running',
    'success',
    'failure'
);

CREATE TABLE amocrm_lead_upsert_events (
    event_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    lead_id BIGINT NOT NULL,
    revision BIGSERIAL NOT NULL,
    timestamp TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE amocrm_lead_link_tasks (
    task_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    lead_id BIGINT NOT NULL,
    status task_status NOT NULL DEFAULT 'pending',
    error TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX amocrm_lead_upsert_events_lead_id_timestamp_idx
    ON amocrm_lead_upsert_events (lead_id, timestamp);

CREATE INDEX amocrm_lead_link_tasks_status_updated_at_idx
    ON amocrm_lead_link_tasks (status, updated_at);

CREATE UNIQUE INDEX amocrm_lead_link_tasks_active_lead_id_idx
    ON amocrm_lead_link_tasks (lead_id)
    WHERE status NOT IN ('success', 'failure');
