-- Project 240: coded appellate decisions on Labor Law § 240(1)   (coding rules v7, 2026-11-24)
-- Source: our appellate-decisions database (Postgres), table research_objects, collection 'appellate_rulings',
--   object_type = 'authority' (one row per decision; 6,568 rows on 2026-11-24).
-- Text coded: payload.disposition and payload.summary_synthesis. Both are machine-written
--   descriptions of each opinion (Midpage analyzeOpinion), not court language. The coding here
--   is deterministic regular expressions; no model runs in this step. Accuracy against a
--   hand-checked sample is reported in ../VALIDATION.md.
-- Every query in this folder begins with this text (the CTE chain below) followed by its SELECT.
with raw as (
  select
    lower(coalesce(p->>'primary_citation','')) cite_key,
    p->>'authority_id' aid,
    case when p->>'precedential_level'='court_of_appeals' then 'CoA'
         when p->>'department' in ('1','2','3','4') then 'AD'||(p->>'department')
         else 'AD?' end court,
    (p->>'decision_year')::int yr,
    p->>'collection_id' coll,
    lower(coalesce(p->>'disposition','')) d,
    lower(coalesce(p->>'summary_synthesis','')) s
  from research_objects ro
  join intelligence_silos si on si.id = ro.silo_id
  cross join lateral (select ro.payload p) x
  where si.slug = 'appellate_rulings' and ro.object_type = 'authority'
    and p->>'precedential_level' in ('appellate_division','court_of_appeals')
),
dedup as (select distinct on (cite_key) * from raw order by cite_key, aid),
sent as (
  select aid, x.sn from dedup, regexp_split_to_table(s, '(?<=[a-z0-9)''"])\.\s+') x(sn) where x.sn ~ '240'
),
sc as (
  select aid,
    bool_or(
      ( sn ~ '(affirm\w*|grant\w*|award\w*|upheld|uphold\w*)[^.]{0,60}(partial )?summary judgment[^.]{0,30}(to|for|in favor of) (the |an |a )?(plaintiff|worker|claimant|injured|decedent|estate|employee|laborer)'
        and sn !~ 'denial of (partial )?summary judgment'
        and sn !~ 'revers\w* (the |a )?(grant of |award of )?(partial )?summary judgment (to|for|in favor of) (the )?(plaintiff|worker|claimant)')
      or sn ~ 'revers\w* (the )?denial of (partial )?summary judgment (to|for|in favor of) (the )?(plaintiff|worker|claimant)'
      or sn ~ 'granted (the )?(plaintiff|claimant|worker)s?[^.]{0,20} (partial )?summary judgment'
      or (sn ~ 'entitled to (partial )?summary judgment' and sn !~ 'not entitled|whether[^.]{0,80}entitled'
          and sn !~ '(defendant|owner|contractor|subcontractor|company|corporation|city|authority|town|county|state|inspector|lessee|agent|manufacturer|consultant)s?''?[^.]{0,50}entitled to')
      or sn ~ '(is|was|were|are) (absolutely |strictly )?liable (under|pursuant to) (labor law )?(§ ?)?240'
      or (sn ~ '(was|were|are|is) (held )?(absolutely |strictly )?liable' and sn !~ 'not (be )?(held )?liable|whether|could|may|can be')
      or sn ~ 'establish\w*[^.]{0,60}(liability|violation)[^.]{0,60}as a matter of law'
    ) s_l,
    bool_or(
      sn ~ 'dismiss\w*[^.;]{0,60}240' or sn ~ '240 ?(\(1\))?[^.;]{0,25}(claims?|causes? of action) (was |were )?(properly )?dismiss'
      or sn ~ '240[^.;]{0,60}(did not apply|does not apply|inapplicable|not applicable|was not available|does not cover|did not cover|not covered|could not recover)'
      or sn ~ '(not|no) (an? )?(elevation|gravity)[- ]related' or sn ~ 'rather than (an? )?(special )?(elevation|gravity)'
      or sn ~ 'ordinary (and usual )?(construction|workplace|work site|worksite) (risk|danger|hazard)' or sn ~ 'usual and ordinary dangers'
      or sn ~ 'not (a )?protected (activity|worker)' or sn ~ 'exempt\w*[^.]{0,60}240' or (sn ~ 'homeowners?''?s?''? exemption|one-family dwelling|one- and two-family|single-family (dwelling|residence|home)' and sn !~ 'not (entitled|exempt|qualify)|(question|issue)s? of fact') or sn ~ 'not (performing )?(work )?covered'
      or sn ~ '(not|neither) (an? )?''?(owner|contractor|general contractor|statutory agent|agent)'
      or sn ~ 'not liable under' or sn ~ 'routine maintenance'
    ) s_d,
    bool_or(sn ~ '(triable issues?|issues? of fact|questions? of fact|factual (issue|dispute)s?)[^.;]{0,90}240|240[^.;]{0,40}(triable issues?|issues? of fact|questions? of fact)' or sn ~ 'summary judgment (was|is) (improper|inappropriate|premature)|precluded? summary judgment|affirmed the denial of summary judgment') s_f
  from sent group by aid
),
coded as (
  select d0.*,
    (d0.d||' '||d0.s) ~ '240' c240,
    (d0.d||' '||d0.s) ~ 'summary judgment' sj,
    -- disposition patterns: plaintiff obtains or keeps § 240(1) summary judgment
    ( (d0.d ~ 'grant\w*[^;]{0,20}(the )?(plaintiff|claimant)s?''?s?''?[^;]{0,15}(partial )?(cross[- ]?)?(motion|summary judgment)'
         and d0.d !~ 'revers\w*[^;]{0,20}grant\w*[^;]{0,10}(of )?(the )?(plaintiff|claimant)')
      or (d0.d ~ 'summary judgment (to|for|in favor of) (the )?(plaintiff|claimant)s?' and d0.d !~ 'summary judgment (to|for|in favor of) (the )?(plaintiff|claimant)s?[^;]{0,25}241' and d0.d !~ 'denial of (partial )?summary judgment (to|for|in favor of) (the )?(plaintiff|claimant)' and d0.d !~ 'revers\w*[^;]{0,25}(grant of |award of )?(partial )?summary judgment (to|for|in favor of) (the )?(plaintiff|claimant)')
      or d0.d ~ 'revers\w*[^;]{0,60}denial of (the |that branch of )?(the )?(plaintiff|claimant)s?[^;]{0,120}grant\w* (the|that|said|it|plaintiff)'
      or (d0.d ~ 'revers\w*[^;]{0,10}denial of (the )?(plaintiff|claimant)s?''?s?''? (partial )?(motion|cross[- ]?motion)')
      or (d0.d ~ 'affirm\w*[^;]{0,60}summary judgment on (the issue of )?liability' and d0.d !~ 'den(ial|ying|ied)')
      or d0.d ~ 'judgment in favor of (the )?(plaintiff|claimant)'
      or d0.d ~ 'revers\w* (the )?denial of (partial )?summary judgment (to|for|in favor of) (the )?(plaintiff|claimant)'
      or (d0.d ~ 'affirm\w*[^;]{0,10}grant of (partial )?summary judgment on (labor law )?(§ )?240[^;]{0,25}against')
    ) d_l,
    d0.d ~ 'affirm\w*[^;]{0,60}denial of (the |that branch of )?(the )?(plaintiff|claimant)s?' or d0.d ~ 'den\w*[^;]{0,32}(both|all parties|the parties)' or d0.d ~ 'den\w*[^;]{0,40}summary judgment[^;]{0,40}240'
      or d0.d ~ 'revers\w* (the |a )?grant\w* (of )?(partial )?summary judgment[^;]{0,60}deny' d_f,
    d0.d ~ 'revers\w* (the )?grant\w* (of )?(partial )?summary judgment (to|for|in favor of) (the )?defendant' or d0.d ~ 'reinstat\w*[^;]{0,80}(240|the complaint|labor law claims)'
      or d0.d ~ 'revers\w* (the )?grant\w* of summary judgment (as to|on|dismissing) (the )?(labor law )?(§§? )?240'
      or d0.d ~ 'affirm\w*[^;]{0,20}denial of (the )?defendant'
      or (d0.d ~ 'revers\w* (the |an )?(order|grant|judgment|dismissal)[^;]{0,50}dismiss' and d0.d !~ 'revers\w*[^;]{0,12}denial' and d0.d !~ 'grant\w*[^;]{0,30}(summary judgment )?(to )?(the )?defendant' and d0.d !~ 'revers\w* (the )?grant\w* (of )?(partial )?summary judgment (to|for|in favor of) (the )?(plaintiff|claimant)')
      or (d0.d ~ 'modif\w*[^;]{0,40}den\w*[^;]{0,40}summary judgment[^;]{0,40}240' and d0.d !~ 'grant\w*[^;]{0,30}defendant') or d0.d ~ 'modif\w*[^;]{0,20}(to |by )?deny\w* (the )?defendant' d_reinstate,
    d0.d ~ 'dismiss\w*[^;]{0,60}240' or d0.d ~ 'dismiss\w* the (amended )?complaint'
      or d0.d ~ 'affirm\w*[^;]{0,40}grant\w*[^;]{0,10}(of )?(summary judgment to (the )?defendants?|(the )?defendants?''?s?''? (cross[- ]?)?motions? for summary judgment)' d_d,
    coalesce(sc.s_l,false) s_l, coalesce(sc.s_d,false) s_d, coalesce(sc.s_f,false) s_f,
    -- plaintiff sought § 240(1) summary judgment (motion or cross-motion), as described
    (d0.d||' '||d0.s) ~ '(plaintiff|claimant)s?''?s?''? (cross[- ]?)?motion|motion (of|by) (the )?(plaintiff|claimant)|summary judgment (to|for|in favor of) (the )?(plaintiff|worker|claimant)|(plaintiff|claimant)s? (moved|cross-moved)' p_moved,
    -- worker-conduct defenses and related terms
    (d0.d||' '||d0.s) ~ 'sole(ly)? proximate cause' spc,
    (d0.d||' '||d0.s) ~ 'recalcitran' recalc,
    (d0.d||' '||d0.s) ~ '(comparative|contributory) (negligence|fault)|culpable conduct' compneg,
    -- accident theory and doctrine markers
    (d0.d||' '||d0.s) ~ 'falling object|fell on (him|her|the plaintiff|the worker)|struck by|was hit by|being hoisted|hoist|load that required securing|required securing|inadequately secured|falling (pipe|beam|load|debris|material|brick|object|plywood|board|form)s?' fall_obj,
    (d0.d||' '||d0.s) ~ 'ladder' ladder,
    (d0.d||' '||d0.s) ~ 'scaffold(?! law)' scaffold,
    (d0.d||' '||d0.s) ~ 'de minimis|elevation differential|height differential|physically significant' elev_diff,
    (d0.d||' '||d0.s) ~ 'dissent' dissent,
    d0.d ~ 'unanimous' unanimous
  from dedup d0 left join sc using (aid)
),
final as (
  select *,
    -- End state of the § 240(1) claim after the appeal:
    --   L = plaintiff holds summary judgment on § 240(1) liability against at least one defendant
    --   D = § 240(1) claim dismissed or held inapplicable (against the moving defendant)
    --   F = neither side wins § 240(1) as a matter of law (triable issues; claim reinstated; denial affirmed)
    --   U = § 240(1) mentioned but the end state cannot be read from the two text fields
    case
      when not c240 then 'n/a'
      when d_l then 'L'
      when d_reinstate then 'F'
      when d_d then 'D'
      when d_f then 'F'
      when s_l then 'L'
      when s_d then 'D'
      when s_f or d ~ 'deny\w*[^;]{0,20}(the )?(plaintiff|claimant)s?''?s?''? (cross[- ]?)?(motion|summary judgment)' or (d||s) ~ 'premature' then 'F'
      else 'U'
    end as outcome240
  from coded
)
-- q02: outcomes by period, crossed with department and with worker-conduct and falling-object markers.
-- Output: data/ad-240-outcomes-by-period-and-marker.csv (run 2026-11-24).
-- Universe: Appellate Division decisions that mention § 240 and summary judgment.
select grp, val,
  case when yr is null then 'unknown' when yr<1995 then '1985-1994' when yr<2005 then '1995-2004' when yr<2015 then '2005-2014' else '2015-2026' end period,
  count(*) n,
  count(*) filter (where outcome240='L') l,
  count(*) filter (where outcome240='D') d,
  count(*) filter (where outcome240='F') f,
  count(*) filter (where outcome240='U') u
from (
  select yr, outcome240, 'department' grp, court val from final where court like 'AD%' and c240 and sj
  union all select yr, outcome240, 'sole_proximate_cause', spc::text from final where court like 'AD%' and c240 and sj
  union all select yr, outcome240, 'recalcitrant_worker', recalc::text from final where court like 'AD%' and c240 and sj
  union all select yr, outcome240, 'falling_object', fall_obj::text from final where court like 'AD%' and c240 and sj
  union all select yr, outcome240, 'compneg', compneg::text from final where court like 'AD%' and c240 and sj
  union all select yr, outcome240, 'elev_diff', elev_diff::text from final where court like 'AD%' and c240 and sj
  union all select yr, outcome240, 'dissent', dissent::text from final where court like 'AD%' and c240 and sj
  union all select yr, outcome240, 'court_of_appeals', 'CoA' from final where court='CoA' and c240
) t
group by 1,2,3 order by 1,2,3;
