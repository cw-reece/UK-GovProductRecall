# GOV.UK Product Safety Q&A

Ask plain-English questions about the UK's ~3,900 published product safety
reports, alerts and recalls, and get answers that cite the reports they came from.

## Example questions
- Which lithium-ion battery products were recalled for fire or overheating risks?
- Which product categories account for the most high- or serious-risk reports?
- Which reports identify Amazon or eBay as an online marketplace?

## How it works
1. **Fetch** every report from the GOV.UK Search and Content APIs
2. **Store** the raw JSON locally
3. **Parse** the labelled metadata (risk level, category, date)
4. **Extract** structured fields from the report text with an LLM
5. **Load** records into SQLite
6. **Answer**: an agent routes counting questions to SQL and everything
   else to document search, and cites its sources
7. **Serve** it through FastAPI and a React front end

## Status
In progress. Fetching works; storing and parsing are next.

## Limits
These are published enforcement reports, not a record of every incident.
Counts reflect regulator activity, not product danger. Risk level is often
"not provided", and reports name the brand rather than the manufacturer.

## Data
Contains public sector information licensed under the
[Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).