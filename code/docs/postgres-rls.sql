-- Example PostgreSQL row-level security policies for QualityForge AI.
-- These statements are intentionally separate from the ORM layer so that
-- tenant isolation remains enforced at the database boundary.

alter table organizations enable row level security;
alter table org_memberships enable row level security;
alter table builds enable row level security;
alter table audit_logs enable row level security;

create policy organizations_org_scope on organizations
using (
  id = current_setting('app.current_org_id', true)
);

create policy memberships_org_scope on org_memberships
using (
  org_id = current_setting('app.current_org_id', true)
);

create policy builds_org_scope on builds
using (
  org_id = current_setting('app.current_org_id', true)
);

create policy audit_logs_org_scope on audit_logs
using (
  org_id = current_setting('app.current_org_id', true)
);
