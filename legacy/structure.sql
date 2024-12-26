SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: pg_stat_statements; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS pg_stat_statements WITH SCHEMA public;


--
-- Name: EXTENSION pg_stat_statements; Type: COMMENT; Schema: -; Owner: -
--

COMMENT ON EXTENSION pg_stat_statements IS 'track execution statistics of all SQL statements executed';


--
-- Name: update_searchable_project(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.update_searchable_project() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
        BEGIN
          UPDATE projects
          SET searchable = setweight(to_tsvector('english', coalesce(NEW.description, '')), 'A') ||
                          setweight(to_tsvector('english', coalesce(NEW.needs_accomplish, '')), 'B') ||
                          setweight(to_tsvector('english', coalesce(NEW.needs_support, '')), 'C') ||
                          setweight(to_tsvector('english', coalesce(NEW.needs_value, '')), 'D')
          WHERE projects.id = NEW.id;
          
          RETURN NEW;
        END; 
        $$;


--
-- Name: update_searchable_session(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.update_searchable_session() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
        BEGIN
          UPDATE sessions
          SET searchable = setweight(to_tsvector('english', coalesce(NEW.description, '')), 'A')
          WHERE sessions.id = NEW.id;

          RETURN NEW;
        END;
        $$;


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: active_storage_attachments; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.active_storage_attachments (
    id bigint NOT NULL,
    name character varying NOT NULL,
    record_type character varying NOT NULL,
    record_id bigint NOT NULL,
    blob_id bigint NOT NULL,
    created_at timestamp without time zone NOT NULL
);


--
-- Name: active_storage_attachments_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.active_storage_attachments_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: active_storage_attachments_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.active_storage_attachments_id_seq OWNED BY public.active_storage_attachments.id;


--
-- Name: active_storage_blobs; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.active_storage_blobs (
    id bigint NOT NULL,
    key character varying NOT NULL,
    filename character varying NOT NULL,
    content_type character varying,
    metadata text,
    byte_size bigint NOT NULL,
    checksum character varying NOT NULL,
    created_at timestamp without time zone NOT NULL
);


--
-- Name: active_storage_blobs_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.active_storage_blobs_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: active_storage_blobs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.active_storage_blobs_id_seq OWNED BY public.active_storage_blobs.id;


--
-- Name: activity_images; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.activity_images (
    id bigint NOT NULL,
    imageable_type character varying,
    imageable_id bigint,
    image_id character varying,
    image_filename character varying,
    image_size character varying,
    image_content_type character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: activity_images_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.activity_images_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: activity_images_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.activity_images_id_seq OWNED BY public.activity_images.id;


--
-- Name: activity_inquiries; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.activity_inquiries (
    id bigint NOT NULL,
    state text,
    application text,
    inquirable_type character varying,
    inquirable_id bigint,
    user_id bigint,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    recruiter_notes text,
    role character varying,
    archived boolean DEFAULT false,
    inbound_source character varying
);


--
-- Name: activity_inquiries_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.activity_inquiries_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: activity_inquiries_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.activity_inquiries_id_seq OWNED BY public.activity_inquiries.id;


--
-- Name: activity_locations; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.activity_locations (
    id bigint NOT NULL,
    city character varying,
    state character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: activity_locations_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.activity_locations_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: activity_locations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.activity_locations_id_seq OWNED BY public.activity_locations.id;


--
-- Name: activity_types; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.activity_types (
    id bigint NOT NULL,
    name character varying,
    description character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: activity_types_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.activity_types_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: activity_types_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.activity_types_id_seq OWNED BY public.activity_types.id;


--
-- Name: admin_banners; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.admin_banners (
    id integer NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    description text NOT NULL,
    url text NOT NULL,
    enabled boolean DEFAULT false NOT NULL
);


--
-- Name: admin_banners_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.admin_banners_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: admin_banners_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.admin_banners_id_seq OWNED BY public.admin_banners.id;


--
-- Name: admin_notices; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.admin_notices (
    id integer NOT NULL,
    kind text NOT NULL,
    description text,
    admin_id integer,
    resolved_at timestamp without time zone,
    noticeable_type character varying NOT NULL,
    noticeable_id integer NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone
);


--
-- Name: admin_notices_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.admin_notices_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: admin_notices_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.admin_notices_id_seq OWNED BY public.admin_notices.id;


--
-- Name: admin_reports; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.admin_reports (
    id bigint NOT NULL,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    admin_id bigint,
    kind text NOT NULL,
    filename text NOT NULL,
    started_at timestamp without time zone,
    completed_at timestamp without time zone,
    filters jsonb DEFAULT '{}'::jsonb
);


--
-- Name: admin_reports_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.admin_reports_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: admin_reports_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.admin_reports_id_seq OWNED BY public.admin_reports.id;


--
-- Name: admins; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.admins (
    id integer NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    uid text NOT NULL,
    data jsonb DEFAULT '{}'::jsonb,
    approved_at timestamp without time zone,
    approved_by_id integer,
    super_admin boolean DEFAULT false NOT NULL,
    recruiter boolean DEFAULT false,
    security_role_id integer
);


--
-- Name: admins_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.admins_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: admins_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.admins_id_seq OWNED BY public.admins.id;


--
-- Name: ahoy_events; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.ahoy_events (
    id bigint NOT NULL,
    visit_id bigint,
    user_id bigint,
    name character varying,
    properties jsonb,
    "time" timestamp without time zone
);


--
-- Name: ahoy_events_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.ahoy_events_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: ahoy_events_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.ahoy_events_id_seq OWNED BY public.ahoy_events.id;


--
-- Name: ahoy_visits; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.ahoy_visits (
    id bigint NOT NULL,
    visit_token character varying,
    visitor_token character varying,
    user_id bigint,
    ip character varying,
    user_agent text,
    referrer text,
    referring_domain character varying,
    landing_page text,
    browser character varying,
    os character varying,
    device_type character varying,
    country character varying,
    region character varying,
    city character varying,
    latitude double precision,
    longitude double precision,
    utm_source character varying,
    utm_medium character varying,
    utm_term character varying,
    utm_content character varying,
    utm_campaign character varying,
    app_version character varying,
    os_version character varying,
    platform character varying,
    started_at timestamp without time zone
);


--
-- Name: ahoy_visits_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.ahoy_visits_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: ahoy_visits_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.ahoy_visits_id_seq OWNED BY public.ahoy_visits.id;


--
-- Name: announcement_images; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.announcement_images (
    id bigint NOT NULL,
    image_id character varying,
    image_filename character varying,
    image_size integer,
    image_content_type character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    imageable_type character varying,
    imageable_id bigint
);


--
-- Name: announcement_images_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.announcement_images_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: announcement_images_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.announcement_images_id_seq OWNED BY public.announcement_images.id;


--
-- Name: announcements; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.announcements (
    id bigint NOT NULL,
    announcement_type character varying,
    is_active boolean DEFAULT false,
    name character varying,
    date_range jsonb DEFAULT '{}'::jsonb,
    appearance_frequency character varying,
    header character varying,
    body text,
    action_text character varying,
    action_url character varying,
    partner_id integer,
    user_group character varying[],
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    others jsonb DEFAULT '{}'::jsonb
);


--
-- Name: announcements_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.announcements_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: announcements_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.announcements_id_seq OWNED BY public.announcements.id;


--
-- Name: api_callbacks; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.api_callbacks (
    id bigint NOT NULL,
    payload json,
    partner_organization_id bigint,
    kind character varying,
    state character varying DEFAULT 'pending'::character varying,
    enqueued_at timestamp without time zone,
    response_body text,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    retry_count integer DEFAULT 0,
    method character varying DEFAULT 'post'::character varying,
    transaction_id integer,
    event character varying DEFAULT 'project_complete'::character varying
);


--
-- Name: api_callbacks_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.api_callbacks_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: api_callbacks_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.api_callbacks_id_seq OWNED BY public.api_callbacks.id;


--
-- Name: api_specs; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.api_specs (
    id bigint NOT NULL,
    partner_organization_id bigint,
    events json DEFAULT '{}'::json,
    callback_urls json DEFAULT '{}'::json,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    api_key character varying DEFAULT ''::character varying
);


--
-- Name: api_specs_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.api_specs_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: api_specs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.api_specs_id_seq OWNED BY public.api_specs.id;


--
-- Name: api_users; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.api_users (
    id integer NOT NULL,
    name text NOT NULL,
    encrypted_token_backup text NOT NULL,
    resources jsonb DEFAULT '[]'::jsonb NOT NULL,
    approved_at timestamp without time zone,
    token_temp text,
    encrypted_token text,
    encrypted_token_iv text
);


--
-- Name: api_users_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.api_users_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: api_users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.api_users_id_seq OWNED BY public.api_users.id;


--
-- Name: ar_internal_metadata; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.ar_internal_metadata (
    key character varying NOT NULL,
    value character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: availabilities; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.availabilities (
    id integer NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    user_id integer NOT NULL,
    start_time integer NOT NULL,
    end_time integer NOT NULL
);


--
-- Name: availabilities_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.availabilities_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: availabilities_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.availabilities_id_seq OWNED BY public.availabilities.id;


--
-- Name: blazer_audits; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.blazer_audits (
    id bigint NOT NULL,
    user_id bigint,
    query_id bigint,
    statement text,
    data_source character varying,
    created_at timestamp without time zone
);


--
-- Name: blazer_audits_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.blazer_audits_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: blazer_audits_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.blazer_audits_id_seq OWNED BY public.blazer_audits.id;


--
-- Name: blazer_checks; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.blazer_checks (
    id bigint NOT NULL,
    creator_id bigint,
    query_id bigint,
    state character varying,
    schedule character varying,
    emails text,
    slack_channels text,
    check_type character varying,
    message text,
    last_run_at timestamp without time zone,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: blazer_checks_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.blazer_checks_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: blazer_checks_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.blazer_checks_id_seq OWNED BY public.blazer_checks.id;


--
-- Name: blazer_dashboard_queries; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.blazer_dashboard_queries (
    id bigint NOT NULL,
    dashboard_id bigint,
    query_id bigint,
    "position" integer,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: blazer_dashboard_queries_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.blazer_dashboard_queries_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: blazer_dashboard_queries_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.blazer_dashboard_queries_id_seq OWNED BY public.blazer_dashboard_queries.id;


--
-- Name: blazer_dashboards; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.blazer_dashboards (
    id bigint NOT NULL,
    creator_id bigint,
    name text,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: blazer_dashboards_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.blazer_dashboards_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: blazer_dashboards_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.blazer_dashboards_id_seq OWNED BY public.blazer_dashboards.id;


--
-- Name: blazer_queries; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.blazer_queries (
    id bigint NOT NULL,
    creator_id bigint,
    name character varying,
    description text,
    statement text,
    data_source character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: blazer_queries_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.blazer_queries_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: blazer_queries_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.blazer_queries_id_seq OWNED BY public.blazer_queries.id;


--
-- Name: campaign_users; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.campaign_users (
    id integer NOT NULL,
    user_id integer,
    campaign_id integer,
    created_at timestamp without time zone,
    updated_at timestamp without time zone
);


--
-- Name: campaign_users_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.campaign_users_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: campaign_users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.campaign_users_id_seq OWNED BY public.campaign_users.id;


--
-- Name: campaigns; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.campaigns (
    id integer NOT NULL,
    name text NOT NULL,
    slug text NOT NULL,
    description text NOT NULL,
    site_url text NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    image_id text,
    image_filename text,
    image_size integer,
    image_content_type text,
    logo_id text,
    logo_filename text,
    logo_size integer,
    logo_content_type text,
    relationship text NOT NULL
);


--
-- Name: campaigns_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.campaigns_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: campaigns_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.campaigns_id_seq OWNED BY public.campaigns.id;


--
-- Name: category_joins; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.category_joins (
    id bigint NOT NULL,
    project_category_id bigint,
    categorizable_type character varying,
    categorizable_id bigint
);


--
-- Name: category_joins_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.category_joins_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: category_joins_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.category_joins_id_seq OWNED BY public.category_joins.id;


--
-- Name: chats; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.chats (
    id bigint NOT NULL,
    chattable_type character varying,
    chattable_id integer,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    users integer[] DEFAULT '{}'::integer[]
);


--
-- Name: chats_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.chats_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: chats_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.chats_id_seq OWNED BY public.chats.id;


--
-- Name: checkins; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.checkins (
    id integer NOT NULL,
    project_id integer NOT NULL,
    user_id integer,
    kind text NOT NULL,
    status text NOT NULL,
    token text NOT NULL,
    description text,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    admin_id integer,
    resolved_at timestamp without time zone
);


--
-- Name: checkins_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.checkins_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: checkins_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.checkins_id_seq OWNED BY public.checkins.id;


--
-- Name: consultant_experiences; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.consultant_experiences (
    id bigint NOT NULL,
    title character varying NOT NULL,
    company character varying NOT NULL,
    short_desc character varying NOT NULL,
    from_month character varying NOT NULL,
    from_year character varying NOT NULL,
    to_month character varying,
    to_year character varying,
    city character varying NOT NULL,
    state character varying NOT NULL,
    currently_here boolean DEFAULT false,
    consultant_profile_id bigint,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: consultant_experiences_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.consultant_experiences_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: consultant_experiences_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.consultant_experiences_id_seq OWNED BY public.consultant_experiences.id;


--
-- Name: consultant_profiles; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.consultant_profiles (
    id bigint NOT NULL,
    headline character varying,
    short_desc character varying,
    languages character varying,
    about text,
    user_id bigint,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: consultant_profiles_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.consultant_profiles_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: consultant_profiles_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.consultant_profiles_id_seq OWNED BY public.consultant_profiles.id;


--
-- Name: consultant_ratings; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.consultant_ratings (
    id bigint NOT NULL,
    project_inquiry_id bigint,
    recommend boolean NOT NULL,
    anonymous boolean DEFAULT false NOT NULL,
    review text,
    score integer NOT NULL,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: consultant_ratings_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.consultant_ratings_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: consultant_ratings_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.consultant_ratings_id_seq OWNED BY public.consultant_ratings.id;


--
-- Name: conversions; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.conversions (
    id integer NOT NULL,
    service text,
    channel text,
    campaign text,
    context text,
    terms text,
    user_id integer,
    convertible_type character varying,
    convertible_id integer,
    source_created_at timestamp without time zone,
    created_at timestamp without time zone,
    city text
);


--
-- Name: conversions_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.conversions_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: conversions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.conversions_id_seq OWNED BY public.conversions.id;


--
-- Name: organizations; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.organizations (
    id integer NOT NULL,
    name text,
    website text,
    issue_area text,
    mission text,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    identification_number text,
    projects_completed_count integer DEFAULT 0 NOT NULL,
    sponsor_id integer,
    external_identification_confirmation boolean,
    state text NOT NULL,
    user_id integer NOT NULL,
    controversial boolean DEFAULT false NOT NULL,
    identification_authority text,
    created_by character varying,
    is_business boolean DEFAULT false,
    team_size character varying,
    avg_yearly_revenue character varying,
    benefit_reason text,
    CONSTRAINT identification_required CHECK ((((identification_authority IS NOT NULL) OR (identification_number IS NULL)) AND ((identification_number IS NOT NULL) OR (sponsor_id IS NOT NULL))))
);


--
-- Name: partner_organization_organizations; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.partner_organization_organizations (
    id integer NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    partner_organization_id integer,
    organization_id integer
);


--
-- Name: project_categories; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.project_categories (
    id integer NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    group_slug text NOT NULL,
    enabled boolean DEFAULT false NOT NULL,
    international boolean DEFAULT false NOT NULL,
    name text NOT NULL,
    slug text NOT NULL,
    hourly_rate integer DEFAULT 150
);


--
-- Name: project_inquiries; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.project_inquiries (
    id integer NOT NULL,
    user_id integer,
    project_id integer,
    qualifications text,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    state text NOT NULL,
    time_slots timestamp without time zone[] DEFAULT '{}'::timestamp without time zone[],
    scheduled_for timestamp without time zone,
    decision_deadline timestamp without time zone,
    conference_line_id integer,
    hours integer,
    pbc_rating integer,
    npo_rating integer,
    satisfaction_rating integer,
    pbc_review text,
    archived boolean DEFAULT false
);


--
-- Name: projects; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.projects (
    id integer NOT NULL,
    organization_id integer,
    description text,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    state text NOT NULL,
    user_id integer,
    needs_accomplish text,
    needs_support text,
    needs_value text,
    campaign_id integer,
    image_id integer,
    project_inquiries_count integer DEFAULT 0 NOT NULL,
    admin_id integer,
    project_group text,
    project_category_id integer NOT NULL,
    local_only boolean DEFAULT false NOT NULL,
    success_story text,
    partner_organization_id bigint,
    match_job_id text,
    satisfaction_rating integer,
    agreed_at_community timestamp without time zone,
    timeline integer DEFAULT 2 NOT NULL,
    publish_externally boolean DEFAULT true,
    enable_success_story boolean DEFAULT false NOT NULL,
    is_archived boolean DEFAULT false,
    share_metadata jsonb DEFAULT '{"project_id": null}'::jsonb,
    project_template_id integer,
    location character varying,
    searchable tsvector,
    is_visible boolean DEFAULT true
);


--
-- Name: sessions; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.sessions (
    id integer NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    state text NOT NULL,
    description text,
    consultant_id integer,
    nonprofit_id integer NOT NULL,
    scheduled_for timestamp without time zone,
    time_slots timestamp without time zone[],
    organization_id integer NOT NULL,
    conference_line_id integer,
    project_category_id integer,
    partner_organization_id bigint,
    archived boolean DEFAULT false,
    is_business boolean DEFAULT false,
    searchable tsvector,
    interest text,
    advice_type character varying,
    session_inquiries_count integer DEFAULT 0 NOT NULL
);


--
-- Name: npo_engagements; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.npo_engagements AS
 SELECT b.pou_partner_id,
    b.type_id,
    b.engagement_title,
    b.project_category,
    b.engagement_type,
    b.engagement_id,
    b.engagement_nonprofit,
    b.nonprofit_id,
    b.consultant_id,
    b.volunteer_name,
    b.volunteer_email,
    b.state,
    b.updated_at,
    b.created_at,
    b.hours,
    b.value
   FROM ( SELECT poo.partner_organization_id AS pou_partner_id,
            ('project-'::text || pi.id) AS type_id,
            projects.description AS engagement_title,
            project_categories.name AS project_category,
            'Project'::text AS engagement_type,
            projects.id AS engagement_id,
            organizations.name AS engagement_nonprofit,
            organizations.id AS nonprofit_id,
            pi.user_id AS consultant_id,
            '-'::text AS volunteer_name,
            '-'::text AS volunteer_email,
            pi.state,
            pi.updated_at,
            pi.created_at,
                CASE pi.state
                    WHEN 'completed'::text THEN COALESCE(NULLIF(COALESCE(pi.hours, 0), 0), 30)
                    ELSE 0
                END AS hours,
                CASE pi.state
                    WHEN 'completed'::text THEN (COALESCE(NULLIF(COALESCE(pi.hours, 0), 0), 30) * project_categories.hourly_rate)
                    ELSE 0
                END AS value
           FROM ((((public.project_inquiries pi
             LEFT JOIN public.projects ON ((projects.id = pi.project_id)))
             LEFT JOIN public.project_categories ON ((project_categories.id = projects.project_category_id)))
             LEFT JOIN public.organizations ON ((organizations.id = projects.organization_id)))
             LEFT JOIN public.partner_organization_organizations poo ON ((poo.organization_id = organizations.id)))
        UNION ALL
         SELECT poo.partner_organization_id AS pou_partner_id,
            ('session-'::text || sessions.id) AS type_id,
            organizations.issue_area AS engagement_title,
            project_categories.name AS project_category,
            'Session'::text AS engagement_type,
            sessions.id AS engagement_id,
            organizations.name AS engagement_nonprofit,
            organizations.id AS nonprofit_id,
            sessions.consultant_id,
            '-'::text AS volunteer_name,
            '-'::text AS volunteer_email,
            sessions.state,
            sessions.updated_at,
            sessions.created_at,
                CASE sessions.state
                    WHEN 'completed'::text THEN 1
                    ELSE 0
                END AS engagement_hours,
                CASE sessions.state
                    WHEN 'completed'::text THEN project_categories.hourly_rate
                    ELSE 0
                END AS engagement_value
           FROM (((public.sessions
             LEFT JOIN public.project_categories ON ((project_categories.id = sessions.project_category_id)))
             LEFT JOIN public.organizations ON ((organizations.id = sessions.organization_id)))
             LEFT JOIN public.partner_organization_organizations poo ON ((poo.organization_id = organizations.id)))
  ORDER BY 13 DESC) b;


--
-- Name: versions; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.versions (
    id integer NOT NULL,
    item_type character varying NOT NULL,
    item_id integer NOT NULL,
    event character varying NOT NULL,
    whodunnit character varying,
    object text,
    created_at timestamp without time zone,
    object_changes text,
    reason text
);


--
-- Name: corporate_nonprofits; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.corporate_nonprofits AS
 SELECT org.id,
    org.name,
    org.issue_area,
    org.website,
    COALESCE(eng.project_count, (0)::bigint) AS project_count,
    COALESCE(eng.session_count, (0)::bigint) AS session_count,
    COALESCE(eng.value, (0)::bigint) AS value_received,
    COALESCE(proj_matched.count, (0)::bigint) AS project_matched,
    poo.partner_organization_id,
    poo.created_at,
    poo.updated_at
   FROM (((public.partner_organization_organizations poo
     LEFT JOIN public.organizations org ON ((org.id = poo.organization_id)))
     LEFT JOIN ( SELECT sum(
                CASE
                    WHEN (npo_engagements.engagement_type = 'Project'::text) THEN 1
                    ELSE 0
                END) AS project_count,
            sum(
                CASE
                    WHEN (npo_engagements.engagement_type = 'Session'::text) THEN 1
                    ELSE 0
                END) AS session_count,
            sum(npo_engagements.value) AS value,
            npo_engagements.nonprofit_id
           FROM public.npo_engagements
          GROUP BY npo_engagements.nonprofit_id) eng ON ((eng.nonprofit_id = org.id)))
     LEFT JOIN ( SELECT count(proj.id) AS count,
            proj.organization_id AS org_id
           FROM (public.projects proj
             LEFT JOIN public.versions ON ((((versions.item_type)::text = 'Project'::text) AND (versions.item_id = proj.id) AND ((versions.event)::text = 'match'::text))))
          GROUP BY proj.organization_id) proj_matched ON ((proj_matched.org_id = org.id)));


--
-- Name: corporate_recommendations; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.corporate_recommendations (
    id bigint NOT NULL,
    user_id bigint,
    reason character varying DEFAULT ''::character varying,
    context character varying DEFAULT ''::character varying,
    project_ids integer[] DEFAULT '{}'::integer[],
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: corporate_recommendations_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.corporate_recommendations_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: corporate_recommendations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.corporate_recommendations_id_seq OWNED BY public.corporate_recommendations.id;


--
-- Name: cta_marketing_pages; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.cta_marketing_pages (
    id bigint NOT NULL,
    marketing_page_id bigint,
    cta_id bigint,
    "position" integer,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: cta_marketing_pages_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.cta_marketing_pages_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: cta_marketing_pages_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.cta_marketing_pages_id_seq OWNED BY public.cta_marketing_pages.id;


--
-- Name: ctas; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.ctas (
    id bigint NOT NULL,
    type character varying,
    title character varying,
    text character varying,
    placeholder_image character varying,
    link character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: ctas_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.ctas_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: ctas_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.ctas_id_seq OWNED BY public.ctas.id;


--
-- Name: custom_emails; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.custom_emails (
    id bigint NOT NULL,
    title character varying,
    subject character varying,
    pretext character varying,
    details text,
    scheduled_for timestamp without time zone,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    enqueued_at timestamp without time zone,
    recipient_count integer
);


--
-- Name: custom_emails_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.custom_emails_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: custom_emails_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.custom_emails_id_seq OWNED BY public.custom_emails.id;


--
-- Name: custom_projects; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.custom_projects (
    id bigint NOT NULL,
    project_title character varying,
    project_description text,
    volunteer_chars text,
    project_challenge text,
    volunteer_delivery text,
    application_date timestamp without time zone,
    state text DEFAULT 'draft'::text NOT NULL,
    activity_type_id bigint,
    activity_location_id bigint,
    partner_organization_id bigint,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    engagement_type character varying DEFAULT 'virtual'::character varying NOT NULL,
    duration character varying DEFAULT 'Multi Week'::character varying NOT NULL,
    event_date timestamp without time zone,
    start_time character varying,
    end_time character varying,
    start_date timestamp without time zone,
    end_date timestamp without time zone,
    completion_survey boolean DEFAULT true
);


--
-- Name: custom_projects_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.custom_projects_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: custom_projects_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.custom_projects_id_seq OWNED BY public.custom_projects.id;


--
-- Name: email_blacklists; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.email_blacklists (
    id integer NOT NULL,
    email text,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    reason text
);


--
-- Name: email_blacklists_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.email_blacklists_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: email_blacklists_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.email_blacklists_id_seq OWNED BY public.email_blacklists.id;


--
-- Name: email_stats; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.email_stats (
    id bigint NOT NULL,
    delivered_at timestamp without time zone,
    kind character varying,
    processed bigint DEFAULT 0,
    delivered bigint DEFAULT 0,
    dropped bigint DEFAULT 0,
    bounce bigint DEFAULT 0,
    open bigint DEFAULT 0,
    spamreport bigint DEFAULT 0,
    partner_organization_id bigint,
    last_datetime timestamp without time zone,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: email_stats_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.email_stats_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: email_stats_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.email_stats_id_seq OWNED BY public.email_stats.id;


--
-- Name: email_subscriptions; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.email_subscriptions (
    id bigint NOT NULL,
    email character varying,
    usertype character varying DEFAULT ''::character varying,
    remote_ip character varying,
    timezone_identifier character varying,
    location_ip json DEFAULT '{}'::json,
    agreed_to_tos boolean DEFAULT false,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    reason character varying DEFAULT 'Registration'::character varying,
    industry character varying,
    user_id bigint
);


--
-- Name: email_subscriptions_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.email_subscriptions_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: email_subscriptions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.email_subscriptions_id_seq OWNED BY public.email_subscriptions.id;


--
-- Name: employees; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.employees AS
SELECT
    NULL::integer AS employee_id,
    NULL::integer AS partner_id,
    NULL::text AS name,
    NULL::text AS email,
    NULL::bigint AS engagements_completed,
    NULL::bigint AS engagements_matched,
    NULL::bigint AS hours_donated,
    NULL::bigint AS nonprofits_engaged,
    NULL::bigint AS total_engaged,
    NULL::text[] AS project_categories,
    NULL::timestamp without time zone AS date_registered,
    NULL::timestamp without time zone AS last_interaction_date,
    NULL::text AS last_interaction_state,
    NULL::timestamp without time zone AS last_sign_in_time,
    NULL::integer AS user_id,
    NULL::timestamp without time zone AS created_at,
    NULL::timestamp without time zone AS updated_at;


--
-- Name: partner_organization_users; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.partner_organization_users (
    id integer NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    user_id integer NOT NULL,
    partner_organization_id integer NOT NULL,
    uid text,
    agreed_at_tos timestamp without time zone,
    approved boolean DEFAULT false NOT NULL,
    admin boolean DEFAULT false NOT NULL,
    master_admin boolean DEFAULT false,
    is_employee boolean DEFAULT false,
    engagement jsonb DEFAULT '{}'::jsonb
);


--
-- Name: users; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.users (
    id integer NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    linkedin_profile_url text,
    can_be_recommended_cached boolean DEFAULT false NOT NULL,
    inbound_source text,
    phone text,
    email text NOT NULL,
    email_confirmed_at timestamp without time zone,
    last_sign_in_time timestamp without time zone,
    last_sign_in_ip text,
    notification_settings jsonb DEFAULT '{}'::jsonb NOT NULL,
    location jsonb DEFAULT '{}'::jsonb NOT NULL,
    projects_completed_count integer DEFAULT 0 NOT NULL,
    resume_url text,
    portfolio_url text,
    taproot_training boolean DEFAULT false NOT NULL,
    taproot_mvp boolean DEFAULT false NOT NULL,
    nonprofit boolean DEFAULT false NOT NULL,
    consultant boolean DEFAULT false NOT NULL,
    organization_id integer,
    agreed_at_tos timestamp without time zone,
    geo jsonb DEFAULT '{}'::jsonb,
    latitude numeric,
    longitude numeric,
    first_name text,
    last_name text,
    timezone_identifier text,
    location_country text,
    location_region text,
    location_city text,
    location_id integer,
    location_ip jsonb DEFAULT '{}'::jsonb NOT NULL,
    timezone_offset integer DEFAULT 0 NOT NULL,
    created_by text,
    recommendation_day integer,
    bio text,
    availability jsonb DEFAULT '{}'::jsonb,
    office text,
    programs jsonb DEFAULT '{}'::jsonb NOT NULL,
    redacted boolean DEFAULT false,
    tracking_info jsonb DEFAULT '{}'::jsonb,
    phone_country_code text,
    deactivated boolean DEFAULT false,
    twitter_handle character varying,
    resume text DEFAULT ''::text,
    role character varying DEFAULT ''::character varying,
    share_metadata jsonb DEFAULT '{"user_id": null}'::jsonb,
    facebook_profile_url character varying,
    first_time_user boolean DEFAULT true,
    business boolean DEFAULT false,
    skipped_confirmation boolean DEFAULT false,
    profession character varying DEFAULT ''::character varying,
    partner_user boolean DEFAULT false,
    issue_areas character varying[] DEFAULT '{}'::character varying[],
    skipped_issue_area boolean DEFAULT false
);


--
-- Name: engagements; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.engagements AS
 SELECT b.pou_partner_id,
    b.type_id,
    b.engagement_id,
    b.engagement_title,
    b.project_category,
    b.engagement_type,
    b.engagement_nonprofit,
    b.nonprofit_id,
    b.user_id,
    b.volunteer_name,
    b.volunteer_email,
    b.state,
    b.updated_at,
    b.created_at,
    b.hours,
    b.value
   FROM ( SELECT t.pou_partner_id,
            ('project-'::text || pi.id) AS type_id,
            pi.id AS engagement_id,
            projects.description AS engagement_title,
            project_categories.name AS project_category,
            'ProjectInquiry'::text AS engagement_type,
            organizations.name AS engagement_nonprofit,
            organizations.id AS nonprofit_id,
            t.user_id,
                CASE t.pou_employee
                    WHEN true THEN t.user_name
                    ELSE '**REDACTED**'::text
                END AS volunteer_name,
                CASE t.pou_employee
                    WHEN true THEN t.user_email
                    ELSE '**REDACTED**'::text
                END AS volunteer_email,
            pi.state,
            pi.updated_at,
            pi.created_at,
                CASE pi.state
                    WHEN 'completed'::text THEN COALESCE(NULLIF(COALESCE(pi.hours, 0), 0), 30)
                    ELSE 0
                END AS hours,
                CASE pi.state
                    WHEN 'completed'::text THEN (COALESCE(NULLIF(COALESCE(pi.hours, 0), 0), 30) * project_categories.hourly_rate)
                    ELSE 0
                END AS value
           FROM ((((public.project_inquiries pi
             LEFT JOIN public.projects ON ((projects.id = pi.project_id)))
             LEFT JOIN public.project_categories ON ((project_categories.id = projects.project_category_id)))
             LEFT JOIN public.organizations ON ((organizations.id = projects.organization_id)))
             LEFT JOIN ( SELECT users.id AS user_id,
                    ((users.first_name || ' '::text) || users.last_name) AS user_name,
                    users.email AS user_email,
                    pou.partner_organization_id AS pou_partner_id,
                    pou.is_employee AS pou_employee
                   FROM (public.partner_organization_users pou
                     LEFT JOIN public.users ON ((pou.user_id = users.id)))
                  WHERE (users.consultant = true)) t ON ((pi.user_id = t.user_id)))
          WHERE (t.user_id IS NOT NULL)
        UNION ALL
         SELECT t.pou_partner_id,
            ('session-'::text || sessions.id) AS type_id,
            sessions.id AS engagement_id,
            organizations.issue_area AS engagement_title,
            project_categories.name AS project_category,
            'Session'::text AS engagement_type,
            organizations.name AS engagement_nonprofit,
            organizations.id AS nonprofit_id,
            t.user_id,
                CASE t.pou_employee
                    WHEN true THEN t.user_name
                    ELSE '**REDACTED**'::text
                END AS volunteer_name,
                CASE t.pou_employee
                    WHEN true THEN t.user_email
                    ELSE '**REDACTED**'::text
                END AS volunteer_email,
            sessions.state,
            sessions.updated_at,
            sessions.created_at,
                CASE sessions.state
                    WHEN 'completed'::text THEN 1
                    ELSE 0
                END AS engagement_hours,
                CASE sessions.state
                    WHEN 'completed'::text THEN project_categories.hourly_rate
                    ELSE 0
                END AS engagement_value
           FROM (((public.sessions
             LEFT JOIN public.project_categories ON ((project_categories.id = sessions.project_category_id)))
             LEFT JOIN public.organizations ON ((organizations.id = sessions.organization_id)))
             LEFT JOIN ( SELECT users.id AS user_id,
                    ((users.first_name || ' '::text) || users.last_name) AS user_name,
                    users.email AS user_email,
                    pou.partner_organization_id AS pou_partner_id,
                    pou.is_employee AS pou_employee
                   FROM (public.partner_organization_users pou
                     LEFT JOIN public.users ON ((pou.user_id = users.id)))
                  WHERE (users.consultant = true)) t ON ((sessions.consultant_id = t.user_id)))
          WHERE (t.user_id IS NOT NULL)
  ORDER BY 13 DESC) b;


--
-- Name: event_recommendations; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.event_recommendations (
    id bigint NOT NULL,
    user_id bigint,
    activity_id integer,
    activity_type character varying,
    context character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: event_recommendations_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.event_recommendations_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: event_recommendations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.event_recommendations_id_seq OWNED BY public.event_recommendations.id;


--
-- Name: event_users; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.event_users (
    id bigint NOT NULL,
    user_id bigint,
    off_platform_event_id bigint,
    value numeric DEFAULT 0,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    hours integer DEFAULT 0,
    participant_type character varying DEFAULT 'attendee'::character varying
);


--
-- Name: event_users_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.event_users_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: event_users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.event_users_id_seq OWNED BY public.event_users.id;


--
-- Name: favorites; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.favorites (
    id bigint NOT NULL,
    project_id bigint,
    user_id bigint,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    favoritable_type character varying,
    favoritable_id bigint
);


--
-- Name: favorites_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.favorites_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: favorites_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.favorites_id_seq OWNED BY public.favorites.id;


--
-- Name: feature_updates; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.feature_updates (
    id bigint NOT NULL,
    admin_id bigint,
    title character varying,
    content character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: feature_updates_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.feature_updates_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: feature_updates_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.feature_updates_id_seq OWNED BY public.feature_updates.id;


--
-- Name: feedbacks; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.feedbacks (
    id bigint NOT NULL,
    feedback_type text,
    importance integer,
    feedback_text text,
    nps_score integer,
    user_id bigint,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    admin_id bigint,
    archived boolean DEFAULT false,
    image_id character varying,
    image_filename character varying,
    image_size character varying,
    image_content_type character varying,
    category character varying DEFAULT 'Feedback'::character varying
);


--
-- Name: feedbacks_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.feedbacks_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: feedbacks_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.feedbacks_id_seq OWNED BY public.feedbacks.id;


--
-- Name: how_it_work_marketing_pages; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.how_it_work_marketing_pages (
    id bigint NOT NULL,
    how_it_work_id bigint,
    marketing_page_id bigint,
    "position" integer,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: how_it_work_marketing_pages_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.how_it_work_marketing_pages_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: how_it_work_marketing_pages_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.how_it_work_marketing_pages_id_seq OWNED BY public.how_it_work_marketing_pages.id;


--
-- Name: how_it_works; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.how_it_works (
    id bigint NOT NULL,
    image character varying,
    text character varying,
    title character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: how_it_works_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.how_it_works_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: how_it_works_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.how_it_works_id_seq OWNED BY public.how_it_works.id;


--
-- Name: identities; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.identities (
    id integer NOT NULL,
    password_digest text DEFAULT ''::character varying NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    user_id integer NOT NULL,
    login_attempts integer DEFAULT 0,
    unlock_in timestamp without time zone
);


--
-- Name: identities_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.identities_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: identities_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.identities_id_seq OWNED BY public.identities.id;


--
-- Name: impressions; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.impressions (
    id bigint NOT NULL,
    impressionable_type character varying,
    impressionable_id integer,
    user_id integer,
    controller_name character varying,
    action_name character varying,
    view_name character varying,
    request_hash character varying,
    ip_address character varying,
    session_hash character varying,
    message text,
    referrer text,
    params text,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: impressions_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.impressions_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: impressions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.impressions_id_seq OWNED BY public.impressions.id;


--
-- Name: linkedin_connections; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.linkedin_connections (
    id integer NOT NULL,
    uid text,
    user_id integer,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    data jsonb DEFAULT '{}'::jsonb,
    encrypted_token_backup text,
    token_expires_at timestamp without time zone,
    token_temp text,
    encrypted_token text,
    encrypted_token_iv text
);


--
-- Name: linkedin_connections_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.linkedin_connections_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: linkedin_connections_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.linkedin_connections_id_seq OWNED BY public.linkedin_connections.id;


--
-- Name: logins; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.logins (
    id bigint NOT NULL,
    user_id bigint,
    ip_address character varying,
    user_agent character varying,
    device_id character varying,
    data json,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: logins_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.logins_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: logins_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.logins_id_seq OWNED BY public.logins.id;


--
-- Name: logo_images; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.logo_images (
    id bigint NOT NULL,
    organization_id bigint,
    logo_id character varying,
    logo_filename character varying,
    logo_size character varying,
    logo_content_type character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: logo_images_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.logo_images_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: logo_images_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.logo_images_id_seq OWNED BY public.logo_images.id;


--
-- Name: marketing_pages; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.marketing_pages (
    id bigint NOT NULL,
    type character varying,
    header character varying,
    sub_header character varying,
    hero_image character varying,
    button_1 character varying,
    button_1_text character varying,
    button_2 character varying,
    button_2_text character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: marketing_pages_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.marketing_pages_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: marketing_pages_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.marketing_pages_id_seq OWNED BY public.marketing_pages.id;


--
-- Name: messages; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.messages (
    id bigint NOT NULL,
    chat_id bigint,
    user_id bigint,
    message text,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    is_read boolean DEFAULT false
);


--
-- Name: messages_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.messages_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: messages_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.messages_id_seq OWNED BY public.messages.id;


--
-- Name: multi_weeks; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.multi_weeks (
    id bigint NOT NULL,
    project_title character varying,
    project_description text,
    volunteer_chars text,
    project_challenge text,
    volunteer_delivery text,
    application_date timestamp without time zone,
    state text DEFAULT 'draft'::text NOT NULL,
    activity_type_id bigint,
    activity_location_id bigint,
    partner_organization_id bigint,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    engagement_type character varying DEFAULT 'virtual'::character varying NOT NULL,
    duration character varying DEFAULT 'Multi Week'::character varying NOT NULL,
    event_date timestamp without time zone,
    start_time character varying,
    end_time character varying,
    start_date timestamp without time zone,
    end_date timestamp without time zone,
    completion_survey boolean DEFAULT true
);


--
-- Name: multi_weeks_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.multi_weeks_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: multi_weeks_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.multi_weeks_id_seq OWNED BY public.multi_weeks.id;


--
-- Name: nonprofit_ratings; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.nonprofit_ratings (
    id bigint NOT NULL,
    project_inquiry_id bigint,
    recommend boolean NOT NULL,
    anonymous boolean DEFAULT false NOT NULL,
    review text,
    score integer NOT NULL,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    advice text
);


--
-- Name: nonprofit_ratings_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.nonprofit_ratings_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: nonprofit_ratings_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.nonprofit_ratings_id_seq OWNED BY public.nonprofit_ratings.id;


--
-- Name: notes; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.notes (
    id integer NOT NULL,
    notable_type character varying(255),
    notable_id integer,
    text text,
    created_at timestamp without time zone,
    admin_id integer
);


--
-- Name: notes_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.notes_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: notes_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.notes_id_seq OWNED BY public.notes.id;


--
-- Name: notices; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.notices (
    id bigint NOT NULL,
    user_id bigint NOT NULL,
    notifiable_type character varying,
    notifiable_id bigint,
    event character varying NOT NULL,
    read boolean DEFAULT false,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    from_user_id integer
);


--
-- Name: notices_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.notices_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: notices_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.notices_id_seq OWNED BY public.notices.id;


--
-- Name: notifications; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.notifications (
    id integer NOT NULL,
    kind text,
    scheduled_for timestamp without time zone NOT NULL,
    enqueued_at timestamp without time zone,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    notifiable_type character varying(255),
    notifiable_id integer,
    perform_deliveries boolean,
    processed timestamp without time zone,
    dropped timestamp without time zone,
    delivered timestamp without time zone,
    bounce timestamp without time zone,
    open timestamp without time zone,
    spamreport timestamp without time zone,
    external_message_id text,
    user_id integer,
    skip_delivery text,
    message_id text,
    email text,
    metadata jsonb DEFAULT '{}'::jsonb,
    bounce_reason text
);


--
-- Name: notifications_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.notifications_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: notifications_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.notifications_id_seq OWNED BY public.notifications.id;


--
-- Name: oauth_access_grants; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.oauth_access_grants (
    id integer NOT NULL,
    resource_owner_id integer NOT NULL,
    application_id integer NOT NULL,
    token character varying NOT NULL,
    expires_in integer NOT NULL,
    redirect_uri text NOT NULL,
    created_at timestamp without time zone NOT NULL,
    revoked_at timestamp without time zone,
    scopes character varying,
    signed_out_at timestamp without time zone
);


--
-- Name: oauth_access_grants_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.oauth_access_grants_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: oauth_access_grants_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.oauth_access_grants_id_seq OWNED BY public.oauth_access_grants.id;


--
-- Name: oauth_access_tokens; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.oauth_access_tokens (
    id integer NOT NULL,
    resource_owner_id integer,
    application_id integer,
    token character varying NOT NULL,
    refresh_token character varying,
    expires_in integer,
    revoked_at timestamp without time zone,
    created_at timestamp without time zone NOT NULL,
    scopes character varying
);


--
-- Name: oauth_access_tokens_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.oauth_access_tokens_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: oauth_access_tokens_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.oauth_access_tokens_id_seq OWNED BY public.oauth_access_tokens.id;


--
-- Name: oauth_applications; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.oauth_applications (
    id integer NOT NULL,
    name character varying NOT NULL,
    uid character varying NOT NULL,
    secret character varying NOT NULL,
    redirect_uri text NOT NULL,
    scopes character varying DEFAULT ''::character varying NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    sign_out_uri text NOT NULL,
    owner_id integer,
    owner_type character varying
);


--
-- Name: oauth_applications_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.oauth_applications_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: oauth_applications_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.oauth_applications_id_seq OWNED BY public.oauth_applications.id;


--
-- Name: off_platform_events; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.off_platform_events (
    id bigint NOT NULL,
    title character varying,
    program_type character varying,
    description text,
    vol_value numeric,
    npo_value numeric,
    end_date timestamp without time zone,
    start_date timestamp without time zone,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    npo_hours integer DEFAULT 0,
    vol_hours integer DEFAULT 0,
    project_category_ids integer[] DEFAULT '{}'::integer[]
);


--
-- Name: off_platform_events_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.off_platform_events_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: off_platform_events_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.off_platform_events_id_seq OWNED BY public.off_platform_events.id;


--
-- Name: off_platform_events_project_categories; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.off_platform_events_project_categories (
    off_platform_event_id bigint,
    project_category_id bigint
);


--
-- Name: onboarding_tabs; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.onboarding_tabs (
    id bigint NOT NULL,
    title character varying,
    header character varying,
    description text,
    resources text,
    user_type character varying DEFAULT 'volunteers'::character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    logo_id character varying,
    logo_filename character varying,
    logo_size character varying,
    logo_content_type character varying,
    icon_id character varying,
    icon_filename character varying,
    icon_size character varying,
    icon_content_type character varying
);


--
-- Name: onboarding_tabs_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.onboarding_tabs_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: onboarding_tabs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.onboarding_tabs_id_seq OWNED BY public.onboarding_tabs.id;


--
-- Name: organization_joins; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.organization_joins (
    id bigint NOT NULL,
    organization_id bigint,
    organizable_type character varying,
    organizable_id bigint
);


--
-- Name: organization_joins_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.organization_joins_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: organization_joins_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.organization_joins_id_seq OWNED BY public.organization_joins.id;


--
-- Name: organizations_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.organizations_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: organizations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.organizations_id_seq OWNED BY public.organizations.id;


--
-- Name: partner_organizations; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.partner_organizations (
    id integer NOT NULL,
    name text NOT NULL,
    slug text NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    description text NOT NULL,
    site_url text NOT NULL,
    image_id text,
    image_filename text,
    image_size integer,
    image_content_type text,
    logo_id text,
    logo_filename text,
    logo_size integer,
    logo_content_type text,
    relationship text NOT NULL,
    terms text,
    saml_certificate text,
    saml_sign_in_uri text,
    admin_id integer,
    enabled boolean DEFAULT true NOT NULL,
    email_domain text,
    signing_enabled boolean DEFAULT false,
    show_info_text boolean DEFAULT true,
    disable_email_confirmation boolean DEFAULT false,
    us_only boolean DEFAULT false,
    name_affix jsonb DEFAULT '{}'::jsonb,
    partner_terms character varying,
    premium boolean DEFAULT false,
    emails character varying[] DEFAULT '{}'::character varying[],
    settings jsonb DEFAULT '{}'::jsonb,
    alt_slug character varying DEFAULT ''::character varying,
    signature_method character varying DEFAULT 'sha1'::character varying,
    custom_css text,
    homepage_title character varying DEFAULT 'Welcome'::character varying,
    extra_content text,
    sb_enabled boolean DEFAULT false,
    is_password_enabled boolean DEFAULT false,
    ru_enabled boolean DEFAULT false,
    npo_terms text DEFAULT ''::text,
    dashboard_logo_id integer,
    homepage_logo_id integer,
    hotjar_code character varying,
    opportunity_default boolean DEFAULT false,
    exclusion_period integer DEFAULT 11,
    experience_language text DEFAULT 'I have at least 3 years of professional experience in the skills needed for this project.'::text,
    welcome_links json DEFAULT '{}'::json,
    is_partner boolean DEFAULT true,
    partner_type character varying DEFAULT 'corporate'::character varying,
    pr_emails boolean DEFAULT false,
    mpr_emails boolean DEFAULT false,
    smb_homepage boolean DEFAULT false,
    is_event_client boolean DEFAULT false
);


--
-- Name: partner_notifications; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.partner_notifications AS
 SELECT date(notifications.created_at) AS date,
    notifications.kind,
    t.partner_name,
    count(notifications.processed) AS email_processed,
    count(notifications.delivered) AS email_delivered,
    count(notifications.open) AS email_opened,
    count(notifications.dropped) AS email_dropped,
    count(notifications.spamreport) AS email_spammed
   FROM (public.notifications
     LEFT JOIN ( SELECT users.id AS user_id,
            partner_organizations.name AS partner_name
           FROM ((public.partner_organization_users
             LEFT JOIN public.users ON ((users.id = partner_organization_users.user_id)))
             LEFT JOIN public.partner_organizations ON ((partner_organizations.id = partner_organization_users.partner_organization_id)))) t ON ((t.user_id = notifications.user_id)))
  WHERE ((notifications.user_id IS NOT NULL) AND (t.user_id IS NOT NULL))
  GROUP BY (date(notifications.created_at)), notifications.kind, t.partner_name
 HAVING (count(notifications.processed) > 0);


--
-- Name: partner_organization_organizations_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.partner_organization_organizations_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: partner_organization_organizations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.partner_organization_organizations_id_seq OWNED BY public.partner_organization_organizations.id;


--
-- Name: partner_organization_users_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.partner_organization_users_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: partner_organization_users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.partner_organization_users_id_seq OWNED BY public.partner_organization_users.id;


--
-- Name: partner_organizations_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.partner_organizations_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: partner_organizations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.partner_organizations_id_seq OWNED BY public.partner_organizations.id;


--
-- Name: probono_marathons; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.probono_marathons (
    id bigint NOT NULL,
    project_title character varying,
    project_description text,
    event_date timestamp without time zone,
    start_time character varying,
    end_time character varying,
    application_deadline timestamp without time zone,
    address text,
    location character varying,
    volunteer_chars text,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    activity_location_id bigint,
    activity_type_id bigint,
    state text DEFAULT 'draft'::text NOT NULL,
    can_be_recommended boolean DEFAULT true,
    partner_organization_id integer,
    engagement_type character varying DEFAULT 'virtual'::character varying NOT NULL,
    duration character varying DEFAULT '1 day'::character varying NOT NULL,
    start_date timestamp without time zone,
    end_date timestamp without time zone,
    completion_survey boolean DEFAULT true
);


--
-- Name: probono_marathons_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.probono_marathons_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: probono_marathons_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.probono_marathons_id_seq OWNED BY public.probono_marathons.id;


--
-- Name: profile_images; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.profile_images (
    id bigint NOT NULL,
    user_id bigint,
    avatar_id character varying,
    avatar_filename character varying,
    avatar_size character varying,
    avatar_content_type character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: profile_images_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.profile_images_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: profile_images_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.profile_images_id_seq OWNED BY public.profile_images.id;


--
-- Name: program_manager_links; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.program_manager_links (
    id bigint NOT NULL,
    admin_id bigint,
    manageable_type character varying,
    manageable_id bigint,
    owner boolean DEFAULT false,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: program_manager_links_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.program_manager_links_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: program_manager_links_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.program_manager_links_id_seq OWNED BY public.program_manager_links.id;


--
-- Name: project_categories_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.project_categories_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: project_categories_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.project_categories_id_seq OWNED BY public.project_categories.id;


--
-- Name: project_images; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.project_images (
    id integer NOT NULL,
    organization_id integer,
    file_id text,
    file_filename text,
    file_size integer,
    file_content_type text,
    created_at timestamp without time zone,
    updated_at timestamp without time zone
);


--
-- Name: project_images_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.project_images_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: project_images_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.project_images_id_seq OWNED BY public.project_images.id;


--
-- Name: project_inquiries_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.project_inquiries_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: project_inquiries_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.project_inquiries_id_seq OWNED BY public.project_inquiries.id;


--
-- Name: project_invites; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.project_invites (
    id integer NOT NULL,
    user_id integer,
    project_inquiry_id integer,
    state text,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    from_user_id integer
);


--
-- Name: project_invites_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.project_invites_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: project_invites_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.project_invites_id_seq OWNED BY public.project_invites.id;


--
-- Name: project_messages; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.project_messages (
    id bigint NOT NULL,
    from_user_id bigint,
    to_user_id bigint,
    project_inquiry_id bigint,
    message text,
    read boolean DEFAULT false,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    project_id bigint,
    deleted_by integer[] DEFAULT '{}'::integer[]
);


--
-- Name: project_messages_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.project_messages_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: project_messages_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.project_messages_id_seq OWNED BY public.project_messages.id;


--
-- Name: project_recommendations; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.project_recommendations (
    id integer NOT NULL,
    project_id integer,
    user_id integer,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    reason text,
    context text,
    recommendation_group_id bigint
);


--
-- Name: project_recommendations_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.project_recommendations_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: project_recommendations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.project_recommendations_id_seq OWNED BY public.project_recommendations.id;


--
-- Name: project_templates; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.project_templates (
    id bigint NOT NULL,
    title character varying,
    project_category_id integer,
    needs_accomplish text,
    needs_support text,
    needs_value text,
    timeline integer DEFAULT 2,
    is_archived boolean DEFAULT false,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    sponsor character varying DEFAULT 'vmware'::character varying
);


--
-- Name: project_templates_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.project_templates_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: project_templates_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.project_templates_id_seq OWNED BY public.project_templates.id;


--
-- Name: projects_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.projects_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: projects_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.projects_id_seq OWNED BY public.projects.id;


--
-- Name: recommendation_groups; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.recommendation_groups (
    id bigint NOT NULL,
    user_id bigint,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: recommendation_groups_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.recommendation_groups_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: recommendation_groups_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.recommendation_groups_id_seq OWNED BY public.recommendation_groups.id;


--
-- Name: scopeathons; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.scopeathons (
    id bigint NOT NULL,
    project_title character varying,
    project_description text,
    event_date timestamp without time zone,
    start_time character varying,
    end_time character varying,
    application_deadline timestamp without time zone,
    address text,
    location character varying,
    volunteer_chars text,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    activity_location_id bigint,
    activity_type_id bigint,
    state text DEFAULT 'draft'::text NOT NULL,
    partner_organization_id integer,
    engagement_type character varying DEFAULT 'virtual'::character varying NOT NULL,
    duration character varying DEFAULT '½ day'::character varying NOT NULL,
    start_date timestamp without time zone,
    end_date timestamp without time zone,
    completion_survey boolean DEFAULT true
);


--
-- Name: speed_consultings; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.speed_consultings (
    id bigint NOT NULL,
    project_title character varying,
    project_description text,
    event_date timestamp without time zone,
    start_time character varying,
    end_time character varying,
    application_deadline timestamp without time zone,
    address text,
    location character varying,
    volunteer_chars text,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    activity_location_id bigint,
    activity_type_id bigint,
    state text DEFAULT 'draft'::text NOT NULL,
    can_be_recommended boolean DEFAULT true,
    partner_organization_id integer,
    engagement_type character varying DEFAULT 'virtual'::character varying NOT NULL,
    duration character varying DEFAULT '½ day'::character varying NOT NULL,
    start_date timestamp without time zone,
    end_date timestamp without time zone,
    completion_survey boolean DEFAULT true
);


--
-- Name: team_activities; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.team_activities (
    id bigint NOT NULL,
    project_description text,
    volunteer_chars text,
    project_challenge text,
    volunteer_delivery text,
    application_date timestamp without time zone,
    activity_type_id bigint,
    activity_location_id bigint,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    project_title character varying,
    state text DEFAULT 'draft'::text NOT NULL,
    partner_organization_id integer,
    engagement_type character varying DEFAULT 'virtual'::character varying NOT NULL,
    duration character varying DEFAULT 'Multi Week'::character varying NOT NULL,
    event_date timestamp without time zone,
    start_time character varying,
    end_time character varying,
    start_date timestamp without time zone,
    end_date timestamp without time zone
);


--
-- Name: recruiter_activities; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.recruiter_activities AS
 WITH org_join_query AS (
         SELECT org.name,
            oj.organizable_id,
            oj.organizable_type
           FROM (public.organization_joins oj
             LEFT JOIN public.organizations org ON ((org.id = oj.organization_id)))
        ), prog_manager_query AS (
         SELECT COALESCE((admins.data -> 'name'::text), (admins.data -> 'DisplayName'::text), (admins.data -> 'email'::text), (admins.data -> 'EmailAddress'::text)) AS name,
            pml.manageable_id,
            pml.manageable_type
           FROM (public.program_manager_links pml
             LEFT JOIN public.admins ON ((admins.id = pml.admin_id)))
          WHERE (pml.owner = true)
        )
 SELECT DISTINCT concat(re.id, '-', aty.name) AS activity_id,
    po.name AS partner_name,
    re.project_title,
    aty.name AS activity_type,
    pm.name AS program_manager,
    re.event_date AS program_date,
    re.state,
    count(inq.id) AS total_inquiries,
    max(org_join.name) AS "NPO",
    re.created_at,
    re.updated_at
   FROM (((((( SELECT team_activities.id,
            team_activities.partner_organization_id,
            team_activities.project_title,
            team_activities.activity_type_id,
            NULL::timestamp without time zone AS event_date,
            team_activities.state,
            team_activities.created_at,
            team_activities.updated_at
           FROM public.team_activities
        UNION
         SELECT scopeathons.id,
            scopeathons.partner_organization_id,
            scopeathons.project_title,
            scopeathons.activity_type_id,
            scopeathons.event_date,
            scopeathons.state,
            scopeathons.created_at,
            scopeathons.updated_at
           FROM public.scopeathons
        UNION
         SELECT probono_marathons.id,
            probono_marathons.partner_organization_id,
            probono_marathons.project_title,
            probono_marathons.activity_type_id,
            probono_marathons.event_date,
            probono_marathons.state,
            probono_marathons.created_at,
            probono_marathons.updated_at
           FROM public.probono_marathons
        UNION
         SELECT speed_consultings.id,
            speed_consultings.partner_organization_id,
            speed_consultings.project_title,
            speed_consultings.activity_type_id,
            speed_consultings.event_date,
            speed_consultings.state,
            speed_consultings.created_at,
            speed_consultings.updated_at
           FROM public.speed_consultings
        UNION
         SELECT custom_projects.id,
            custom_projects.partner_organization_id,
            custom_projects.project_title,
            custom_projects.activity_type_id,
            NULL::timestamp without time zone AS event_date,
            custom_projects.state,
            custom_projects.created_at,
            custom_projects.updated_at
           FROM public.custom_projects
        UNION
         SELECT multi_weeks.id,
            multi_weeks.partner_organization_id,
            multi_weeks.project_title,
            multi_weeks.activity_type_id,
            NULL::timestamp without time zone AS event_date,
            multi_weeks.state,
            multi_weeks.created_at,
            multi_weeks.updated_at
           FROM public.multi_weeks) re
     LEFT JOIN public.partner_organizations po ON ((po.id = re.partner_organization_id)))
     LEFT JOIN public.activity_types aty ON ((aty.id = re.activity_type_id)))
     LEFT JOIN prog_manager_query pm ON (((pm.manageable_id = re.id) AND ((pm.manageable_type)::text = replace((aty.name)::text, ' '::text, ''::text)))))
     LEFT JOIN org_join_query org_join ON (((org_join.organizable_id = re.id) AND ((org_join.organizable_type)::text = replace((aty.name)::text, ' '::text, ''::text)) AND (org_join.organizable_id = re.id))))
     LEFT JOIN public.activity_inquiries inq ON (((inq.inquirable_id = re.id) AND ((inq.inquirable_type)::text = replace((aty.name)::text, ' '::text, ''::text)))))
  GROUP BY po.name, re.project_title, aty.name, pm.name, re.event_date, re.state, re.created_at, re.updated_at, re.id;


--
-- Name: recruiter_ratings; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.recruiter_ratings (
    id bigint NOT NULL,
    activity_inquiry_id bigint,
    recommend boolean NOT NULL,
    anonymous boolean DEFAULT false NOT NULL,
    review text,
    score integer NOT NULL,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: recruiter_ratings_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.recruiter_ratings_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: recruiter_ratings_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.recruiter_ratings_id_seq OWNED BY public.recruiter_ratings.id;


--
-- Name: registration_rejections; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.registration_rejections (
    id integer NOT NULL,
    ip text,
    data jsonb DEFAULT '{}'::jsonb
);


--
-- Name: registration_rejections_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.registration_rejections_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: registration_rejections_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.registration_rejections_id_seq OWNED BY public.registration_rejections.id;


--
-- Name: resources; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.resources (
    id integer NOT NULL,
    title text NOT NULL,
    body text,
    website text,
    weight integer DEFAULT 0 NOT NULL,
    image_id text,
    image_filename text,
    image_size integer,
    image_content_type text,
    created_at timestamp without time zone,
    updated_at timestamp without time zone
);


--
-- Name: resources_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.resources_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: resources_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.resources_id_seq OWNED BY public.resources.id;


--
-- Name: role_joins; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.role_joins (
    id bigint NOT NULL,
    role_id bigint,
    rolizable_type character varying,
    rolizable_id bigint,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: role_joins_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.role_joins_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: role_joins_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.role_joins_id_seq OWNED BY public.role_joins.id;


--
-- Name: roles; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.roles (
    id bigint NOT NULL,
    name text,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: roles_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.roles_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: roles_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.roles_id_seq OWNED BY public.roles.id;


--
-- Name: saml_accounts; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.saml_accounts (
    id bigint NOT NULL,
    email character varying,
    first_name character varying,
    last_name character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: saml_accounts_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.saml_accounts_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: saml_accounts_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.saml_accounts_id_seq OWNED BY public.saml_accounts.id;


--
-- Name: schema_migrations; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.schema_migrations (
    version character varying(255) NOT NULL
);


--
-- Name: scopeathons_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.scopeathons_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: scopeathons_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.scopeathons_id_seq OWNED BY public.scopeathons.id;


--
-- Name: security_roles; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.security_roles (
    id bigint NOT NULL,
    name character varying,
    permissions json DEFAULT '{}'::json,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: security_roles_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.security_roles_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: security_roles_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.security_roles_id_seq OWNED BY public.security_roles.id;


--
-- Name: session_images; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.session_images (
    id bigint NOT NULL,
    session_id bigint,
    image_id character varying,
    image_filename character varying,
    image_size character varying,
    image_content_type character varying,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: session_images_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.session_images_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: session_images_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.session_images_id_seq OWNED BY public.session_images.id;


--
-- Name: session_inquiries; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.session_inquiries (
    id bigint NOT NULL,
    session_id bigint NOT NULL,
    user_id bigint NOT NULL,
    interest text,
    time_slots timestamp without time zone[] DEFAULT '{}'::timestamp without time zone[],
    state text,
    scheduled_for timestamp without time zone,
    conference_line_id integer,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    decision_deadline timestamp without time zone,
    archived boolean DEFAULT false,
    reason character varying,
    npo_note character varying
);


--
-- Name: session_inquiries_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.session_inquiries_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: session_inquiries_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.session_inquiries_id_seq OWNED BY public.session_inquiries.id;


--
-- Name: sessions_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.sessions_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: sessions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.sessions_id_seq OWNED BY public.sessions.id;


--
-- Name: settings; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.settings (
    id bigint NOT NULL,
    var character varying NOT NULL,
    value text,
    thing_id integer,
    thing_type character varying(30),
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: settings_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.settings_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: settings_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.settings_id_seq OWNED BY public.settings.id;


--
-- Name: site_identities; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.site_identities (
    id bigint NOT NULL,
    password_digest character varying,
    partner_organization_id bigint,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: site_identities_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.site_identities_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: site_identities_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.site_identities_id_seq OWNED BY public.site_identities.id;


--
-- Name: speed_consultings_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.speed_consultings_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: speed_consultings_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.speed_consultings_id_seq OWNED BY public.speed_consultings.id;


--
-- Name: survey_responses; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.survey_responses (
    id integer NOT NULL,
    created_at timestamp without time zone,
    updated_at timestamp without time zone,
    survey_kind text NOT NULL,
    question_kind text NOT NULL,
    question_index integer NOT NULL,
    question_prompt text NOT NULL,
    question_configuration jsonb,
    response text,
    item_id integer NOT NULL,
    item_type text NOT NULL,
    survey_response_id integer,
    slug text,
    reference_id integer
);


--
-- Name: survey_responses_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.survey_responses_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: survey_responses_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.survey_responses_id_seq OWNED BY public.survey_responses.id;


--
-- Name: taggings; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.taggings (
    id integer NOT NULL,
    tag_id integer,
    taggable_id integer,
    taggable_type character varying(255),
    tagger_id integer,
    tagger_type character varying(255),
    context character varying(128),
    created_at timestamp without time zone
);


--
-- Name: taggings_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.taggings_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: taggings_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.taggings_id_seq OWNED BY public.taggings.id;


--
-- Name: tags; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.tags (
    id integer NOT NULL,
    name character varying(255),
    taggings_count integer DEFAULT 0,
    hidden boolean DEFAULT false
);


--
-- Name: tags_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.tags_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: tags_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.tags_id_seq OWNED BY public.tags.id;


--
-- Name: team_activities_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.team_activities_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: team_activities_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.team_activities_id_seq OWNED BY public.team_activities.id;


--
-- Name: users_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.users_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.users_id_seq OWNED BY public.users.id;


--
-- Name: versions_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.versions_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: versions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.versions_id_seq OWNED BY public.versions.id;


--
-- Name: webinar_adverts; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.webinar_adverts (
    id bigint NOT NULL,
    subject text,
    description text,
    url text,
    start_date date,
    start_time timestamp without time zone,
    market_to character varying[],
    end_time timestamp without time zone,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


--
-- Name: webinar_adverts_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.webinar_adverts_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: webinar_adverts_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.webinar_adverts_id_seq OWNED BY public.webinar_adverts.id;


--
-- Name: active_storage_attachments id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.active_storage_attachments ALTER COLUMN id SET DEFAULT nextval('public.active_storage_attachments_id_seq'::regclass);


--
-- Name: active_storage_blobs id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.active_storage_blobs ALTER COLUMN id SET DEFAULT nextval('public.active_storage_blobs_id_seq'::regclass);


--
-- Name: activity_images id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.activity_images ALTER COLUMN id SET DEFAULT nextval('public.activity_images_id_seq'::regclass);


--
-- Name: activity_inquiries id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.activity_inquiries ALTER COLUMN id SET DEFAULT nextval('public.activity_inquiries_id_seq'::regclass);


--
-- Name: activity_locations id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.activity_locations ALTER COLUMN id SET DEFAULT nextval('public.activity_locations_id_seq'::regclass);


--
-- Name: activity_types id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.activity_types ALTER COLUMN id SET DEFAULT nextval('public.activity_types_id_seq'::regclass);


--
-- Name: admin_banners id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.admin_banners ALTER COLUMN id SET DEFAULT nextval('public.admin_banners_id_seq'::regclass);


--
-- Name: admin_notices id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.admin_notices ALTER COLUMN id SET DEFAULT nextval('public.admin_notices_id_seq'::regclass);


--
-- Name: admin_reports id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.admin_reports ALTER COLUMN id SET DEFAULT nextval('public.admin_reports_id_seq'::regclass);


--
-- Name: admins id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.admins ALTER COLUMN id SET DEFAULT nextval('public.admins_id_seq'::regclass);


--
-- Name: ahoy_events id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.ahoy_events ALTER COLUMN id SET DEFAULT nextval('public.ahoy_events_id_seq'::regclass);


--
-- Name: ahoy_visits id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.ahoy_visits ALTER COLUMN id SET DEFAULT nextval('public.ahoy_visits_id_seq'::regclass);


--
-- Name: announcement_images id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.announcement_images ALTER COLUMN id SET DEFAULT nextval('public.announcement_images_id_seq'::regclass);


--
-- Name: announcements id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.announcements ALTER COLUMN id SET DEFAULT nextval('public.announcements_id_seq'::regclass);


--
-- Name: api_callbacks id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.api_callbacks ALTER COLUMN id SET DEFAULT nextval('public.api_callbacks_id_seq'::regclass);


--
-- Name: api_specs id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.api_specs ALTER COLUMN id SET DEFAULT nextval('public.api_specs_id_seq'::regclass);


--
-- Name: api_users id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.api_users ALTER COLUMN id SET DEFAULT nextval('public.api_users_id_seq'::regclass);


--
-- Name: availabilities id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.availabilities ALTER COLUMN id SET DEFAULT nextval('public.availabilities_id_seq'::regclass);


--
-- Name: blazer_audits id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.blazer_audits ALTER COLUMN id SET DEFAULT nextval('public.blazer_audits_id_seq'::regclass);


--
-- Name: blazer_checks id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.blazer_checks ALTER COLUMN id SET DEFAULT nextval('public.blazer_checks_id_seq'::regclass);


--
-- Name: blazer_dashboard_queries id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.blazer_dashboard_queries ALTER COLUMN id SET DEFAULT nextval('public.blazer_dashboard_queries_id_seq'::regclass);


--
-- Name: blazer_dashboards id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.blazer_dashboards ALTER COLUMN id SET DEFAULT nextval('public.blazer_dashboards_id_seq'::regclass);


--
-- Name: blazer_queries id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.blazer_queries ALTER COLUMN id SET DEFAULT nextval('public.blazer_queries_id_seq'::regclass);


--
-- Name: campaign_users id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.campaign_users ALTER COLUMN id SET DEFAULT nextval('public.campaign_users_id_seq'::regclass);


--
-- Name: campaigns id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.campaigns ALTER COLUMN id SET DEFAULT nextval('public.campaigns_id_seq'::regclass);


--
-- Name: category_joins id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.category_joins ALTER COLUMN id SET DEFAULT nextval('public.category_joins_id_seq'::regclass);


--
-- Name: chats id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.chats ALTER COLUMN id SET DEFAULT nextval('public.chats_id_seq'::regclass);


--
-- Name: checkins id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.checkins ALTER COLUMN id SET DEFAULT nextval('public.checkins_id_seq'::regclass);


--
-- Name: consultant_experiences id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.consultant_experiences ALTER COLUMN id SET DEFAULT nextval('public.consultant_experiences_id_seq'::regclass);


--
-- Name: consultant_profiles id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.consultant_profiles ALTER COLUMN id SET DEFAULT nextval('public.consultant_profiles_id_seq'::regclass);


--
-- Name: consultant_ratings id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.consultant_ratings ALTER COLUMN id SET DEFAULT nextval('public.consultant_ratings_id_seq'::regclass);


--
-- Name: conversions id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.conversions ALTER COLUMN id SET DEFAULT nextval('public.conversions_id_seq'::regclass);


--
-- Name: corporate_recommendations id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.corporate_recommendations ALTER COLUMN id SET DEFAULT nextval('public.corporate_recommendations_id_seq'::regclass);


--
-- Name: cta_marketing_pages id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.cta_marketing_pages ALTER COLUMN id SET DEFAULT nextval('public.cta_marketing_pages_id_seq'::regclass);


--
-- Name: ctas id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.ctas ALTER COLUMN id SET DEFAULT nextval('public.ctas_id_seq'::regclass);


--
-- Name: custom_emails id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.custom_emails ALTER COLUMN id SET DEFAULT nextval('public.custom_emails_id_seq'::regclass);


--
-- Name: custom_projects id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.custom_projects ALTER COLUMN id SET DEFAULT nextval('public.custom_projects_id_seq'::regclass);


--
-- Name: email_blacklists id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.email_blacklists ALTER COLUMN id SET DEFAULT nextval('public.email_blacklists_id_seq'::regclass);


--
-- Name: email_stats id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.email_stats ALTER COLUMN id SET DEFAULT nextval('public.email_stats_id_seq'::regclass);


--
-- Name: email_subscriptions id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.email_subscriptions ALTER COLUMN id SET DEFAULT nextval('public.email_subscriptions_id_seq'::regclass);


--
-- Name: event_recommendations id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.event_recommendations ALTER COLUMN id SET DEFAULT nextval('public.event_recommendations_id_seq'::regclass);


--
-- Name: event_users id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.event_users ALTER COLUMN id SET DEFAULT nextval('public.event_users_id_seq'::regclass);


--
-- Name: favorites id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.favorites ALTER COLUMN id SET DEFAULT nextval('public.favorites_id_seq'::regclass);


--
-- Name: feature_updates id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.feature_updates ALTER COLUMN id SET DEFAULT nextval('public.feature_updates_id_seq'::regclass);


--
-- Name: feedbacks id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.feedbacks ALTER COLUMN id SET DEFAULT nextval('public.feedbacks_id_seq'::regclass);


--
-- Name: how_it_work_marketing_pages id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.how_it_work_marketing_pages ALTER COLUMN id SET DEFAULT nextval('public.how_it_work_marketing_pages_id_seq'::regclass);


--
-- Name: how_it_works id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.how_it_works ALTER COLUMN id SET DEFAULT nextval('public.how_it_works_id_seq'::regclass);


--
-- Name: identities id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.identities ALTER COLUMN id SET DEFAULT nextval('public.identities_id_seq'::regclass);


--
-- Name: impressions id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.impressions ALTER COLUMN id SET DEFAULT nextval('public.impressions_id_seq'::regclass);


--
-- Name: linkedin_connections id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.linkedin_connections ALTER COLUMN id SET DEFAULT nextval('public.linkedin_connections_id_seq'::regclass);


--
-- Name: logins id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.logins ALTER COLUMN id SET DEFAULT nextval('public.logins_id_seq'::regclass);


--
-- Name: logo_images id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.logo_images ALTER COLUMN id SET DEFAULT nextval('public.logo_images_id_seq'::regclass);


--
-- Name: marketing_pages id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.marketing_pages ALTER COLUMN id SET DEFAULT nextval('public.marketing_pages_id_seq'::regclass);


--
-- Name: messages id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.messages ALTER COLUMN id SET DEFAULT nextval('public.messages_id_seq'::regclass);


--
-- Name: multi_weeks id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.multi_weeks ALTER COLUMN id SET DEFAULT nextval('public.multi_weeks_id_seq'::regclass);


--
-- Name: nonprofit_ratings id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.nonprofit_ratings ALTER COLUMN id SET DEFAULT nextval('public.nonprofit_ratings_id_seq'::regclass);


--
-- Name: notes id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.notes ALTER COLUMN id SET DEFAULT nextval('public.notes_id_seq'::regclass);


--
-- Name: notices id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.notices ALTER COLUMN id SET DEFAULT nextval('public.notices_id_seq'::regclass);


--
-- Name: notifications id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.notifications ALTER COLUMN id SET DEFAULT nextval('public.notifications_id_seq'::regclass);


--
-- Name: oauth_access_grants id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.oauth_access_grants ALTER COLUMN id SET DEFAULT nextval('public.oauth_access_grants_id_seq'::regclass);


--
-- Name: oauth_access_tokens id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.oauth_access_tokens ALTER COLUMN id SET DEFAULT nextval('public.oauth_access_tokens_id_seq'::regclass);


--
-- Name: oauth_applications id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.oauth_applications ALTER COLUMN id SET DEFAULT nextval('public.oauth_applications_id_seq'::regclass);


--
-- Name: off_platform_events id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.off_platform_events ALTER COLUMN id SET DEFAULT nextval('public.off_platform_events_id_seq'::regclass);


--
-- Name: onboarding_tabs id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.onboarding_tabs ALTER COLUMN id SET DEFAULT nextval('public.onboarding_tabs_id_seq'::regclass);


--
-- Name: organization_joins id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.organization_joins ALTER COLUMN id SET DEFAULT nextval('public.organization_joins_id_seq'::regclass);


--
-- Name: organizations id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.organizations ALTER COLUMN id SET DEFAULT nextval('public.organizations_id_seq'::regclass);


--
-- Name: partner_organization_organizations id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.partner_organization_organizations ALTER COLUMN id SET DEFAULT nextval('public.partner_organization_organizations_id_seq'::regclass);


--
-- Name: partner_organization_users id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.partner_organization_users ALTER COLUMN id SET DEFAULT nextval('public.partner_organization_users_id_seq'::regclass);


--
-- Name: partner_organizations id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.partner_organizations ALTER COLUMN id SET DEFAULT nextval('public.partner_organizations_id_seq'::regclass);


--
-- Name: probono_marathons id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.probono_marathons ALTER COLUMN id SET DEFAULT nextval('public.probono_marathons_id_seq'::regclass);


--
-- Name: profile_images id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.profile_images ALTER COLUMN id SET DEFAULT nextval('public.profile_images_id_seq'::regclass);


--
-- Name: program_manager_links id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.program_manager_links ALTER COLUMN id SET DEFAULT nextval('public.program_manager_links_id_seq'::regclass);


--
-- Name: project_categories id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_categories ALTER COLUMN id SET DEFAULT nextval('public.project_categories_id_seq'::regclass);


--
-- Name: project_images id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_images ALTER COLUMN id SET DEFAULT nextval('public.project_images_id_seq'::regclass);


--
-- Name: project_inquiries id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_inquiries ALTER COLUMN id SET DEFAULT nextval('public.project_inquiries_id_seq'::regclass);


--
-- Name: project_invites id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_invites ALTER COLUMN id SET DEFAULT nextval('public.project_invites_id_seq'::regclass);


--
-- Name: project_messages id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_messages ALTER COLUMN id SET DEFAULT nextval('public.project_messages_id_seq'::regclass);


--
-- Name: project_recommendations id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_recommendations ALTER COLUMN id SET DEFAULT nextval('public.project_recommendations_id_seq'::regclass);


--
-- Name: project_templates id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_templates ALTER COLUMN id SET DEFAULT nextval('public.project_templates_id_seq'::regclass);


--
-- Name: projects id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.projects ALTER COLUMN id SET DEFAULT nextval('public.projects_id_seq'::regclass);


--
-- Name: recommendation_groups id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.recommendation_groups ALTER COLUMN id SET DEFAULT nextval('public.recommendation_groups_id_seq'::regclass);


--
-- Name: recruiter_ratings id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.recruiter_ratings ALTER COLUMN id SET DEFAULT nextval('public.recruiter_ratings_id_seq'::regclass);


--
-- Name: registration_rejections id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.registration_rejections ALTER COLUMN id SET DEFAULT nextval('public.registration_rejections_id_seq'::regclass);


--
-- Name: resources id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.resources ALTER COLUMN id SET DEFAULT nextval('public.resources_id_seq'::regclass);


--
-- Name: role_joins id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.role_joins ALTER COLUMN id SET DEFAULT nextval('public.role_joins_id_seq'::regclass);


--
-- Name: roles id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.roles ALTER COLUMN id SET DEFAULT nextval('public.roles_id_seq'::regclass);


--
-- Name: saml_accounts id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.saml_accounts ALTER COLUMN id SET DEFAULT nextval('public.saml_accounts_id_seq'::regclass);


--
-- Name: scopeathons id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.scopeathons ALTER COLUMN id SET DEFAULT nextval('public.scopeathons_id_seq'::regclass);


--
-- Name: security_roles id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.security_roles ALTER COLUMN id SET DEFAULT nextval('public.security_roles_id_seq'::regclass);


--
-- Name: session_images id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.session_images ALTER COLUMN id SET DEFAULT nextval('public.session_images_id_seq'::regclass);


--
-- Name: session_inquiries id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.session_inquiries ALTER COLUMN id SET DEFAULT nextval('public.session_inquiries_id_seq'::regclass);


--
-- Name: sessions id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sessions ALTER COLUMN id SET DEFAULT nextval('public.sessions_id_seq'::regclass);


--
-- Name: settings id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.settings ALTER COLUMN id SET DEFAULT nextval('public.settings_id_seq'::regclass);


--
-- Name: site_identities id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.site_identities ALTER COLUMN id SET DEFAULT nextval('public.site_identities_id_seq'::regclass);


--
-- Name: speed_consultings id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.speed_consultings ALTER COLUMN id SET DEFAULT nextval('public.speed_consultings_id_seq'::regclass);


--
-- Name: survey_responses id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.survey_responses ALTER COLUMN id SET DEFAULT nextval('public.survey_responses_id_seq'::regclass);


--
-- Name: taggings id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.taggings ALTER COLUMN id SET DEFAULT nextval('public.taggings_id_seq'::regclass);


--
-- Name: tags id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.tags ALTER COLUMN id SET DEFAULT nextval('public.tags_id_seq'::regclass);


--
-- Name: team_activities id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.team_activities ALTER COLUMN id SET DEFAULT nextval('public.team_activities_id_seq'::regclass);


--
-- Name: users id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.users ALTER COLUMN id SET DEFAULT nextval('public.users_id_seq'::regclass);


--
-- Name: versions id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.versions ALTER COLUMN id SET DEFAULT nextval('public.versions_id_seq'::regclass);


--
-- Name: webinar_adverts id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.webinar_adverts ALTER COLUMN id SET DEFAULT nextval('public.webinar_adverts_id_seq'::regclass);


--
-- Name: active_storage_attachments active_storage_attachments_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.active_storage_attachments
    ADD CONSTRAINT active_storage_attachments_pkey PRIMARY KEY (id);


--
-- Name: active_storage_blobs active_storage_blobs_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.active_storage_blobs
    ADD CONSTRAINT active_storage_blobs_pkey PRIMARY KEY (id);


--
-- Name: activity_images activity_images_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.activity_images
    ADD CONSTRAINT activity_images_pkey PRIMARY KEY (id);


--
-- Name: activity_inquiries activity_inquiries_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.activity_inquiries
    ADD CONSTRAINT activity_inquiries_pkey PRIMARY KEY (id);


--
-- Name: activity_locations activity_locations_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.activity_locations
    ADD CONSTRAINT activity_locations_pkey PRIMARY KEY (id);


--
-- Name: activity_types activity_types_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.activity_types
    ADD CONSTRAINT activity_types_pkey PRIMARY KEY (id);


--
-- Name: admin_banners admin_banners_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.admin_banners
    ADD CONSTRAINT admin_banners_pkey PRIMARY KEY (id);


--
-- Name: admin_notices admin_notices_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.admin_notices
    ADD CONSTRAINT admin_notices_pkey PRIMARY KEY (id);


--
-- Name: admin_reports admin_reports_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.admin_reports
    ADD CONSTRAINT admin_reports_pkey PRIMARY KEY (id);


--
-- Name: admins admins_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.admins
    ADD CONSTRAINT admins_pkey PRIMARY KEY (id);


--
-- Name: ahoy_events ahoy_events_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.ahoy_events
    ADD CONSTRAINT ahoy_events_pkey PRIMARY KEY (id);


--
-- Name: ahoy_visits ahoy_visits_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.ahoy_visits
    ADD CONSTRAINT ahoy_visits_pkey PRIMARY KEY (id);


--
-- Name: announcement_images announcement_images_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.announcement_images
    ADD CONSTRAINT announcement_images_pkey PRIMARY KEY (id);


--
-- Name: announcements announcements_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.announcements
    ADD CONSTRAINT announcements_pkey PRIMARY KEY (id);


--
-- Name: api_callbacks api_callbacks_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.api_callbacks
    ADD CONSTRAINT api_callbacks_pkey PRIMARY KEY (id);


--
-- Name: api_specs api_specs_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.api_specs
    ADD CONSTRAINT api_specs_pkey PRIMARY KEY (id);


--
-- Name: api_users api_users_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.api_users
    ADD CONSTRAINT api_users_pkey PRIMARY KEY (id);


--
-- Name: ar_internal_metadata ar_internal_metadata_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.ar_internal_metadata
    ADD CONSTRAINT ar_internal_metadata_pkey PRIMARY KEY (key);


--
-- Name: availabilities availabilities_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.availabilities
    ADD CONSTRAINT availabilities_pkey PRIMARY KEY (id);


--
-- Name: blazer_audits blazer_audits_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.blazer_audits
    ADD CONSTRAINT blazer_audits_pkey PRIMARY KEY (id);


--
-- Name: blazer_checks blazer_checks_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.blazer_checks
    ADD CONSTRAINT blazer_checks_pkey PRIMARY KEY (id);


--
-- Name: blazer_dashboard_queries blazer_dashboard_queries_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.blazer_dashboard_queries
    ADD CONSTRAINT blazer_dashboard_queries_pkey PRIMARY KEY (id);


--
-- Name: blazer_dashboards blazer_dashboards_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.blazer_dashboards
    ADD CONSTRAINT blazer_dashboards_pkey PRIMARY KEY (id);


--
-- Name: blazer_queries blazer_queries_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.blazer_queries
    ADD CONSTRAINT blazer_queries_pkey PRIMARY KEY (id);


--
-- Name: campaign_users campaign_users_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.campaign_users
    ADD CONSTRAINT campaign_users_pkey PRIMARY KEY (id);


--
-- Name: campaigns campaigns_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.campaigns
    ADD CONSTRAINT campaigns_pkey PRIMARY KEY (id);


--
-- Name: category_joins category_joins_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.category_joins
    ADD CONSTRAINT category_joins_pkey PRIMARY KEY (id);


--
-- Name: chats chats_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.chats
    ADD CONSTRAINT chats_pkey PRIMARY KEY (id);


--
-- Name: checkins checkins_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.checkins
    ADD CONSTRAINT checkins_pkey PRIMARY KEY (id);


--
-- Name: consultant_experiences consultant_experiences_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.consultant_experiences
    ADD CONSTRAINT consultant_experiences_pkey PRIMARY KEY (id);


--
-- Name: consultant_profiles consultant_profiles_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.consultant_profiles
    ADD CONSTRAINT consultant_profiles_pkey PRIMARY KEY (id);


--
-- Name: consultant_ratings consultant_ratings_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.consultant_ratings
    ADD CONSTRAINT consultant_ratings_pkey PRIMARY KEY (id);


--
-- Name: conversions conversions_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.conversions
    ADD CONSTRAINT conversions_pkey PRIMARY KEY (id);


--
-- Name: corporate_recommendations corporate_recommendations_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.corporate_recommendations
    ADD CONSTRAINT corporate_recommendations_pkey PRIMARY KEY (id);


--
-- Name: cta_marketing_pages cta_marketing_pages_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.cta_marketing_pages
    ADD CONSTRAINT cta_marketing_pages_pkey PRIMARY KEY (id);


--
-- Name: ctas ctas_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.ctas
    ADD CONSTRAINT ctas_pkey PRIMARY KEY (id);


--
-- Name: custom_emails custom_emails_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.custom_emails
    ADD CONSTRAINT custom_emails_pkey PRIMARY KEY (id);


--
-- Name: custom_projects custom_projects_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.custom_projects
    ADD CONSTRAINT custom_projects_pkey PRIMARY KEY (id);


--
-- Name: email_blacklists email_blacklists_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.email_blacklists
    ADD CONSTRAINT email_blacklists_pkey PRIMARY KEY (id);


--
-- Name: email_stats email_stats_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.email_stats
    ADD CONSTRAINT email_stats_pkey PRIMARY KEY (id);


--
-- Name: email_subscriptions email_subscriptions_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.email_subscriptions
    ADD CONSTRAINT email_subscriptions_pkey PRIMARY KEY (id);


--
-- Name: event_recommendations event_recommendations_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.event_recommendations
    ADD CONSTRAINT event_recommendations_pkey PRIMARY KEY (id);


--
-- Name: event_users event_users_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.event_users
    ADD CONSTRAINT event_users_pkey PRIMARY KEY (id);


--
-- Name: favorites favorites_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.favorites
    ADD CONSTRAINT favorites_pkey PRIMARY KEY (id);


--
-- Name: feature_updates feature_updates_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.feature_updates
    ADD CONSTRAINT feature_updates_pkey PRIMARY KEY (id);


--
-- Name: feedbacks feedbacks_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.feedbacks
    ADD CONSTRAINT feedbacks_pkey PRIMARY KEY (id);


--
-- Name: how_it_work_marketing_pages how_it_work_marketing_pages_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.how_it_work_marketing_pages
    ADD CONSTRAINT how_it_work_marketing_pages_pkey PRIMARY KEY (id);


--
-- Name: how_it_works how_it_works_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.how_it_works
    ADD CONSTRAINT how_it_works_pkey PRIMARY KEY (id);


--
-- Name: identities identities_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.identities
    ADD CONSTRAINT identities_pkey PRIMARY KEY (id);


--
-- Name: impressions impressions_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.impressions
    ADD CONSTRAINT impressions_pkey PRIMARY KEY (id);


--
-- Name: linkedin_connections linkedin_connections_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.linkedin_connections
    ADD CONSTRAINT linkedin_connections_pkey PRIMARY KEY (id);


--
-- Name: logins logins_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.logins
    ADD CONSTRAINT logins_pkey PRIMARY KEY (id);


--
-- Name: logo_images logo_images_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.logo_images
    ADD CONSTRAINT logo_images_pkey PRIMARY KEY (id);


--
-- Name: marketing_pages marketing_pages_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.marketing_pages
    ADD CONSTRAINT marketing_pages_pkey PRIMARY KEY (id);


--
-- Name: messages messages_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.messages
    ADD CONSTRAINT messages_pkey PRIMARY KEY (id);


--
-- Name: multi_weeks multi_weeks_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.multi_weeks
    ADD CONSTRAINT multi_weeks_pkey PRIMARY KEY (id);


--
-- Name: nonprofit_ratings nonprofit_ratings_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.nonprofit_ratings
    ADD CONSTRAINT nonprofit_ratings_pkey PRIMARY KEY (id);


--
-- Name: notes notes_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.notes
    ADD CONSTRAINT notes_pkey PRIMARY KEY (id);


--
-- Name: notices notices_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.notices
    ADD CONSTRAINT notices_pkey PRIMARY KEY (id);


--
-- Name: notifications notifications_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.notifications
    ADD CONSTRAINT notifications_pkey PRIMARY KEY (id);


--
-- Name: oauth_access_grants oauth_access_grants_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.oauth_access_grants
    ADD CONSTRAINT oauth_access_grants_pkey PRIMARY KEY (id);


--
-- Name: oauth_access_tokens oauth_access_tokens_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.oauth_access_tokens
    ADD CONSTRAINT oauth_access_tokens_pkey PRIMARY KEY (id);


--
-- Name: oauth_applications oauth_applications_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.oauth_applications
    ADD CONSTRAINT oauth_applications_pkey PRIMARY KEY (id);


--
-- Name: off_platform_events off_platform_events_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.off_platform_events
    ADD CONSTRAINT off_platform_events_pkey PRIMARY KEY (id);


--
-- Name: onboarding_tabs onboarding_tabs_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.onboarding_tabs
    ADD CONSTRAINT onboarding_tabs_pkey PRIMARY KEY (id);


--
-- Name: organization_joins organization_joins_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.organization_joins
    ADD CONSTRAINT organization_joins_pkey PRIMARY KEY (id);


--
-- Name: organizations organizations_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.organizations
    ADD CONSTRAINT organizations_pkey PRIMARY KEY (id);


--
-- Name: partner_organization_organizations partner_organization_organizations_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.partner_organization_organizations
    ADD CONSTRAINT partner_organization_organizations_pkey PRIMARY KEY (id);


--
-- Name: partner_organization_users partner_organization_users_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.partner_organization_users
    ADD CONSTRAINT partner_organization_users_pkey PRIMARY KEY (id);


--
-- Name: partner_organizations partner_organizations_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.partner_organizations
    ADD CONSTRAINT partner_organizations_pkey PRIMARY KEY (id);


--
-- Name: probono_marathons probono_marathons_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.probono_marathons
    ADD CONSTRAINT probono_marathons_pkey PRIMARY KEY (id);


--
-- Name: profile_images profile_images_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.profile_images
    ADD CONSTRAINT profile_images_pkey PRIMARY KEY (id);


--
-- Name: program_manager_links program_manager_links_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.program_manager_links
    ADD CONSTRAINT program_manager_links_pkey PRIMARY KEY (id);


--
-- Name: project_categories project_categories_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_categories
    ADD CONSTRAINT project_categories_pkey PRIMARY KEY (id);


--
-- Name: project_images project_images_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_images
    ADD CONSTRAINT project_images_pkey PRIMARY KEY (id);


--
-- Name: project_invites project_invites_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_invites
    ADD CONSTRAINT project_invites_pkey PRIMARY KEY (id);


--
-- Name: project_messages project_messages_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_messages
    ADD CONSTRAINT project_messages_pkey PRIMARY KEY (id);


--
-- Name: project_recommendations project_recommendations_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_recommendations
    ADD CONSTRAINT project_recommendations_pkey PRIMARY KEY (id);


--
-- Name: project_templates project_templates_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_templates
    ADD CONSTRAINT project_templates_pkey PRIMARY KEY (id);


--
-- Name: project_inquiries project_users_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_inquiries
    ADD CONSTRAINT project_users_pkey PRIMARY KEY (id);


--
-- Name: projects projects_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.projects
    ADD CONSTRAINT projects_pkey PRIMARY KEY (id);


--
-- Name: recommendation_groups recommendation_groups_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.recommendation_groups
    ADD CONSTRAINT recommendation_groups_pkey PRIMARY KEY (id);


--
-- Name: recruiter_ratings recruiter_ratings_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.recruiter_ratings
    ADD CONSTRAINT recruiter_ratings_pkey PRIMARY KEY (id);


--
-- Name: registration_rejections registration_rejections_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.registration_rejections
    ADD CONSTRAINT registration_rejections_pkey PRIMARY KEY (id);


--
-- Name: resources resources_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.resources
    ADD CONSTRAINT resources_pkey PRIMARY KEY (id);


--
-- Name: role_joins role_joins_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.role_joins
    ADD CONSTRAINT role_joins_pkey PRIMARY KEY (id);


--
-- Name: roles roles_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.roles
    ADD CONSTRAINT roles_pkey PRIMARY KEY (id);


--
-- Name: saml_accounts saml_accounts_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.saml_accounts
    ADD CONSTRAINT saml_accounts_pkey PRIMARY KEY (id);


--
-- Name: scopeathons scopeathons_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.scopeathons
    ADD CONSTRAINT scopeathons_pkey PRIMARY KEY (id);


--
-- Name: security_roles security_roles_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.security_roles
    ADD CONSTRAINT security_roles_pkey PRIMARY KEY (id);


--
-- Name: session_images session_images_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.session_images
    ADD CONSTRAINT session_images_pkey PRIMARY KEY (id);


--
-- Name: session_inquiries session_inquiries_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.session_inquiries
    ADD CONSTRAINT session_inquiries_pkey PRIMARY KEY (id);


--
-- Name: sessions sessions_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sessions
    ADD CONSTRAINT sessions_pkey PRIMARY KEY (id);


--
-- Name: settings settings_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.settings
    ADD CONSTRAINT settings_pkey PRIMARY KEY (id);


--
-- Name: site_identities site_identities_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.site_identities
    ADD CONSTRAINT site_identities_pkey PRIMARY KEY (id);


--
-- Name: speed_consultings speed_consultings_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.speed_consultings
    ADD CONSTRAINT speed_consultings_pkey PRIMARY KEY (id);


--
-- Name: survey_responses survey_responses_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.survey_responses
    ADD CONSTRAINT survey_responses_pkey PRIMARY KEY (id);


--
-- Name: taggings taggings_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.taggings
    ADD CONSTRAINT taggings_pkey PRIMARY KEY (id);


--
-- Name: tags tags_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.tags
    ADD CONSTRAINT tags_pkey PRIMARY KEY (id);


--
-- Name: team_activities team_activities_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.team_activities
    ADD CONSTRAINT team_activities_pkey PRIMARY KEY (id);


--
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- Name: versions versions_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.versions
    ADD CONSTRAINT versions_pkey PRIMARY KEY (id);


--
-- Name: webinar_adverts webinar_adverts_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.webinar_adverts
    ADD CONSTRAINT webinar_adverts_pkey PRIMARY KEY (id);


--
-- Name: admin_and_manageable; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX admin_and_manageable ON public.program_manager_links USING btree (admin_id, manageable_id, manageable_type);


--
-- Name: controlleraction_ip_index; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX controlleraction_ip_index ON public.impressions USING btree (controller_name, action_name, ip_address);


--
-- Name: controlleraction_request_index; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX controlleraction_request_index ON public.impressions USING btree (controller_name, action_name, request_hash);


--
-- Name: controlleraction_session_index; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX controlleraction_session_index ON public.impressions USING btree (controller_name, action_name, session_hash);


--
-- Name: idx_orgs_on_identification_number_and_identification_authority; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX idx_orgs_on_identification_number_and_identification_authority ON public.organizations USING btree (identification_number, identification_authority) WHERE (identification_number IS NOT NULL);


--
-- Name: impressionable_type_message_index; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX impressionable_type_message_index ON public.impressions USING btree (impressionable_type, message, impressionable_id);


--
-- Name: index_active_storage_attachments_on_blob_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_active_storage_attachments_on_blob_id ON public.active_storage_attachments USING btree (blob_id);


--
-- Name: index_active_storage_attachments_uniqueness; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_active_storage_attachments_uniqueness ON public.active_storage_attachments USING btree (record_type, record_id, name, blob_id);


--
-- Name: index_active_storage_blobs_on_key; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_active_storage_blobs_on_key ON public.active_storage_blobs USING btree (key);


--
-- Name: index_activity_images_on_imageable_type_and_imageable_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_activity_images_on_imageable_type_and_imageable_id ON public.activity_images USING btree (imageable_type, imageable_id);


--
-- Name: index_activity_inquiries_on_inquirable_type_and_inquirable_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_activity_inquiries_on_inquirable_type_and_inquirable_id ON public.activity_inquiries USING btree (inquirable_type, inquirable_id);


--
-- Name: index_activity_inquiries_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_activity_inquiries_on_user_id ON public.activity_inquiries USING btree (user_id);


--
-- Name: index_admin_reports_on_admin_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_admin_reports_on_admin_id ON public.admin_reports USING btree (admin_id);


--
-- Name: index_admins_on_uid; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_admins_on_uid ON public.admins USING btree (uid);


--
-- Name: index_ahoy_events_on_name_and_time; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_ahoy_events_on_name_and_time ON public.ahoy_events USING btree (name, "time");


--
-- Name: index_ahoy_events_on_properties; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_ahoy_events_on_properties ON public.ahoy_events USING gin (properties jsonb_path_ops);


--
-- Name: index_ahoy_events_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_ahoy_events_on_user_id ON public.ahoy_events USING btree (user_id);


--
-- Name: index_ahoy_events_on_visit_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_ahoy_events_on_visit_id ON public.ahoy_events USING btree (visit_id);


--
-- Name: index_ahoy_visits_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_ahoy_visits_on_user_id ON public.ahoy_visits USING btree (user_id);


--
-- Name: index_ahoy_visits_on_visit_token; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_ahoy_visits_on_visit_token ON public.ahoy_visits USING btree (visit_token);


--
-- Name: index_announcement_images_on_imageable_type_and_imageable_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_announcement_images_on_imageable_type_and_imageable_id ON public.announcement_images USING btree (imageable_type, imageable_id);


--
-- Name: index_api_callbacks_on_partner_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_api_callbacks_on_partner_organization_id ON public.api_callbacks USING btree (partner_organization_id);


--
-- Name: index_api_specs_on_partner_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_api_specs_on_partner_organization_id ON public.api_specs USING btree (partner_organization_id);


--
-- Name: index_api_users_on_name; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_api_users_on_name ON public.api_users USING btree (name);


--
-- Name: index_availabilities_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_availabilities_on_user_id ON public.availabilities USING btree (user_id);


--
-- Name: index_blazer_audits_on_query_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_blazer_audits_on_query_id ON public.blazer_audits USING btree (query_id);


--
-- Name: index_blazer_audits_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_blazer_audits_on_user_id ON public.blazer_audits USING btree (user_id);


--
-- Name: index_blazer_checks_on_creator_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_blazer_checks_on_creator_id ON public.blazer_checks USING btree (creator_id);


--
-- Name: index_blazer_checks_on_query_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_blazer_checks_on_query_id ON public.blazer_checks USING btree (query_id);


--
-- Name: index_blazer_dashboard_queries_on_dashboard_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_blazer_dashboard_queries_on_dashboard_id ON public.blazer_dashboard_queries USING btree (dashboard_id);


--
-- Name: index_blazer_dashboard_queries_on_query_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_blazer_dashboard_queries_on_query_id ON public.blazer_dashboard_queries USING btree (query_id);


--
-- Name: index_blazer_dashboards_on_creator_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_blazer_dashboards_on_creator_id ON public.blazer_dashboards USING btree (creator_id);


--
-- Name: index_blazer_queries_on_creator_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_blazer_queries_on_creator_id ON public.blazer_queries USING btree (creator_id);


--
-- Name: index_campaign_users_on_campaign_id_and_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_campaign_users_on_campaign_id_and_user_id ON public.campaign_users USING btree (campaign_id, user_id);


--
-- Name: index_campaigns_on_slug; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_campaigns_on_slug ON public.campaigns USING btree (slug);


--
-- Name: index_category_joins_on_categorizable_type_and_categorizable_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_category_joins_on_categorizable_type_and_categorizable_id ON public.category_joins USING btree (categorizable_type, categorizable_id);


--
-- Name: index_category_joins_on_project_category_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_category_joins_on_project_category_id ON public.category_joins USING btree (project_category_id);


--
-- Name: index_chats_on_chattable_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_chats_on_chattable_id ON public.chats USING btree (chattable_id);


--
-- Name: index_checkins_on_kind; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_checkins_on_kind ON public.checkins USING btree (kind);


--
-- Name: index_checkins_on_project_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_checkins_on_project_id ON public.checkins USING btree (project_id);


--
-- Name: index_checkins_on_status; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_checkins_on_status ON public.checkins USING btree (status);


--
-- Name: index_checkins_on_token; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_checkins_on_token ON public.checkins USING btree (token);


--
-- Name: index_checkins_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_checkins_on_user_id ON public.checkins USING btree (user_id);


--
-- Name: index_consultant_experiences_on_consultant_profile_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_consultant_experiences_on_consultant_profile_id ON public.consultant_experiences USING btree (consultant_profile_id);


--
-- Name: index_consultant_profiles_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_consultant_profiles_on_user_id ON public.consultant_profiles USING btree (user_id);


--
-- Name: index_consultant_ratings_on_project_inquiry_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_consultant_ratings_on_project_inquiry_id ON public.consultant_ratings USING btree (project_inquiry_id);


--
-- Name: index_corporate_recommendations_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_corporate_recommendations_on_user_id ON public.corporate_recommendations USING btree (user_id);


--
-- Name: index_cta_marketing_pages_on_cta_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_cta_marketing_pages_on_cta_id ON public.cta_marketing_pages USING btree (cta_id);


--
-- Name: index_cta_marketing_pages_on_marketing_page_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_cta_marketing_pages_on_marketing_page_id ON public.cta_marketing_pages USING btree (marketing_page_id);


--
-- Name: index_custom_projects_on_activity_location_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_custom_projects_on_activity_location_id ON public.custom_projects USING btree (activity_location_id);


--
-- Name: index_custom_projects_on_activity_type_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_custom_projects_on_activity_type_id ON public.custom_projects USING btree (activity_type_id);


--
-- Name: index_custom_projects_on_partner_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_custom_projects_on_partner_organization_id ON public.custom_projects USING btree (partner_organization_id);


--
-- Name: index_email_stats_on_partner_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_email_stats_on_partner_organization_id ON public.email_stats USING btree (partner_organization_id);


--
-- Name: index_email_subscriptions_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_email_subscriptions_on_user_id ON public.email_subscriptions USING btree (user_id);


--
-- Name: index_event_recommendations_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_event_recommendations_on_user_id ON public.event_recommendations USING btree (user_id);


--
-- Name: index_event_users_on_off_platform_event_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_event_users_on_off_platform_event_id ON public.event_users USING btree (off_platform_event_id);


--
-- Name: index_event_users_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_event_users_on_user_id ON public.event_users USING btree (user_id);


--
-- Name: index_favorites_on_favoritable_type_and_favoritable_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_favorites_on_favoritable_type_and_favoritable_id ON public.favorites USING btree (favoritable_type, favoritable_id);


--
-- Name: index_favorites_on_project_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_favorites_on_project_id ON public.favorites USING btree (project_id);


--
-- Name: index_favorites_on_project_id_and_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_favorites_on_project_id_and_user_id ON public.favorites USING btree (project_id, user_id);


--
-- Name: index_favorites_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_favorites_on_user_id ON public.favorites USING btree (user_id);


--
-- Name: index_favorites_on_user_id_and_project_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_favorites_on_user_id_and_project_id ON public.favorites USING btree (user_id, project_id);


--
-- Name: index_feature_updates_on_admin_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_feature_updates_on_admin_id ON public.feature_updates USING btree (admin_id);


--
-- Name: index_feedbacks_on_admin_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_feedbacks_on_admin_id ON public.feedbacks USING btree (admin_id);


--
-- Name: index_feedbacks_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_feedbacks_on_user_id ON public.feedbacks USING btree (user_id);


--
-- Name: index_how_it_work_marketing_pages_on_how_it_work_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_how_it_work_marketing_pages_on_how_it_work_id ON public.how_it_work_marketing_pages USING btree (how_it_work_id);


--
-- Name: index_how_it_work_marketing_pages_on_marketing_page_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_how_it_work_marketing_pages_on_marketing_page_id ON public.how_it_work_marketing_pages USING btree (marketing_page_id);


--
-- Name: index_identities_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_identities_on_user_id ON public.identities USING btree (user_id);


--
-- Name: index_impressions_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_impressions_on_user_id ON public.impressions USING btree (user_id);


--
-- Name: index_linkedin_connections_on_uid; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_linkedin_connections_on_uid ON public.linkedin_connections USING btree (uid);


--
-- Name: index_linkedin_connections_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_linkedin_connections_on_user_id ON public.linkedin_connections USING btree (user_id);


--
-- Name: index_logins_on_device_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_logins_on_device_id ON public.logins USING btree (device_id);


--
-- Name: index_logins_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_logins_on_user_id ON public.logins USING btree (user_id);


--
-- Name: index_logo_images_on_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_logo_images_on_organization_id ON public.logo_images USING btree (organization_id);


--
-- Name: index_messages_on_chat_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_messages_on_chat_id ON public.messages USING btree (chat_id);


--
-- Name: index_messages_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_messages_on_user_id ON public.messages USING btree (user_id);


--
-- Name: index_multi_weeks_on_activity_location_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_multi_weeks_on_activity_location_id ON public.multi_weeks USING btree (activity_location_id);


--
-- Name: index_multi_weeks_on_activity_type_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_multi_weeks_on_activity_type_id ON public.multi_weeks USING btree (activity_type_id);


--
-- Name: index_multi_weeks_on_partner_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_multi_weeks_on_partner_organization_id ON public.multi_weeks USING btree (partner_organization_id);


--
-- Name: index_nonprofit_ratings_on_project_inquiry_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_nonprofit_ratings_on_project_inquiry_id ON public.nonprofit_ratings USING btree (project_inquiry_id);


--
-- Name: index_notes_on_notable_id_and_notable_type; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_notes_on_notable_id_and_notable_type ON public.notes USING btree (notable_id, notable_type);


--
-- Name: index_notices_on_notifiable_type_and_notifiable_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_notices_on_notifiable_type_and_notifiable_id ON public.notices USING btree (notifiable_type, notifiable_id);


--
-- Name: index_notices_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_notices_on_user_id ON public.notices USING btree (user_id);


--
-- Name: index_notifications_on_email; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_notifications_on_email ON public.notifications USING btree (email);


--
-- Name: index_notifications_on_enqueued_at; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_notifications_on_enqueued_at ON public.notifications USING btree (enqueued_at);


--
-- Name: index_notifications_on_id_and_message_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_notifications_on_id_and_message_id ON public.notifications USING btree (id, message_id);


--
-- Name: index_notifications_on_kind; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_notifications_on_kind ON public.notifications USING btree (kind);


--
-- Name: index_notifications_on_notifiable_id_and_notifiable_type; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_notifications_on_notifiable_id_and_notifiable_type ON public.notifications USING btree (notifiable_id, notifiable_type);


--
-- Name: index_notifications_on_processed; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_notifications_on_processed ON public.notifications USING btree (processed);


--
-- Name: index_oauth_access_grants_on_token; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_oauth_access_grants_on_token ON public.oauth_access_grants USING btree (token);


--
-- Name: index_oauth_access_tokens_on_refresh_token; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_oauth_access_tokens_on_refresh_token ON public.oauth_access_tokens USING btree (refresh_token);


--
-- Name: index_oauth_access_tokens_on_resource_owner_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_oauth_access_tokens_on_resource_owner_id ON public.oauth_access_tokens USING btree (resource_owner_id);


--
-- Name: index_oauth_access_tokens_on_token; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_oauth_access_tokens_on_token ON public.oauth_access_tokens USING btree (token);


--
-- Name: index_oauth_applications_on_owner_id_and_owner_type; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_oauth_applications_on_owner_id_and_owner_type ON public.oauth_applications USING btree (owner_id, owner_type);


--
-- Name: index_oauth_applications_on_uid; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_oauth_applications_on_uid ON public.oauth_applications USING btree (uid);


--
-- Name: index_ope_pc_on_event_id; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_ope_pc_on_event_id ON public.off_platform_events_project_categories USING btree (off_platform_event_id, project_category_id);


--
-- Name: index_organization_joins_on_organizable_type_and_organizable_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_organization_joins_on_organizable_type_and_organizable_id ON public.organization_joins USING btree (organizable_type, organizable_id);


--
-- Name: index_organization_joins_on_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_organization_joins_on_organization_id ON public.organization_joins USING btree (organization_id);


--
-- Name: index_organizations_on_issue_area; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_organizations_on_issue_area ON public.organizations USING btree (issue_area);


--
-- Name: index_organizations_on_sponsor_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_organizations_on_sponsor_id ON public.organizations USING btree (sponsor_id);


--
-- Name: index_organizations_on_state; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_organizations_on_state ON public.organizations USING btree (state);


--
-- Name: index_partner_organization_organizations; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_partner_organization_organizations ON public.partner_organization_organizations USING btree (partner_organization_id);


--
-- Name: index_partner_organization_organizations_on_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_partner_organization_organizations_on_organization_id ON public.partner_organization_organizations USING btree (organization_id);


--
-- Name: index_partner_organization_users_on_partner_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_partner_organization_users_on_partner_organization_id ON public.partner_organization_users USING btree (partner_organization_id);


--
-- Name: index_partner_organization_users_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_partner_organization_users_on_user_id ON public.partner_organization_users USING btree (user_id);


--
-- Name: index_partner_organizations_on_id_and_slug; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_partner_organizations_on_id_and_slug ON public.partner_organizations USING btree (id, slug);


--
-- Name: index_partner_organizations_on_slug; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_partner_organizations_on_slug ON public.partner_organizations USING btree (slug);


--
-- Name: index_partner_organizations_on_slug_and_alt_slug; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_partner_organizations_on_slug_and_alt_slug ON public.partner_organizations USING btree (slug, alt_slug);


--
-- Name: index_probono_marathons_on_activity_location_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_probono_marathons_on_activity_location_id ON public.probono_marathons USING btree (activity_location_id);


--
-- Name: index_probono_marathons_on_activity_type_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_probono_marathons_on_activity_type_id ON public.probono_marathons USING btree (activity_type_id);


--
-- Name: index_profile_images_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_profile_images_on_user_id ON public.profile_images USING btree (user_id);


--
-- Name: index_program_manager_links_on_admin_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_program_manager_links_on_admin_id ON public.program_manager_links USING btree (admin_id);


--
-- Name: index_project_images_on_file_id; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_project_images_on_file_id ON public.project_images USING btree (file_id);


--
-- Name: index_project_images_on_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_project_images_on_organization_id ON public.project_images USING btree (organization_id);


--
-- Name: index_project_inquiries_on_project_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_project_inquiries_on_project_id ON public.project_inquiries USING btree (project_id);


--
-- Name: index_project_inquiries_on_state; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_project_inquiries_on_state ON public.project_inquiries USING btree (state);


--
-- Name: index_project_inquiries_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_project_inquiries_on_user_id ON public.project_inquiries USING btree (user_id);


--
-- Name: index_project_inquiries_on_user_id_and_project_id; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_project_inquiries_on_user_id_and_project_id ON public.project_inquiries USING btree (user_id, project_id);


--
-- Name: index_project_messages_on_from_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_project_messages_on_from_user_id ON public.project_messages USING btree (from_user_id);


--
-- Name: index_project_messages_on_project_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_project_messages_on_project_id ON public.project_messages USING btree (project_id);


--
-- Name: index_project_messages_on_project_inquiry_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_project_messages_on_project_inquiry_id ON public.project_messages USING btree (project_inquiry_id);


--
-- Name: index_project_messages_on_to_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_project_messages_on_to_user_id ON public.project_messages USING btree (to_user_id);


--
-- Name: index_project_recommendations_on_recommendation_group_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_project_recommendations_on_recommendation_group_id ON public.project_recommendations USING btree (recommendation_group_id);


--
-- Name: index_project_recommendations_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_project_recommendations_on_user_id ON public.project_recommendations USING btree (user_id);


--
-- Name: index_project_recommendations_on_user_id_and_project_id; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_project_recommendations_on_user_id_and_project_id ON public.project_recommendations USING btree (user_id, project_id);


--
-- Name: index_projects_on_image_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_projects_on_image_id ON public.projects USING btree (image_id);


--
-- Name: index_projects_on_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_projects_on_organization_id ON public.projects USING btree (organization_id);


--
-- Name: index_projects_on_partner_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_projects_on_partner_organization_id ON public.projects USING btree (partner_organization_id);


--
-- Name: index_projects_on_project_category_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_projects_on_project_category_id ON public.projects USING btree (project_category_id);


--
-- Name: index_projects_on_project_inquiries_count_and_updated_at; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_projects_on_project_inquiries_count_and_updated_at ON public.projects USING btree (project_inquiries_count, updated_at DESC);


--
-- Name: index_projects_on_searchable; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_projects_on_searchable ON public.projects USING gin (searchable);


--
-- Name: index_projects_on_state; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_projects_on_state ON public.projects USING btree (state);


--
-- Name: index_projects_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_projects_on_user_id ON public.projects USING btree (user_id);


--
-- Name: index_recommendation_groups_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_recommendation_groups_on_user_id ON public.recommendation_groups USING btree (user_id);


--
-- Name: index_recruiter_ratings_on_activity_inquiry_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_recruiter_ratings_on_activity_inquiry_id ON public.recruiter_ratings USING btree (activity_inquiry_id);


--
-- Name: index_role_joins_on_role_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_role_joins_on_role_id ON public.role_joins USING btree (role_id);


--
-- Name: index_role_joins_on_rolizable_type_and_rolizable_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_role_joins_on_rolizable_type_and_rolizable_id ON public.role_joins USING btree (rolizable_type, rolizable_id);


--
-- Name: index_scopeathons_on_activity_location_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_scopeathons_on_activity_location_id ON public.scopeathons USING btree (activity_location_id);


--
-- Name: index_scopeathons_on_activity_type_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_scopeathons_on_activity_type_id ON public.scopeathons USING btree (activity_type_id);


--
-- Name: index_session_images_on_session_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_session_images_on_session_id ON public.session_images USING btree (session_id);


--
-- Name: index_session_inquiries_on_session_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_session_inquiries_on_session_id ON public.session_inquiries USING btree (session_id);


--
-- Name: index_session_inquiries_on_user_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_session_inquiries_on_user_id ON public.session_inquiries USING btree (user_id);


--
-- Name: index_sessions_on_consultant_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_sessions_on_consultant_id ON public.sessions USING btree (consultant_id);


--
-- Name: index_sessions_on_nonprofit_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_sessions_on_nonprofit_id ON public.sessions USING btree (nonprofit_id);


--
-- Name: index_sessions_on_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_sessions_on_organization_id ON public.sessions USING btree (organization_id);


--
-- Name: index_sessions_on_partner_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_sessions_on_partner_organization_id ON public.sessions USING btree (partner_organization_id);


--
-- Name: index_sessions_on_project_category_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_sessions_on_project_category_id ON public.sessions USING btree (project_category_id);


--
-- Name: index_sessions_on_searchable; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_sessions_on_searchable ON public.sessions USING gin (searchable);


--
-- Name: index_sessions_on_state; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_sessions_on_state ON public.sessions USING btree (state);


--
-- Name: index_settings_on_thing_type_and_thing_id_and_var; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_settings_on_thing_type_and_thing_id_and_var ON public.settings USING btree (thing_type, thing_id, var);


--
-- Name: index_site_identities_on_partner_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_site_identities_on_partner_organization_id ON public.site_identities USING btree (partner_organization_id);


--
-- Name: index_speed_consultings_on_activity_location_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_speed_consultings_on_activity_location_id ON public.speed_consultings USING btree (activity_location_id);


--
-- Name: index_speed_consultings_on_activity_type_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_speed_consultings_on_activity_type_id ON public.speed_consultings USING btree (activity_type_id);


--
-- Name: index_survey_responses_on_item_type_and_item_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_survey_responses_on_item_type_and_item_id ON public.survey_responses USING btree (item_type, item_id);


--
-- Name: index_survey_responses_on_reference_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_survey_responses_on_reference_id ON public.survey_responses USING btree (reference_id);


--
-- Name: index_survey_responses_on_slug; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_survey_responses_on_slug ON public.survey_responses USING btree (slug);


--
-- Name: index_survey_responses_on_survey_kind; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_survey_responses_on_survey_kind ON public.survey_responses USING btree (survey_kind);


--
-- Name: index_survey_responses_on_survey_response_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_survey_responses_on_survey_response_id ON public.survey_responses USING btree (survey_response_id);


--
-- Name: index_taggings_on_context; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_taggings_on_context ON public.taggings USING btree (context);


--
-- Name: index_taggings_on_tag_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_taggings_on_tag_id ON public.taggings USING btree (tag_id);


--
-- Name: index_taggings_on_taggable_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_taggings_on_taggable_id ON public.taggings USING btree (taggable_id);


--
-- Name: index_taggings_on_taggable_id_and_taggable_type_and_context; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_taggings_on_taggable_id_and_taggable_type_and_context ON public.taggings USING btree (taggable_id, taggable_type, context);


--
-- Name: index_taggings_on_taggable_type; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_taggings_on_taggable_type ON public.taggings USING btree (taggable_type);


--
-- Name: index_taggings_on_tagger_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_taggings_on_tagger_id ON public.taggings USING btree (tagger_id);


--
-- Name: index_taggings_on_tagger_id_and_tagger_type; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_taggings_on_tagger_id_and_tagger_type ON public.taggings USING btree (tagger_id, tagger_type);


--
-- Name: index_tags_on_name; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_tags_on_name ON public.tags USING btree (name);


--
-- Name: index_team_activities_on_activity_location_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_team_activities_on_activity_location_id ON public.team_activities USING btree (activity_location_id);


--
-- Name: index_team_activities_on_activity_type_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_team_activities_on_activity_type_id ON public.team_activities USING btree (activity_type_id);


--
-- Name: index_users_on_email; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX index_users_on_email ON public.users USING btree (email);


--
-- Name: index_users_on_latitude; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_users_on_latitude ON public.users USING btree (latitude);


--
-- Name: index_users_on_longitude; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_users_on_longitude ON public.users USING btree (longitude);


--
-- Name: index_users_on_organization_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_users_on_organization_id ON public.users USING btree (organization_id);


--
-- Name: index_versions_on_event; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_versions_on_event ON public.versions USING btree (event);


--
-- Name: index_versions_on_item_type; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_versions_on_item_type ON public.versions USING btree (item_type);


--
-- Name: index_versions_on_item_type_and_item_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX index_versions_on_item_type_and_item_id ON public.versions USING btree (item_type, item_id);


--
-- Name: organization_and_organizable; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX organization_and_organizable ON public.organization_joins USING btree (organization_id, organizable_id, organizable_type);


--
-- Name: partner_org_org_unique_ref; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX partner_org_org_unique_ref ON public.partner_organization_organizations USING btree (partner_organization_id, organization_id);


--
-- Name: partner_org_user_unique_ref; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX partner_org_user_unique_ref ON public.partner_organization_users USING btree (partner_organization_id, user_id);


--
-- Name: poly_ip_index; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX poly_ip_index ON public.impressions USING btree (impressionable_type, impressionable_id, ip_address);


--
-- Name: poly_params_request_index; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX poly_params_request_index ON public.impressions USING btree (impressionable_type, impressionable_id, params);


--
-- Name: poly_request_index; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX poly_request_index ON public.impressions USING btree (impressionable_type, impressionable_id, request_hash);


--
-- Name: poly_session_index; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX poly_session_index ON public.impressions USING btree (impressionable_type, impressionable_id, session_hash);


--
-- Name: program_manager_links_and_manageable; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX program_manager_links_and_manageable ON public.program_manager_links USING btree (manageable_type, manageable_id);


--
-- Name: project_category_and_categorizable; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX project_category_and_categorizable ON public.category_joins USING btree (project_category_id, categorizable_id, categorizable_type);


--
-- Name: taggings_idx; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX taggings_idx ON public.taggings USING btree (tag_id, taggable_id, taggable_type, context, tagger_id, tagger_type);


--
-- Name: taggings_idy; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX taggings_idy ON public.taggings USING btree (taggable_id, taggable_type, tagger_id, context);


--
-- Name: unique_schema_migrations; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX unique_schema_migrations ON public.schema_migrations USING btree (version);


--
-- Name: user_and_inquirable; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX user_and_inquirable ON public.activity_inquiries USING btree (user_id, inquirable_id, inquirable_type);


--
-- Name: employees _RETURN; Type: RULE; Schema: public; Owner: -
--

CREATE OR REPLACE VIEW public.employees AS
 SELECT pou.id AS employee_id,
    pou.partner_organization_id AS partner_id,
        CASE pou.is_employee
            WHEN true THEN ((users.first_name || ' '::text) || users.last_name)
            ELSE '**REDACTED**'::text
        END AS name,
        CASE pou.is_employee
            WHEN true THEN users.email
            ELSE '**REDACTED**'::text
        END AS email,
    sum(
        CASE
            WHEN (engagements.state = 'completed'::text) THEN 1
            ELSE 0
        END) AS engagements_completed,
    count(versions.*) AS engagements_matched,
    COALESCE(sum(engagements.hours), (0)::bigint) AS hours_donated,
    count(DISTINCT engagements.engagement_nonprofit) AS nonprofits_engaged,
    COALESCE(count(engagements.type_id), (0)::bigint) AS total_engaged,
    array_agg(DISTINCT engagements.project_category) AS project_categories,
    pou.created_at AS date_registered,
    (array_agg(engagements.updated_at))[1] AS last_interaction_date,
    (array_agg(engagements.state))[1] AS last_interaction_state,
    users.last_sign_in_time,
    users.id AS user_id,
    pou.created_at,
    pou.updated_at
   FROM (((public.partner_organization_users pou
     LEFT JOIN public.engagements ON ((engagements.user_id = pou.user_id)))
     LEFT JOIN public.users ON (((users.id = pou.user_id) AND (users.consultant = true))))
     LEFT JOIN public.versions ON ((((versions.event)::text = 'match'::text) AND (versions.item_id = engagements.engagement_id))))
  WHERE (users.email IS NOT NULL)
  GROUP BY pou.id, pou.partner_organization_id, pou.created_at, pou.is_employee, users.id, users.last_sign_in_time, users.first_name, users.last_name, users.email;


--
-- Name: projects update_searchable_project; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER update_searchable_project AFTER INSERT OR UPDATE OF description, needs_accomplish, needs_support, needs_value, location ON public.projects FOR EACH ROW EXECUTE FUNCTION public.update_searchable_project();


--
-- Name: sessions update_searchable_session; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER update_searchable_session AFTER INSERT OR UPDATE OF description ON public.sessions FOR EACH ROW EXECUTE FUNCTION public.update_searchable_session();


--
-- Name: event_users fk_rails_054684ef85; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.event_users
    ADD CONSTRAINT fk_rails_054684ef85 FOREIGN KEY (off_platform_event_id) REFERENCES public.off_platform_events(id);


--
-- Name: messages fk_rails_0f670de7ba; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.messages
    ADD CONSTRAINT fk_rails_0f670de7ba FOREIGN KEY (chat_id) REFERENCES public.chats(id);


--
-- Name: project_messages fk_rails_153435cb16; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_messages
    ADD CONSTRAINT fk_rails_153435cb16 FOREIGN KEY (project_id) REFERENCES public.projects(id);


--
-- Name: team_activities fk_rails_19b3ee9274; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.team_activities
    ADD CONSTRAINT fk_rails_19b3ee9274 FOREIGN KEY (activity_location_id) REFERENCES public.activity_locations(id);


--
-- Name: program_manager_links fk_rails_25b8fe2473; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.program_manager_links
    ADD CONSTRAINT fk_rails_25b8fe2473 FOREIGN KEY (admin_id) REFERENCES public.admins(id);


--
-- Name: messages fk_rails_273a25a7a6; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.messages
    ADD CONSTRAINT fk_rails_273a25a7a6 FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: category_joins fk_rails_2affff4dfd; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.category_joins
    ADD CONSTRAINT fk_rails_2affff4dfd FOREIGN KEY (project_category_id) REFERENCES public.project_categories(id);


--
-- Name: speed_consultings fk_rails_2f83ea71dd; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.speed_consultings
    ADD CONSTRAINT fk_rails_2f83ea71dd FOREIGN KEY (activity_location_id) REFERENCES public.activity_locations(id);


--
-- Name: event_users fk_rails_2fc76a96e7; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.event_users
    ADD CONSTRAINT fk_rails_2fc76a96e7 FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: role_joins fk_rails_406bf083f0; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.role_joins
    ADD CONSTRAINT fk_rails_406bf083f0 FOREIGN KEY (role_id) REFERENCES public.roles(id);


--
-- Name: consultant_ratings fk_rails_4a9a7c8bb5; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.consultant_ratings
    ADD CONSTRAINT fk_rails_4a9a7c8bb5 FOREIGN KEY (project_inquiry_id) REFERENCES public.project_inquiries(id);


--
-- Name: custom_projects fk_rails_5178cff9cd; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.custom_projects
    ADD CONSTRAINT fk_rails_5178cff9cd FOREIGN KEY (activity_type_id) REFERENCES public.activity_types(id);


--
-- Name: nonprofit_ratings fk_rails_5210cef88c; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.nonprofit_ratings
    ADD CONSTRAINT fk_rails_5210cef88c FOREIGN KEY (project_inquiry_id) REFERENCES public.project_inquiries(id);


--
-- Name: probono_marathons fk_rails_5454d9599f; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.probono_marathons
    ADD CONSTRAINT fk_rails_5454d9599f FOREIGN KEY (activity_type_id) REFERENCES public.activity_types(id);


--
-- Name: speed_consultings fk_rails_57fffe1d7f; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.speed_consultings
    ADD CONSTRAINT fk_rails_57fffe1d7f FOREIGN KEY (activity_type_id) REFERENCES public.activity_types(id);


--
-- Name: api_callbacks fk_rails_5bd3a5dc3b; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.api_callbacks
    ADD CONSTRAINT fk_rails_5bd3a5dc3b FOREIGN KEY (partner_organization_id) REFERENCES public.partner_organizations(id);


--
-- Name: organization_joins fk_rails_5d45bf135c; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.organization_joins
    ADD CONSTRAINT fk_rails_5d45bf135c FOREIGN KEY (organization_id) REFERENCES public.organizations(id);


--
-- Name: off_platform_events_project_categories fk_rails_5d63b5304e; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.off_platform_events_project_categories
    ADD CONSTRAINT fk_rails_5d63b5304e FOREIGN KEY (off_platform_event_id) REFERENCES public.off_platform_events(id);


--
-- Name: api_specs fk_rails_5ef6e0c9c7; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.api_specs
    ADD CONSTRAINT fk_rails_5ef6e0c9c7 FOREIGN KEY (partner_organization_id) REFERENCES public.partner_organizations(id);


--
-- Name: session_inquiries fk_rails_63ef12a8a7; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.session_inquiries
    ADD CONSTRAINT fk_rails_63ef12a8a7 FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: project_messages fk_rails_6630d56cf4; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_messages
    ADD CONSTRAINT fk_rails_6630d56cf4 FOREIGN KEY (from_user_id) REFERENCES public.users(id);


--
-- Name: custom_projects fk_rails_69dfe15a04; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.custom_projects
    ADD CONSTRAINT fk_rails_69dfe15a04 FOREIGN KEY (activity_location_id) REFERENCES public.activity_locations(id);


--
-- Name: scopeathons fk_rails_6adf7afe7e; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.scopeathons
    ADD CONSTRAINT fk_rails_6adf7afe7e FOREIGN KEY (activity_type_id) REFERENCES public.activity_types(id);


--
-- Name: logins fk_rails_767ed2de2b; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.logins
    ADD CONSTRAINT fk_rails_767ed2de2b FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: profile_images fk_rails_790615048c; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.profile_images
    ADD CONSTRAINT fk_rails_790615048c FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: feature_updates fk_rails_79b7dad4fb; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.feature_updates
    ADD CONSTRAINT fk_rails_79b7dad4fb FOREIGN KEY (admin_id) REFERENCES public.admins(id);


--
-- Name: feedbacks fk_rails_7e7e3782f5; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.feedbacks
    ADD CONSTRAINT fk_rails_7e7e3782f5 FOREIGN KEY (admin_id) REFERENCES public.admins(id);


--
-- Name: email_subscriptions fk_rails_8572072caa; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.email_subscriptions
    ADD CONSTRAINT fk_rails_8572072caa FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: logo_images fk_rails_85c87d7940; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.logo_images
    ADD CONSTRAINT fk_rails_85c87d7940 FOREIGN KEY (organization_id) REFERENCES public.organizations(id);


--
-- Name: event_recommendations fk_rails_8a46af8d74; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.event_recommendations
    ADD CONSTRAINT fk_rails_8a46af8d74 FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: favorites fk_rails_8acc63c15d; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.favorites
    ADD CONSTRAINT fk_rails_8acc63c15d FOREIGN KEY (project_id) REFERENCES public.projects(id);


--
-- Name: off_platform_events_project_categories fk_rails_8c4f4b2c0a; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.off_platform_events_project_categories
    ADD CONSTRAINT fk_rails_8c4f4b2c0a FOREIGN KEY (project_category_id) REFERENCES public.project_categories(id);


--
-- Name: probono_marathons fk_rails_8f98946131; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.probono_marathons
    ADD CONSTRAINT fk_rails_8f98946131 FOREIGN KEY (activity_location_id) REFERENCES public.activity_locations(id);


--
-- Name: custom_projects fk_rails_a2b0e22f5c; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.custom_projects
    ADD CONSTRAINT fk_rails_a2b0e22f5c FOREIGN KEY (partner_organization_id) REFERENCES public.partner_organizations(id);


--
-- Name: consultant_experiences fk_rails_ab6b33b068; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.consultant_experiences
    ADD CONSTRAINT fk_rails_ab6b33b068 FOREIGN KEY (consultant_profile_id) REFERENCES public.consultant_profiles(id);


--
-- Name: site_identities fk_rails_b5db7bb601; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.site_identities
    ADD CONSTRAINT fk_rails_b5db7bb601 FOREIGN KEY (partner_organization_id) REFERENCES public.partner_organizations(id);


--
-- Name: project_messages fk_rails_ba6ecd916b; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_messages
    ADD CONSTRAINT fk_rails_ba6ecd916b FOREIGN KEY (to_user_id) REFERENCES public.users(id);


--
-- Name: active_storage_attachments fk_rails_c3b3935057; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.active_storage_attachments
    ADD CONSTRAINT fk_rails_c3b3935057 FOREIGN KEY (blob_id) REFERENCES public.active_storage_blobs(id);


--
-- Name: email_stats fk_rails_c422d01e87; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.email_stats
    ADD CONSTRAINT fk_rails_c422d01e87 FOREIGN KEY (partner_organization_id) REFERENCES public.partner_organizations(id);


--
-- Name: feedbacks fk_rails_c57bb6cf28; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.feedbacks
    ADD CONSTRAINT fk_rails_c57bb6cf28 FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: project_messages fk_rails_c8f10bd259; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.project_messages
    ADD CONSTRAINT fk_rails_c8f10bd259 FOREIGN KEY (project_inquiry_id) REFERENCES public.project_inquiries(id);


--
-- Name: favorites fk_rails_d15744e438; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.favorites
    ADD CONSTRAINT fk_rails_d15744e438 FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: multi_weeks fk_rails_d593bea7d5; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.multi_weeks
    ADD CONSTRAINT fk_rails_d593bea7d5 FOREIGN KEY (partner_organization_id) REFERENCES public.partner_organizations(id);


--
-- Name: consultant_profiles fk_rails_d830b3958b; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.consultant_profiles
    ADD CONSTRAINT fk_rails_d830b3958b FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- Name: recruiter_ratings fk_rails_d894855644; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.recruiter_ratings
    ADD CONSTRAINT fk_rails_d894855644 FOREIGN KEY (activity_inquiry_id) REFERENCES public.activity_inquiries(id);


--
-- Name: scopeathons fk_rails_ee69b9de8e; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.scopeathons
    ADD CONSTRAINT fk_rails_ee69b9de8e FOREIGN KEY (activity_location_id) REFERENCES public.activity_locations(id);


--
-- Name: multi_weeks fk_rails_eeff702901; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.multi_weeks
    ADD CONSTRAINT fk_rails_eeff702901 FOREIGN KEY (activity_type_id) REFERENCES public.activity_types(id);


--
-- Name: session_inquiries fk_rails_fd7683d980; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.session_inquiries
    ADD CONSTRAINT fk_rails_fd7683d980 FOREIGN KEY (session_id) REFERENCES public.sessions(id);


--
-- Name: team_activities fk_rails_ffabac1780; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.team_activities
    ADD CONSTRAINT fk_rails_ffabac1780 FOREIGN KEY (activity_type_id) REFERENCES public.activity_types(id);


--
-- Name: multi_weeks fk_rails_ffd72e7e70; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.multi_weeks
    ADD CONSTRAINT fk_rails_ffd72e7e70 FOREIGN KEY (activity_location_id) REFERENCES public.activity_locations(id);


--
-- PostgreSQL database dump complete
--

SET search_path TO "$user", public;

INSERT INTO "schema_migrations" (version) VALUES
('20140801172053'),
('20140805152320'),
('20140806183902'),
('20140807212508'),
('20140812151908'),
('20140815142924'),
('20140820211816'),
('20140821173000'),
('20140822144351'),
('20140822191235'),
('20140823194000'),
('20140825183633'),
('20140825183634'),
('20140825183635'),
('20140825183636'),
('20140825213346'),
('20140827203125'),
('20140828181242'),
('20140903232122'),
('20140908211816'),
('20140915205012'),
('20140920172912'),
('20140922190834'),
('20140923165945'),
('20140923211956'),
('20140929153126'),
('20140930183701'),
('20140930192819'),
('20141001180301'),
('20141006194850'),
('20141013172522'),
('20141015203450'),
('20141018194152'),
('20141028222110'),
('20141104145826'),
('20141104155132'),
('20141106140144'),
('20141106200032'),
('20141116002351'),
('20141216233908'),
('20141217144948'),
('20141217163112'),
('20150116202410'),
('20150116202411'),
('20150116204638'),
('20150119001257'),
('20150119002413'),
('20150119224917'),
('20150119225439'),
('20150120155653'),
('20150121144716'),
('20150121173517'),
('20150121174046'),
('20150122160707'),
('20150126204441'),
('20150127204831'),
('20150128031600'),
('20150130191611'),
('20150130215719'),
('20150203151317'),
('20150209185425'),
('20150211190525'),
('20150218193949'),
('20150219210218'),
('20150223171055'),
('20150227204432'),
('20150227220456'),
('20150303185558'),
('20150303185808'),
('20150303225411'),
('20150311125020'),
('20150311135127'),
('20150313172053'),
('20150313180334'),
('20150314183449'),
('20150318013154'),
('20150318133328'),
('20150325170721'),
('20150326184155'),
('20150326184649'),
('20150328154226'),
('20150329003642'),
('20150329180028'),
('20150329224908'),
('20150330001258'),
('20150330190153'),
('20150331162714'),
('20150331205624'),
('20150402195052'),
('20150403155004'),
('20150405150600'),
('20150405153027'),
('20150406200252'),
('20150406211956'),
('20150406212242'),
('20150413154653'),
('20150413202306'),
('20150414191904'),
('20150418102518'),
('20150421124936'),
('20150423160132'),
('20150423181123'),
('20150423181845'),
('20150423211953'),
('20150424163442'),
('20150505212726'),
('20150508130555'),
('20150508133010'),
('20150512175214'),
('20150515132406'),
('20150518172154'),
('20150521014422'),
('20150522202106'),
('20150527150843'),
('20150527190944'),
('20150528133558'),
('20150529200459'),
('20150529204932'),
('20150601132946'),
('20150601134434'),
('20150601150226'),
('20150601160126'),
('20150601195552'),
('20150602132453'),
('20150602135347'),
('20150603133010'),
('20150603162314'),
('20150604184827'),
('20150611175258'),
('20150618232848'),
('20150625010530'),
('20150625014716'),
('20150625022322'),
('20150713173903'),
('20150714200639'),
('20150715195141'),
('20150716150418'),
('20150717211633'),
('20150720183317'),
('20150723155030'),
('20150727143137'),
('20150729190640'),
('20150730183123'),
('20150731215408'),
('20150805173106'),
('20150807133028'),
('20150812175353'),
('20150813174724'),
('20150818200329'),
('20150819131303'),
('20150819150319'),
('20150825203739'),
('20150831201601'),
('20150902184236'),
('20150908174334'),
('20150908180042'),
('20150908181458'),
('20150910174247'),
('20150921194550'),
('20151005180130'),
('20151012205958'),
('20151014000820'),
('20151014145230'),
('20151016195033'),
('20151020135841'),
('20151020155445'),
('20151020172635'),
('20151022133712'),
('20151023145042'),
('20151025205213'),
('20151026185951'),
('20151105164002'),
('20151106143334'),
('20151124143249'),
('20151124170026'),
('20151124171158'),
('20151201163629'),
('20151201181539'),
('20151208205353'),
('20151209210218'),
('20151209222548'),
('20160107173822'),
('20160108135708'),
('20160111161634'),
('20160111170821'),
('20160112192047'),
('20160112194711'),
('20160113212946'),
('20160121190324'),
('20160128173711'),
('20160203185407'),
('20160203202923'),
('20160205163650'),
('20160208200014'),
('20160209215817'),
('20160222144056'),
('20160222194220'),
('20160226204237'),
('20160301185944'),
('20160304173000'),
('20160315142228'),
('20160321151517'),
('20160321190853'),
('20160321202922'),
('20160324142801'),
('20160328184945'),
('20160401193445'),
('20160405202222'),
('20160406185130'),
('20160412183911'),
('20160415185942'),
('20160415190346'),
('20160418112937'),
('20160418113504'),
('20160427183643'),
('20160503212001'),
('20160506175719'),
('20160525153052'),
('20160526134336'),
('20160602150322'),
('20160606020103'),
('20160607152348'),
('20160607152725'),
('20160607155448'),
('20160608134857'),
('20160616153639'),
('20160622174315'),
('20160623180558'),
('20160628160243'),
('20160628223508'),
('20160629153221'),
('20160629155512'),
('20160707183748'),
('20160707192718'),
('20160714175618'),
('20160729185734'),
('20160803200519'),
('20160804152848'),
('20160810163202'),
('20160812191927'),
('20160817131250'),
('20160818202235'),
('20160819184026'),
('20160819201341'),
('20160822200241'),
('20160922151828'),
('20160922153549'),
('20161010190513'),
('20161102180720'),
('20161104134058'),
('20161115211658'),
('20161118190150'),
('20161122194533'),
('20161201155757'),
('20161202130817'),
('20161220155658'),
('20170110155412'),
('20170110160634'),
('20170117165233'),
('20170119214035'),
('20170323174742'),
('20170716152048'),
('20170802145202'),
('20170803002949'),
('20170805184303'),
('20170813201236'),
('20170822123340'),
('20170826165740'),
('20170913064040'),
('20170914175447'),
('20170915142929'),
('20170918180050'),
('20170920154506'),
('20170920171644'),
('20170928155142'),
('20170929005259'),
('20171004115056'),
('20171016010143'),
('20171016151942'),
('20171025110325'),
('20171030042810'),
('20171030150529'),
('20171101093747'),
('20171102114508'),
('20171116152351'),
('20171116152407'),
('20171129215922'),
('20171129215926'),
('20171129215944'),
('20171211161644'),
('20171212174649'),
('20171212180656'),
('20171214143437'),
('20180103095530'),
('20180108124043'),
('20180110131313'),
('20180110131645'),
('20180110131701'),
('20180122144521'),
('20180124140339'),
('20180124150107'),
('20180124160208'),
('20180130161734'),
('20180201105838'),
('20180206115549'),
('20180208123211'),
('20180214133345'),
('20180223124232'),
('20180226133619'),
('20180302111021'),
('20180316131542'),
('20180320104443'),
('20180321155104'),
('20180410175844'),
('20180411122207'),
('20180501005436'),
('20180502162845'),
('20180511145001'),
('20180514131926'),
('20180607112840'),
('20180614021655'),
('20180621122141'),
('20180702182013'),
('20180713005732'),
('20180808082500'),
('20180827191627'),
('20180827235709'),
('20180905101835'),
('20180906161731'),
('20180928154445'),
('20181026130459'),
('20181126150030'),
('20181130120915'),
('20181214005527'),
('20190116030025'),
('20190116174318'),
('20190118171853'),
('20190204232418'),
('20190309135148'),
('20190313173336'),
('20190314153355'),
('20190315020134'),
('20190516030612'),
('20190520121541'),
('20190529084217'),
('20190614115624'),
('20190626221243'),
('20190627123105'),
('20190713223255'),
('20190807143952'),
('20190807173903'),
('20190819121548'),
('20190821001954'),
('20190920134010'),
('20190924134634'),
('20191001103526'),
('20191001145456'),
('20191002133812'),
('20191004144958'),
('20191015174228'),
('20191206141650'),
('20191208210633'),
('20191208213953'),
('20191209104543'),
('20191209120233'),
('20191209120343'),
('20191211152815'),
('20200109230441'),
('20200219173722'),
('20200225190305'),
('20200323182203'),
('20200402113515'),
('20200408150235'),
('20200415183507'),
('20200511124438'),
('20200515124223'),
('20200515124428'),
('20200609080428'),
('20200615144259'),
('20200618011600'),
('20200623152727'),
('20200703120703'),
('20200707030615'),
('20200707031546'),
('20200708084653'),
('20200708134422'),
('20200710090531'),
('20200713200019'),
('20200716155518'),
('20200720215905'),
('20200720220640'),
('20200722205752'),
('20200723073413'),
('20200723154828'),
('20200724192300'),
('20200810142602'),
('20200811155437'),
('20200910054027'),
('20200914151913'),
('20200917105634'),
('20200921104528'),
('20200925025424'),
('20200925125558'),
('20201012134048'),
('20201022182832'),
('20201023182639'),
('20201026113311'),
('20201026135139'),
('20201027141223'),
('20201027213616'),
('20201109132308'),
('20201112171446'),
('20201118233254'),
('20201201163545'),
('20201223123114'),
('20210111130829'),
('20210112140002'),
('20210112144152'),
('20210121221612'),
('20210224155844'),
('20210306160246'),
('20210330151332'),
('20210406142440'),
('20210406144512'),
('20210407115351'),
('20210413184156'),
('20210423121113'),
('20210426130745'),
('20210427161305'),
('20210503070755'),
('20210503124459'),
('20210505030130'),
('20210506160246'),
('20210512095104'),
('20210525163618'),
('20210526030909'),
('20210604134852'),
('20210604134939'),
('20210604135139'),
('20210608083055'),
('20210609064832'),
('20210609162042'),
('20210614185915'),
('20210630134619'),
('20210702085825'),
('20210721114150'),
('20210812065303'),
('20210812120541'),
('20210814122755'),
('20210816120519'),
('20210906221943'),
('20210906222046'),
('20211014133758'),
('20211025113346'),
('20211103144659'),
('20211112103649'),
('20211115170335'),
('20211207144642'),
('20211209113939'),
('20211209125419'),
('20211224175654'),
('20220106135022'),
('20220419160557'),
('20220510112040'),
('20220524131119'),
('20220525124731'),
('20220628135722'),
('20220628150441'),
('20220819122655'),
('20220929205215'),
('20221017130214'),
('20221017130447'),
('20221128100127'),
('20230206174336'),
('20230216171536'),
('20230308200021'),
('20230614165202'),
('20230615224444'),
('20230804151046'),
('20230809123611'),
('20230809152608'),
('20230809223504'),
('20230817123918'),
('20230817131604'),
('20230817144652'),
('20230818150509'),
('20230823122406'),
('20230825130958'),
('20230911142613'),
('20240201004329');


