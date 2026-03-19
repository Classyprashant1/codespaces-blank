documents = {
    "passport": [
        "Aadhar Card",
        "PAN Card", 
        "Voter ID",
        "Birth Certificate",
        "Passport Size Photos (4)",
        "Police Verification Certificate"
    ],
    "driving license": [
        "Aadhar Card",
        "Address Proof (Ration Card/Electricity Bill)",
        "Age Proof (Birth Certificate)",
        "Learner License",
        "Medical Certificate"
    ],
    "voter id": [
        "Aadhar Card",
        "Age Proof",
        "Address Proof",
        "Passport Size Photo"
    ],
    "pan card": [
        "Aadhar Card",
        "Photograph",
        "Birth Date Proof"
    ],
    "ration card": [
        "Aadhar Card (Family)",
        "Income Certificate",
        "Address Proof",
        "Photo"
    ]
}

schemes = [
    {
        "name": "PM Yuva Yojana",
        "min_age": 18,
        "max_age": 35,
        "documents": ["Aadhar", "Income Certificate", "Bank Account"],
        "apply": "https://pmuy.gov.in/",
        "desc": "Youth employment scheme"
    },
    {
        "name": "Senior Citizen Pension",
        "min_age": 60,
        "max_age": 100,
        "documents": ["Aadhar", "Age Proof", "Bank Passbook"],
        "apply": "State Pension Portal",
        "desc": "Monthly pension for seniors"
    },
    {
        "name": "PM Awas Yojana",
        "min_age": 18,
        "max_age": 65,
        "documents": ["Aadhar", "Income Certificate", "Land Documents"],
        "apply": "https://pmaymis.gov.in/",
        "desc": "Housing for all"
    }
]