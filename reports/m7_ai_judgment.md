# M7 – AI Judgment and Human Validation

## Where AI Helped

AI assistance was used to support:
- Understanding the business questions and converting them into analysis steps.
- Identifying useful data quality checks.
- Developing Python analysis scripts.
- Structuring unit economics and experiment analysis.
- Explaining statistical results and organizing business recommendations.
- Preparing the dashboard and report structure.

## Where Human Judgment Was Required

Human review was important for:
- Understanding the meaning of the source data and business definitions.
- Confirming that night means 00:00 to 03:59 IST.
- Checking timestamp conversion into Indian Standard Time.
- Deciding how duplicate order IDs and test orders should be handled.
- Including fixed night store costs, including zero-order store-nights.
- Checking that the experiment denominator included all assigned users.
- Reviewing whether statistical significance translated into a useful business decision.

## Important Validation Examples

1. Duplicate diagnostics and sequential cleaning produced different row-removal figures. Both were retained with their correct definitions.
2. Night store costs were included in contribution calculations, including costs from zero-order store-nights.
3. Free delivery increased order frequency, but reduced contribution per assigned user.
4. Signup-age imbalance was identified as a limitation in the experiment.
5. The final recommendation was based on contribution impact, not order growth alone.

## Limitations

- The experiment showed an imbalance in signup age between groups.
- The final weekly experiment period was partial.
- Shared fixed store costs were not allocated separately to experiment groups.
- Observed weekly changes do not independently prove a novelty effect.

## Final Judgment

AI was useful for speeding up analysis, coding and interpretation. However, business definitions, data cleaning decisions, cost assumptions and final recommendations required human review and validation.

AI-generated outputs were treated as analysis support, not automatically accepted as correct.
