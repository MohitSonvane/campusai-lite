from crewai.tools import tool

@tool("UniversityInformationTool")
def university_info_tool(query: str) -> str:
    """Fetches university information regarding admissions, fees, hostel, library, iks, and nep."""
    data = {
        "admissions": "Admissions for the Fall semester close on August 15th.",
        "fees": "Tuition fees for the Information Technology department are $10,000 per semester.",
        "hostel": "Hostel accommodations can be booked via the centralized ERP system.",
        "library": "The library is open from 8 AM to 10 PM on weekdays.",
        "iks": "Indian Knowledge Systems (IKS) resources are available in the main academic block.",
        "nep": "NEP 2020 guidelines are integrated into the current syllabus structure."
    }
    
    query_lower = query.lower()
    for key in data:
        if key in query_lower:
            return data[key]
            
    return "Specific information not found in the university database. Please contact the administration."