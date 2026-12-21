-- q05: checks the affirm / modify / reverse reading of each machine-written disposition against verbatim opinion
-- text. Source: research_objects passages (quote_exact) in the same silo. Output: data/action-check-against-opinion-text.csv (run 2026-11-24).
with a as (
  select ro.payload->>'authority_id' aid, lower(coalesce(ro.payload->>'disposition','')) d, ro.payload->>'precedential_level' lvl
  from research_objects ro join intelligence_silos si on si.id=ro.silo_id
  where si.slug='appellate_rulings' and ro.object_type='authority'
), p as (
  select ro.payload->>'authority_id' aid, lower(ro.payload->>'quote_exact') q
  from research_objects ro join intelligence_silos si on si.id=ro.silo_id
  where si.slug='appellate_rulings' and ro.object_type='passage'
    and ro.payload->>'quote_exact' ~* '(order|judgment)[^.]{0,40}\m(is|be|are)\M[^.]{0,20}(affirmed|reversed|modified)'
), pp as (
  select aid, (regexp_match(q, '(order|judgment)[^.]{0,40}\m(is|be|are)\M[^.]{0,20}?(affirmed|reversed|modified)'))[3] pa from p
), x as (
  select distinct on (a.aid) a.aid, a.lvl, pp.pa,
    case when a.d ~ '^\W*(the )?(order|judgment|appellate division|court)?[^;,.]{0,40}?\m(revers)' or a.d ~ '^\W*revers' then 'reversed'
         when a.d ~ '^\W*(the )?(order|judgment)?[^;,.]{0,40}?\mmodif' or a.d ~ '^\W*modif' then 'modified'
         when a.d ~ '^\W*(the )?(order|judgment)?[^;,.]{0,40}?\maffirm' or a.d ~ '^\W*affirm' then 'affirmed'
         when a.d ~ 'revers' then 'reversed' when a.d ~ 'modif' then 'modified' when a.d ~ 'affirm' then 'affirmed' else 'other' end da
  from a join pp using (aid) where pp.pa is not null order by a.aid
)
select lvl, pa passage_action, da disposition_action, count(*) from x group by 1,2,3 order by 1,2,3;
