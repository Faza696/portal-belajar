# Data Dictionary

## Notes on coding

- Numeric rating scales appear to use **1–5 ordinal coding** for several psychosocial variables.
- Several categorical variables are text labels.
- One field contains inconsistent capitalization for an otherwise binary response: `Awareness_of_recommended_sleep` includes `Yes`, `No`, and `NO`.

## Variable reference

| Variable | Type | Description / likely meaning |
|---|---:|---|
| `Q Number` | Integer | Sequential respondent identifier |
| `Age` | Integer | Age in years |
| `Gender` | Categorical | Self-reported gender |
| `Type_of_residence` | Categorical | Living arrangement: on-campus, off-campus, or with family |
| `Current_CGPA` | Numeric | Current cumulative grade point average |
| `Financial_stress_level` | Ordinal | Financial stress rating (1–5) |
| `Discipline_Program` | Categorical | Academic program or discipline |
| `Current_Study_Year` | Ordinal | Current year of study |
| `Current_stress_level` | Ordinal | Current stress rating (1–5) |
| `Depression_level` | Ordinal | Depression rating (1–5) |
| `Anxiety_level` | Ordinal | Anxiety rating (1–5) |
| `Overwhelmed_by_academic_workload` | Categorical | Frequency of feeling overwhelmed by academic workload |
| `Used_counseling_services` | Categorical | Frequency or status of counseling service use |
| `Family_history_of_health_issues` | Categorical | Presence of health issues in family history |
| `Strength_of_social_support` | Categorical | Perceived strength of social support |
| `Focus_on_academic_tasks` | Categorical | Frequency of focus on academic tasks |
| `Average_sleep_duration_per_night` | Categorical | Typical nightly sleep duration |
| `Bedtime_on_regular_nights` | Categorical | Usual bedtime range |
| `Sleep_quality` | Categorical | Self-rated sleep quality |
| `Difficulty_falling_asleep` | Categorical | Frequency of trouble falling asleep |
| `Use_of_electronic_devices_before_bed` | Categorical | Use of electronic devices before sleeping |
| `Night_time_caffeine_consumption` | Categorical | Night-time caffeine intake frequency |
| `Daytime_sleepiness_during_classes` | Categorical | Frequency of daytime sleepiness in class |
| `Hours_spent_daily_on_academic_activities` | Categorical | Daily academic workload in hours |
| `Physical_activity_per_week` | Categorical | Weekly physical activity level |
| `Diet_quality` | Categorical | Self-rated diet quality |
| `Smoking_or_substance_use` | Categorical | Smoking or other substance use frequency |
| `Chronic_illness` | Categorical | Presence of chronic illness |
| `Awareness_of_recommended_sleep` | Categorical | Awareness of recommended sleep duration |
| `Skipped_class_due_to_poor_sleep_or_stress` | Binary/Categorical | Whether classes were skipped due to poor sleep or stress |
| `Impact_of_stress_on_academic_performance` | Categorical | Perceived effect of stress on academic performance |

## Suggested recoding for analysis

To make the data easier to analyze consistently, consider:

- converting `Yes` / `No` fields to standardized binary values
- harmonizing capitalization in `Awareness_of_recommended_sleep`
- deciding whether text responses should be collapsed into ordered categories
- documenting all recoding steps in the methods section
