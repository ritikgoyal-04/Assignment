SCHEME_DETAILS = {
    "मुख्यमंत्री लाडकी बहिण योजना": {
        "benefit": "₹1500 प्रति माह",
        "documents": ["आधार कार्ड", "निवास प्रमाण पत्र"]
    },
    "प्रधानमंत्री जन कल्याण योजना": {
        "benefit": "₹5000 वार्षिक सहायता",
        "documents": ["आधार कार्ड", "आय प्रमाण पत्र"]
    }
}

def get_scheme_details(name):
    return SCHEME_DETAILS.get(name)
