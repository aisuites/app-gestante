-- Schema PostgreSQL para MVP do app gestante

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE users (
    id              UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name            VARCHAR(150) NOT NULL,
    email           VARCHAR(150) NOT NULL UNIQUE,
    password_hash   VARCHAR(255) NOT NULL,
    birth_date      DATE,
    height_cm       INTEGER,
    pre_pregnancy_weight_kg NUMERIC(5,2),
    blood_type      VARCHAR(3),
    allergies       TEXT,
    medical_history TEXT,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE pregnancies (
    id              UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id         UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    nickname        VARCHAR(150),
    lmp_date        DATE, -- última menstruação
    edd_date        DATE, -- data provável do parto
    pregnancy_type  VARCHAR(30), -- singleton, twin, high_risk, etc.
    is_active       BOOLEAN NOT NULL DEFAULT TRUE,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE user_settings (
    id                          UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id                     UUID NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
    share_with_partner          BOOLEAN NOT NULL DEFAULT FALSE,
    share_with_family           BOOLEAN NOT NULL DEFAULT FALSE,
    share_with_doctors          BOOLEAN NOT NULL DEFAULT FALSE,
    dark_mode                   BOOLEAN NOT NULL DEFAULT FALSE,
    language                    VARCHAR(10) DEFAULT 'pt-BR',
    receive_email_notifications BOOLEAN NOT NULL DEFAULT TRUE,
    receive_push_notifications  BOOLEAN NOT NULL DEFAULT TRUE,
    created_at                  TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at                  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE exams (
    id              UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    pregnancy_id    UUID NOT NULL REFERENCES pregnancies(id) ON DELETE CASCADE,
    exam_type       VARCHAR(50) NOT NULL,
    title           VARCHAR(200) NOT NULL,
    exam_date       DATE NOT NULL,
    summary         TEXT,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE exam_files (
    id          UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    exam_id     UUID NOT NULL REFERENCES exams(id) ON DELETE CASCADE,
    file_url    TEXT NOT NULL,
    file_type   VARCHAR(20) NOT NULL, -- pdf, image, other
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE diary_entries (
    id              UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    pregnancy_id    UUID NOT NULL REFERENCES pregnancies(id) ON DELETE CASCADE,
    entry_date      DATE NOT NULL,
    mood            VARCHAR(20), -- very_bad, bad, neutral, good, very_good
    title           VARCHAR(200),
    content         TEXT NOT NULL,
    tags            TEXT[],
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE media_files (
    id                  UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    pregnancy_id        UUID NOT NULL REFERENCES pregnancies(id) ON DELETE CASCADE,
    file_url            TEXT NOT NULL,
    media_type          VARCHAR(20) NOT NULL, -- photo, video
    taken_at            TIMESTAMPTZ,
    gestational_week    INTEGER,
    is_belly_photo      BOOLEAN NOT NULL DEFAULT FALSE,
    is_ultrasound       BOOLEAN NOT NULL DEFAULT FALSE,
    description         TEXT,
    created_at          TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE media_tags (
    id          UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    media_id    UUID NOT NULL REFERENCES media_files(id) ON DELETE CASCADE,
    tag         VARCHAR(50) NOT NULL
);

CREATE TABLE contacts (
    id                  UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id             UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    contact_type        VARCHAR(30) NOT NULL, -- doctor, doula, family, hospital, etc.
    name                VARCHAR(150) NOT NULL,
    role_or_relationship VARCHAR(100),
    phone               VARCHAR(30),
    whatsapp            VARCHAR(30),
    email               VARCHAR(150),
    address             TEXT,
    notes               TEXT,
    is_favorite         BOOLEAN NOT NULL DEFAULT FALSE,
    created_at          TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at          TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE articles (
    id                  UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    title               VARCHAR(200) NOT NULL,
    slug                VARCHAR(200) UNIQUE,
    content             TEXT NOT NULL,
    gestational_week_min INTEGER,
    gestational_week_max INTEGER,
    category            VARCHAR(50),
    source              VARCHAR(200),
    is_active           BOOLEAN NOT NULL DEFAULT TRUE,
    created_at          TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at          TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE user_article_status (
    id          UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id     UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    article_id  UUID NOT NULL REFERENCES articles(id) ON DELETE CASCADE,
    status      VARCHAR(20) NOT NULL, -- seen, saved, hidden
    seen_at     TIMESTAMPTZ,
    UNIQUE (user_id, article_id)
);
