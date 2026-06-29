<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Crosswalks Directory</div>

# 1. Purpose

This folder holds occupation crosswalk files and mapping documentation for merging NSW survey occupation labels with O*NET SOC codes.

# 2. Files (to be created during coding)

| File | Description |
|---|---|
| `nsw_occ_to_onet_soc.csv` | Primary crosswalk: NSW label -> occ_major_8 -> O*NET SOC |
| `crosswalk_review_log.md` | Manual review notes for ambiguous mappings |
| `data_dictionary_template.md` | Variable dictionary template (copy to `data_dictionary.csv` when populated) |

# 3. Crosswalk Columns

| Column | Description |
|---|---|
| `nsw_occ_label` | Original occupation text from NSW survey |
| `survey_wave` | 2020, 2021, or both |
| `occ_major_8` | Harmonized 8-group occupation family |
| `onet_soc_code` | Target O*NET SOC code or group |
| `mapping_level` | broad / narrow |
| `confidence` | high / medium / low |
| `reviewer_initials` | Who validated mapping |
| `notes` | Rationale and alternatives considered |

# 4. Known Mapping Facts (from project data)

- **2020:** 8 broad occupation groups only
- **2021:** 42 detailed labels prefixed by major group (e.g., "Professionals - ICT Professionals")
- Primary merge should use `occ_major_8`; narrow mapping is a sensitivity check

See [`../paper_A_level/data_architecture_and_merge_plan.md`](../paper_A_level/data_architecture_and_merge_plan.md) for full merge protocol.
