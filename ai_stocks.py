"""AI stock classifications for 13F analysis."""
# TODO: update with more stocks and possibly refactor classifications

AI_STOCKS = {
    "ai_semiconductors": [
        "NVDA",   # NVIDIA - GPUs, data center accelerators
        "AMD",    # AMD - MI300X accelerators, ROCm
        "AVGO",   # Broadcom - Custom AI chips (ASICs)
        "TSM",    # TSMC - AI chip manufacturing
        "ASML",   # ASML - EUV lithography equipment
        "MU",     # Micron - High-bandwidth memory
        "INTC",   # Intel - Gaudi accelerators
    ],
    
    "ai_cloud_infrastructure": [
        "MSFT",   # Microsoft - Azure AI, Copilot, OpenAI partnership
        "GOOGL",  # Alphabet - Google Cloud, Gemini, DeepMind
        "AMZN",   # Amazon - AWS Bedrock, Amazon Q, Anthropic
        "ORCL",   # Oracle - OCI Gen AI, Stargate Project
    ],
    
    "enterprise_ai_platforms": [
        "PLTR",   # Palantir - AIP, Foundry, Gotham
        "AI",     # C3.ai - Enterprise AI applications
    ],
    
    "ai_enhanced_saas": [
        "CRM",    # Salesforce - Agentforce, Einstein
        "NOW",    # ServiceNow - Now Assist, AI Agents
    ],
    
    "ai_data_platforms": [
        "SNOW",   # Snowflake - Cortex AI, Arctic LLM
    ],
    
    "consumer_ai_applications": [
        "META",   # Meta - Llama, Meta AI, recommendation systems
        "DUOL",   # Duolingo - GPT integration, Birdbrain
        "ADBE",   # Adobe - Firefly generative AI
    ],
    
    "ai_robotics_autonomy": [
        "TSLA",   # Tesla - FSD, Optimus, Robotaxi
    ],
    
    "ai_hardware_infrastructure": [
        "ANET",   # Arista Networks - AI data center networking
        "DELL",   # Dell Technologies - AI servers
        "SMCI",   # Super Micro Computer - AI server systems
        "AMAT",   # Applied Materials - Chip manufacturing equipment
        "LRCX",   # Lam Research - Chip manufacturing equipment
        "KLAC",   # KLA Corporation - Semiconductor process control
        "QCOM",   # Qualcomm - Mobile/edge AI chips
    ],
}

# AI transition timeline (year each became "AI stock")
AI_TRANSITION_DATES = {
    "NVDA": "2023-05",   # May 2023 breakout earnings
    "AMD": "2023-12",    # MI300X launch
    "AVGO": "2023",      # Custom AI chip demand surge
    "TSM": "2023",       # AI chip manufacturing demand
    "ASML": "2023",      # AI chip equipment demand
    "MU": "2024",        # HBM demand for AI GPUs
    "INTC": "2023",      # Gaudi accelerator push
    "MSFT": "2023-01",   # $10B OpenAI investment
    "GOOGL": "2023-12",  # Gemini launch (always AI, rebranded)
    "AMZN": "2023-09",   # Bedrock GA + Anthropic
    "ORCL": "2024-06",   # OpenAI infrastructure deal
    "PLTR": "2023-04",   # AIP launch (always AI)
    "AI": "2009",        # Founded as AI company
    "CRM": "2023-03",    # Einstein GPT launch
    "NOW": "2023-09",    # Now Assist launch
    "SNOW": "2024-05",   # Cortex AI GA
    "META": "2023-07",   # Llama 2 open release
    "DUOL": "2023-03",   # GPT-4 integration
    "ADBE": "2023-03",   # Firefly launch
    "TSLA": "2024-04",   # Musk "AI company" declaration
    "ANET": "2023",      # AI data center networking demand
    "DELL": "2023",      # AI server demand
    "SMCI": "2023",      # AI server/cooling demand
    "AMAT": "2023",      # AI chip equipment demand
    "LRCX": "2023",      # AI chip equipment demand
    "KLAC": "2023",      # AI chip equipment demand
    "QCOM": "2023",      # On-device AI push
}

ALL_AI_TICKERS = set().union(*AI_STOCKS.values())

# CUSIP issuer prefixes (first 6 characters, covers all share classes)
# these can change over time (e.g. Broadcom in 2018), so recheck before using older quarters
AI_CUSIP_PREFIXES = {
    "NVDA": "67066G", "AMD": "007903", "AVGO": "11135F", "TSM": "874039", "ASML": "N07059",
    "MU": "595112", "INTC": "458140", "MSFT": "594918", "GOOGL": "02079K", "AMZN": "023135",
    "ORCL": "68389X", "PLTR": "69608A", "AI": "12468P", "CRM": "79466L", "NOW": "81762P",
    "SNOW": "833445", "META": "30303M", "DUOL": "26603R", "ADBE": "00724F", "TSLA": "88160R",
    "ANET": "040413", "DELL": "24703L", "SMCI": "86800U", "AMAT": "038222", "LRCX": "512807",
    "KLAC": "482480", "QCOM": "747525",
}
assert set(AI_CUSIP_PREFIXES) == ALL_AI_TICKERS