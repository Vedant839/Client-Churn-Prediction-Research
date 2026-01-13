import json
import random
import datetime

# Removed faker dependency to ensure execution in restricted environments
# fake = Faker()
random.seed(42)  # For reproducibility

# Constants & Enums
INDUSTRIES = [
    "SaaS - Business Intelligence", "SaaS - Cloud & Infrastructure", 
    "SaaS - Marketing & Sales", "SaaS - HR & Operations", 
    "SaaS - Vertical Integration", "IT Services - Managed & Support", 
    "IT Services - Specialized", "SaaS - FinTech", "SaaS - Cybersecurity",
    "SaaS - Project Management", "SaaS - Document Management", "Telecom/Telecom Adjacent"
]

REGIONS = ["North America", "Europe", "Asia Pacific", "Latin America", "Africa", "Middle East"]
SUBSCRIPTION_TIERS = ["Standard", "Professional", "Enterprise"]
PAYMENT_FREQUENCIES = ["Monthly", "Quarterly", "Yearly"]
USAGE_FREQUENCIES = ["Very Low", "Low", "Medium", "High", "Very High"]
COMPLAINT_SEVERITIES = ["None", "Low", "Medium", "High"]

COUNTRIES = [
    "United States", "Canada", "United Kingdom", "Germany", "France", "Australia", 
    "India", "Singapore", "Brazil", "Mexico", "South Africa", "Japan"
]

COMPANY_PREFIXES = ["Tech", "Cloud", "Data", "Cyber", "Net", "Auto", "Smart", "Eco", "Global", "Strat"]
COMPANY_SUFFIXES = ["Systems", "Solutions", "Analytics", "Lab", "Hub", "Soft", "Connect", "Flow", "Sync", "Ops"]

def generate_company_name():
    return f"{random.choice(COMPANY_PREFIXES)}{random.choice(COMPANY_SUFFIXES)} {dict(enumerate(['Inc', 'Corp', 'Ltd', 'LLC'])).get(random.randint(0,3))}"

# Helper to generate dates
def random_date(start, end):
    return start + datetime.timedelta(
        seconds=random.randint(0, int((end - start).total_seconds())))

def generate_record(index):
    # Basic Info
    company_name = generate_company_name()
    client_id = f"CL-{random.randint(2018, 2024)}{index:04d}"
    region = random.choice(REGIONS)
    country = random.choice(COUNTRIES)
    industry = random.choice(INDUSTRIES)
    company_size = random.randint(50, 2000)

    # Contract Details
    start_date = random_date(datetime.date(2018, 1, 1), datetime.date(2023, 12, 31))
    
    # Logic: Churn status (Approx 48% churn rate as per doc)
    is_churned = random.random() < 0.48
    
    if is_churned:
        # Churn date must be after start date
        churn_delay = random.randint(14, 60) * 30 # days roughly
        churn_date = start_date + datetime.timedelta(days=churn_delay)
        if churn_date > datetime.date(2024, 12, 31):
            churn_date = datetime.date(2024, 12, 31) # Cap at current data end
        contract_end_date = churn_date
        status = True
    else:
        churn_date = None
        contract_end_date = None
        status = False

    # Tenure Calculation
    end_calc = contract_end_date if contract_end_date else datetime.date(2024, 12, 31)
    tenure_days = (end_calc - start_date).days
    tenure_months = int(tenure_days / 30.44)
    if tenure_months < 1: tenure_months = 1

    subscription_tier = random.choice(SUBSCRIPTION_TIERS)
    payment_freq = random.choice(PAYMENT_FREQUENCIES)
    
    # Financials
    # Revenue depends loosely on tier
    if subscription_tier == "Enterprise":
        monthly_rev = random.randint(5000, 12000)
    elif subscription_tier == "Professional":
        monthly_rev = random.randint(2500, 6000)
    else:
        monthly_rev = random.randint(1500, 3000)
        
    total_rev = monthly_rev * tenure_months
    
    # Engagement & Support (Correlated with Churn)
    if is_churned:
        usage_freq_val = random.randint(15, 60) # Lower
        support_tickets = random.randint(10, 35) # Higher
        complaint_count = random.randint(2, 13)
        satisfaction = random.uniform(1.0, 6.0)
        nps = random.randint(-80, 20)
    else:
        usage_freq_val = random.randint(50, 98) # Higher
        support_tickets = random.randint(1, 10) # Lower
        complaint_count = random.randint(0, 3)
        satisfaction = random.uniform(7.0, 10.0)
        nps = random.randint(30, 100)
        
    usage_freq_enum = USAGE_FREQUENCIES[min(4, int(usage_freq_val / 20))]
    
    # Derived & Extra
    revenue_loss = monthly_rev * 12 if status else 0
    ltv_pred = monthly_rev * tenure_months # Simplified
    
    record = {
        "company_name": company_name,
        "client_id": client_id,
        "region": region,
        "country": country,
        "industry_sector": industry,
        "company_size": company_size,
        "contract_start_date": str(start_date),
        "contract_end_date": str(contract_end_date) if contract_end_date else None,
        "contract_duration_months": tenure_months,
        "subscription_tier": subscription_tier,
        "payment_frequency": payment_freq,
        "monthly_revenue": monthly_rev,
        "total_revenue_to_date": total_rev,
        "usage_frequency_score": usage_freq_val,
        "usage_frequency_level": usage_freq_enum,
        "support_ticket_count": support_tickets,
        "complaint_count": complaint_count,
        "churn_status": status,
        "churn_date": str(churn_date) if churn_date else None,
        "revenue_loss_due_to_churn": revenue_loss,
        "customer_satisfaction_score": round(satisfaction, 2),
        "net_promoter_score": nps
    }
    
    return record

dataset = [generate_record(i) for i in range(50)]

with open('churn_dataset.json', 'w') as f:
    json.dump(dataset, f, indent=4)

print(f"Generated {len(dataset)} records in churn_dataset.json")
