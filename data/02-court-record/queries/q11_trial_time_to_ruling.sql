-- q11: days from filing of the action to the first § 240(1) summary-judgment order, by justice.
-- Source: our trial-court orders database (Postgres). Only cases whose order document joins to unicourt.documents
--   are measured. De-duplicated on county + index number (revised 2026-11-25; 204 case ids -> 202 court cases). Filing date = unicourt.cases.filing_date; order date = unicourt.documents.filed_date.
-- Output: data/trial-240-time-to-ruling.csv (run 2026-11-25).
with m as (
  select distinct on (c.county, ltrim(c.case_number,'0')) o.case_id, o.norm_judge_id, d.filed_date decided, c.filing_date filed
  from intel.outcomes o
  join unicourt.cases c on c.case_id=o.case_id
  join unicourt.documents d on d.document_id=o.source_document_id
  where o.target_event_type='msj_240_1'
  order by c.county, ltrim(c.case_number,'0'), d.filed_date, c.filing_date
)
select coalesce(j.display_name,'unattributed') judge, count(*) cases,
  percentile_cont(0.25) within group (order by (decided-filed)) p25_days,
  percentile_cont(0.5) within group (order by (decided-filed)) median_days,
  percentile_cont(0.75) within group (order by (decided-filed)) p75_days,
  min(extract(year from decided))::int first_yr, max(extract(year from decided))::int last_yr
from m left join judges.judges j using (norm_judge_id) group by rollup(1) order by cases desc;
