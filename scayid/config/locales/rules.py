"""Profession coherence rules for realistic identity generation."""

from __future__ import annotations

PROFESSION_PROFILES: dict[str, dict[str, object]] = {
    "Cybersecurity Engineer": {
        "salary_range": (8000, 15000),
        "company_sizes": ["51-200", "201-500", "500+"],
        "industries": ["Technology", "Finance", "Defense", "Cybersecurity"],
        "interests": ["Pen testing", "CTF", "Malware analysis", "Ethical hacking"],
        "employment_status": "Employed",
    },
    "Software Developer": {
        "salary_range": (6000, 14000),
        "company_sizes": ["11-50", "51-200", "201-500"],
        "industries": ["Technology", "SaaS", "E-commerce"],
        "interests": ["Open source coding", "AI & machine learning", "Retro gaming"],
        "employment_status": "Employed",
    },
    "Data Analyst": {
        "salary_range": (5000, 11000),
        "company_sizes": ["51-200", "201-500", "500+"],
        "industries": ["Finance", "Healthcare", "Retail"],
        "interests": ["Data visualization", "Machine learning", "Statistics"],
        "employment_status": "Employed",
    },
    "Student": {
        "salary_range": (0, 2000),
        "company_sizes": ["1-10"],
        "industries": ["Education"],
        "interests": ["Study groups", "Campus events", "Part-time work"],
        "employment_status": "Student",
    },
    "Penetration Tester": {
        "salary_range": (9000, 16000),
        "company_sizes": ["11-50", "51-200", "201-500"],
        "industries": ["Cybersecurity", "Consulting", "Defense"],
        "interests": ["Bug bounty hunting", "Red teaming", "Exploit development"],
        "employment_status": "Employed",
    },
}

DEFAULT_PROFILE: dict[str, object] = {
    "salary_range": (3000, 9000),
    "company_sizes": ["11-50", "51-200", "201-500"],
    "industries": ["Technology", "Services", "Retail", "Healthcare"],
    "interests": [
        "Travel",
        "Photography",
        "Fitness",
        "Cooking",
        "Reading",
        "Music",
    ],
    "employment_status": "Employed",
}

COUNTRY_LOCALES: dict[str, list[str]] = {
    "US": ["en_US"],
    "UK": ["en_GB"],
    "GB": ["en_GB"],
    "CA": ["en_CA"],
    "AU": ["en_AU"],
    "DE": ["de_DE"],
    "FR": ["fr_FR"],
    "ES": ["es_ES"],
    "IT": ["it_IT"],
    "SA": ["ar_SA"],
    "AE": ["ar_AA"],
    "JP": ["ja_JP"],
    "BR": ["pt_BR"],
    "IN": ["en_IN"],
    "MX": ["es_MX"],
}

DEFAULT_LOCALES = ["en_US"]

ZODIAC_SIGNS = [
    "Aries",
    "Taurus",
    "Gemini",
    "Cancer",
    "Leo",
    "Virgo",
    "Libra",
    "Scorpio",
    "Sagittarius",
    "Capricorn",
    "Aquarius",
    "Pisces",
]

USER_AGENTS = {
    "Windows": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    ),
    "macOS": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_3) AppleWebKit/605.1.15 "
        "(KHTML, like Gecko) Version/17.2 Safari/605.1.15"
    ),
    "Linux": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    ),
}

SYSTEMS = ["Windows 11 Pro", "macOS Sonoma", "Ubuntu 22.04 LTS"]

SECURITY_QUESTIONS = [
    ("What was your first pet's name?", "Shadow"),
    ("What city were you born in?", "Springfield"),
    ("What is your mother's maiden name?", "Johnson"),
    ("What was the name of your first school?", "Lincoln Elementary"),
]
