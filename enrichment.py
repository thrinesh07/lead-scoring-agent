
import pandas as pd

# Simulated company → email domain mapping
COMPANY_DOMAIN_MAP = {
    "ABC Biotech": "abcbiotech.com",
    "NeoPharma": "neopharma.com",
    "StartupX": "startupx.io",
    "OncoNova": "onconova.com",
    "TheraGen": "theragen.co.uk",
    "BioHelix": "biohelix.eu",
    "HepatoTech": "hepatotech.com",
    "EarlyBio": "earlybio.ai",
    "GenovaBio": "genovabio.com",
    "CardioLife": "cardiolife.com"
}

# Major life-science hubs
LIFE_SCIENCE_HUBS = [
    "boston",
    "cambridge",
    "basel",
    "bay area",
    "san diego",
    "uk golden triangle"
]


def generate_business_email(name, company):
    """
    Generate realistic business email:
    first.last@company.com
    """
    domain = COMPANY_DOMAIN_MAP.get(company, "company.com")
    parts = name.lower().replace(".", "").split()

    if len(parts) >= 2:
        first, last = parts[0], parts[1]
    else:
        first = parts[0]
        last = "user"

    return f"{first}.{last}@{domain}"


def classify_work_mode(person_location, company_hq):
    """
    Classify Remote vs Onsite
    """
    if person_location.lower() in company_hq.lower():
        return "Onsite"
    return "Remote"


def detect_hub(company_hq):
    """
    Detect if company HQ is in a life-science hub
    """
    return any(hub in company_hq.lower() for hub in LIFE_SCIENCE_HUBS)


def enrich_leads(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply enrichment pipeline to leads
    """
    enriched_df = df.copy()

    enriched_df["email"] = enriched_df.apply(
        lambda row: generate_business_email(row["name"], row["company"]), axis=1
    )

    enriched_df["work_mode"] = enriched_df.apply(
        lambda row: classify_work_mode(row["person_location"], row["company_hq"]), axis=1
    )

    enriched_df["company_in_hub"] = enriched_df["company_hq"].apply(detect_hub)

    return enriched_df


# Local test
if __name__ == "__main__":
    df = pd.read_csv("data/leads.csv")
    df = enrich_leads(df)
    print(df[["name", "email", "work_mode", "company_in_hub"]])
