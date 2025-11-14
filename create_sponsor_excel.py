import json
import csv

# Sponsor data organized by category
sponsors_data = [
    # Category, Company Name, Industry, Relevance %, Investment Range, Key Alignment, Contact Priority
    ["Renewable Energy", "Tata Power Solar Systems Ltd.", "Solar Power", "95%", "₹5-8 Lakhs", "SDG 7, Renewable Energy Innovation Challenge", "HIGH"],
    ["Renewable Energy", "Suzlon Energy Limited", "Wind Energy", "90%", "₹3-5 Lakhs", "SDG 7, Hybrid Energy Systems", "MEDIUM"],
    ["Renewable Energy", "ReNew Power", "Solar/Wind/Hydro", "92%", "₹6-10 Lakhs", "SDG 7, 11, 13, Clean Energy", "HIGH"],
    
    ["Technology & AI", "IBM India", "AI, Quantum Computing", "98%", "₹8-12 Lakhs", "Quantum Tech, AI for Climate, SDG 13", "HIGHEST"],
    ["Technology & AI", "Microsoft India", "Cloud, AI, Sustainability", "95%", "₹7-10 Lakhs", "AI for Earth, Climate Data Analytics", "HIGH"],
    ["Technology & AI", "Google India", "AI, Data Analytics", "93%", "₹6-9 Lakhs", "Climate Data, TensorFlow, SDG 13", "HIGH"],
    
    ["Quantum Technology", "QuNu Labs Pvt. Ltd.", "Quantum Communication", "100%", "₹4-6 Lakhs", "Quantum Tech Session (Expert Engaged)", "HIGHEST"],
    ["Quantum Technology", "TIFR (Industry Partnerships)", "Quantum Research", "95%", "₹2-3 Lakhs + In-kind", "Quantum Computing, Academic Partner", "HIGH"],
    
    ["Waste Management", "Ramky Enviro Engineers", "Waste Management", "90%", "₹3-5 Lakhs", "SDG 11, 12, Zero-Waste Challenge", "MEDIUM"],
    ["Waste Management", "Saahas Zero Waste", "Circular Economy", "95%", "₹2-4 Lakhs", "Zero-Waste Ecosystem, SDG 12", "MEDIUM"],
    
    ["Water Technology", "Xylem India", "Water Technology", "92%", "₹4-6 Lakhs", "SDG 6, Smart Water Management", "HIGH"],
    ["Water Technology", "VA Tech Wabag", "Water Treatment", "88%", "₹3-5 Lakhs", "SDG 6, Wastewater Recycling", "MEDIUM"],
    
    ["Electric Mobility", "Tata Motors (EV Division)", "Electric Vehicles", "90%", "₹5-8 Lakhs", "SDG 11, Sustainable Transportation", "HIGH"],
    ["Electric Mobility", "Ather Energy", "Electric Two-Wheelers", "88%", "₹3-5 Lakhs", "SDG 11, Smart Mobility", "MEDIUM"],
    ["Electric Mobility", "Ola Electric", "Electric Mobility", "87%", "₹4-6 Lakhs", "SDG 11, EV Innovation", "MEDIUM"],
    ["Electric Mobility", "Exide Industries", "Battery Technology", "85%", "₹3-4 Lakhs", "Energy Storage, Battery Recycling", "MEDIUM"],
    
    ["Green Building", "L&T Green Buildings", "Sustainable Construction", "87%", "₹5-7 Lakhs", "SDG 11, Smart Eco-City", "HIGH"],
    ["Green Building", "Godrej Green Business Centre", "Green Certification", "90%", "₹2-4 Lakhs", "SDG 11, Sustainable Architecture", "MEDIUM"],
    
    ["Robotics & Automation", "ABB India", "Robotics, Automation", "88%", "₹4-6 Lakhs", "AI & Robotics for Sustainability", "MEDIUM"],
    
    ["Government & PSU", "Ministry of New and Renewable Energy", "Government - Renewable Energy", "95%", "₹3-5 Lakhs + In-kind", "SDG 7, Viksit Bharat 2047", "HIGH"],
    ["Government & PSU", "NCESS", "Earth Sciences Research", "92%", "₹2-3 Lakhs + In-kind", "Climate Data Analytics (Expert Engaged)", "HIGH"],
    ["Government & PSU", "DRDO", "Defense Research", "85%", "₹2-4 Lakhs + In-kind", "Data Analytics (Expert Engaged)", "MEDIUM"],
    
    ["Startups & Innovation", "Infosys Foundation", "Corporate Foundation", "90%", "₹6-10 Lakhs", "Education, Sustainability, Multiple SDGs", "HIGHEST"],
    ["Startups & Innovation", "Wipro EcoEnergy", "Sustainability Solutions", "88%", "₹4-6 Lakhs", "Green Technology, Energy Efficiency", "MEDIUM"],
    ["Startups & Innovation", "Swiggy/Zomato", "Food Tech - Sustainability", "75%", "₹2-4 Lakhs", "Zero-Waste, Sustainable Packaging", "LOW"],
    
    ["Agriculture Tech", "CropIn / Ninjacart", "AgriTech", "80%", "₹2-4 Lakhs", "Smart Irrigation, Precision Farming", "MEDIUM"],
    
    ["Financial Institutions", "YES BANK (YES Foundation)", "Green Finance", "85%", "₹4-6 Lakhs", "Green Finance, Startup Funding", "MEDIUM"],
    ["Financial Institutions", "HDFC Bank (Parivartan)", "Banking CSR", "82%", "₹5-7 Lakhs", "Education, Environmental CSR", "MEDIUM"],
    
    ["International Organizations", "UNDP India", "UN Development", "98%", "₹3-5 Lakhs + In-kind", "All SDGs (3,4,6,7,11,13)", "HIGHEST"],
    ["International Organizations", "World Bank / ADB", "International Finance", "90%", "₹4-6 Lakhs + In-kind", "Climate Finance, SDG Funding", "HIGH"],
]

# Write to CSV
with open('/vercel/sandbox/CU_INNOVFEST_2026_Sponsors.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Category', 'Company Name', 'Industry', 'Relevance Match', 'Investment Range', 'Key Alignment Areas', 'Contact Priority'])
    writer.writerows(sponsors_data)

print("✅ Sponsor database created: CU_INNOVFEST_2026_Sponsors.csv")
print(f"Total sponsors identified: {len(sponsors_data)}")

# Create summary statistics
categories = {}
for row in sponsors_data:
    category = row[0]
    if category not in categories:
        categories[category] = 0
    categories[category] += 1

print("\n📊 Sponsors by Category:")
for category, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):
    print(f"  {category}: {count} sponsors")

# Priority breakdown
priority_counts = {'HIGHEST': 0, 'HIGH': 0, 'MEDIUM': 0, 'LOW': 0}
for row in sponsors_data:
    priority = row[6]
    priority_counts[priority] += 1

print("\n🎯 Priority Breakdown:")
for priority, count in priority_counts.items():
    print(f"  {priority}: {count} sponsors")
