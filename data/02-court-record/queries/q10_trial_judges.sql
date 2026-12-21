-- q10: trial-court § 240(1) summary-judgment rulings by Supreme Court justice.
-- Source: our trial-court orders database (Postgres), intel.outcomes (target_event_type = 'msj_240_1'),
--   judges.judges, unicourt.cases. Outcome fields were extracted from the orders by a language model;
--   none of these rows is marked human_reviewed. Rows are per document.
-- De-duplication (revised 2026-11-25): UniCourt stores many court cases under two ids (a NYSCEF copy,
--   NY-<County>-<index>-<year>, and an eCourts copy, CASE...). Motions are therefore de-duplicated on
--   the court case (county + index number + year, from unicourt.cases.case_number or the NY- id) and
--   the motion number (or the source document where no motion number was extracted).
--   The 2026-11-24 run keyed on case_id and counted 60 motions twice (445 rows; 385 unique).
-- Output: data/trial-240-msj-by-judge.csv (run 2026-11-25; judges anonymized to Judge N before saving).
-- Buckets: plaintiff_wins = granted (in whole or part) against the defendant;
--   defendant_wins = granted or dismissed against the plaintiff; denied = motion denied (either side);
--   split = partial, against both; other = moot, withdrawn, referred, blank.
with k as (
  select o.*,
    case when o.case_id like 'NY-%' then split_part(o.case_id,'-',2)
         else case when c.county ilike 'Kings%' then 'Kings' when c.county ilike 'New York%' then 'NewYork'
                   when c.county ilike 'Jamaica%' or c.county ilike 'Queens%' then 'Queens'
                   when c.county ilike 'Bronx%' then 'Bronx' when c.county ilike 'Richmond%' then 'Richmond'
                   else split_part(c.county,' ',1) end end cty,
    case when o.case_id like 'NY-%' then ltrim(split_part(o.case_id,'-',3),'0') || '/' || split_part(o.case_id,'-',4)
         else ltrim(split_part(c.case_number,'/',1),'0') || '/' || split_part(c.case_number,'/',2) end idx
  from intel.outcomes o left join unicourt.cases c on c.case_id=o.case_id
  where o.target_event_type='msj_240_1'
    and o.id <> 2440  -- excluded 2026-11-25: coded from an exhibit (an earlier order by another justice), not the ruling on the motion
), m as (
  select distinct on (cty, idx, coalesce(motion_number, source_document_id::text))
    case_id, cty, idx, norm_judge_id, ruling_disposition disp, ruling_against_party ag, human_reviewed
  from k
  order by cty, idx, coalesce(motion_number, source_document_id::text), human_reviewed desc nulls last,
    (case_id like 'CASE%') desc, id
), b as (
  select *, case
    when disp in ('granted','granted_in_part','partial') and ag='defendant' then 'plaintiff_wins'
    when disp in ('granted','granted_in_part','dismissed') and ag='plaintiff' then 'defendant_wins'
    when disp='partial' and ag='both' then 'split'
    when disp='denied' then 'denied'
    else 'other' end bucket from m)
select coalesce(j.display_name, 'unattributed') judge, coalesce(j.county, b.cty) county,
  count(*) motions, count(distinct (b.cty, b.idx)) cases,
  count(*) filter (where bucket='plaintiff_wins') p_wins,
  count(*) filter (where bucket='defendant_wins') d_wins,
  count(*) filter (where bucket='denied') denied,
  count(*) filter (where bucket='split') split,
  count(*) filter (where bucket='other') other,
  count(*) filter (where human_reviewed) reviewed
from b left join judges.judges j on j.norm_judge_id=b.norm_judge_id
group by 1,2 order by motions desc;
