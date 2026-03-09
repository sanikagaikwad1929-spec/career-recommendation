import streamlit as st
import pandas as pd
import numpy as np

# Load the dataset
@st.cache_data
def load_data():
    return pd.read_csv("dataset.csv")

df = load_data()

# Expanded Taxonomy with 200+ subject-specific interests (Sync with generator)
taxonomy = {
    "Science": {
        "Organic Chemistry": ["Chemical Reactions", "Synthesis", "Lab Techniques", "Molecular Structure", "Safety"],
        "Inorganic Chemistry": ["Coordination Compounds", "Periodic Table", "Crystal Field Theory", "Material Science", "Analysis"],
        "Physical Chemistry": ["Thermodynamics", "Quantum Mechanics", "Kinetics", "Spectroscopy", "Mathematical Modeling"],
        "Analytical Chemistry": ["Chromatography", "Mass Spectrometry", "Titration", "Quality Control", "Sampling"],
        "Quantum Physics": ["Wave Mechanics", "Particle Physics", "Mathematical Logic", "Research", "Computation"],
        "Classical Mechanics": ["Statics", "Dynamics", "Fluid Mechanics", "Problem Solving", "Engineering Principles"],
        "Electromagnetism": ["Circuit Theory", "Field Analysis", "Optics", "Signal Processing", "Technical Design"],
        "Nuclear Physics": ["Radioactivity", "Fission/Fusion", "Radiation Safety", "Isotope Analysis", "Instrumentation"],
        "Thermodynamics": ["Heat Transfer", "Energy Conversion", "Entropy", "Statistical Mechanics", "Phase Equilibrium"],
        "Molecular Biology": ["DNA Sequencing", "Cell Culture", "Genetics", "Lab Automation", "Biochemistry"],
        "Microbiology": ["Bacteriology", "Virology", "Immunology", "Microscopy", "Sterilization"],
        "Genetics": ["CRISPR", "Gene Mapping", "Population Genetics", "Bioinformatics", "Ethics"],
        "Botany": ["Plant Physiology", "Taxonomy", "Ecology", "Field Research", "Horticulture"],
        "Zoology": ["Animal Anatomy", "Ethology", "Evolutionary Biology", "Dissection", "Conservation"],
        "Human Anatomy": ["Physiology", "Medical Terminology", "Diagnostic Skills", "Patient Care", "Surgical Basics"],
        "Cell Biology": ["Organelle Function", "Cell Signaling", "Microscopy", "Biochemistry", "Metabolism"],
        "Calculus": ["Integration", "Differentiation", "Differential Equations", "Optimization", "Analysis"],
        "Linear Algebra": ["Matrix Theory", "Vector Spaces", "Algorithms", "Data Transformation", "Logic"],
        "Statistics": ["Probability", "Hypothesis Testing", "Regression", "Data Cleaning", "Visualization"],
        "Number Theory": ["Cryptography", "Prime Numbers", "Modular Arithmetic", "Algorithms", "Logic"],
        "Abstract Algebra": ["Group Theory", "Ring Theory", "Field Theory", "Logic", "Mathematical Proofs"],
        "Computer Programming": ["Python/Java", "Algorithms", "Data Structures", "Debugging", "Software Design"],
        "Artificial Intelligence": ["Machine Learning", "Neural Networks", "NLP", "Robotics", "Ethical AI"],
        "Cybersecurity": ["Network Security", "Ethical Hacking", "Cryptography", "Risk Assessment", "Compliance"],
        "Cloud Computing": ["AWS/Azure", "Virtualization", "Networking", "DevOps", "Server Management"],
        "Data Science": ["Big Data", "SQL", "Predictive Modeling", "Tableau", "Statistical Analysis"],
        "Blockchain Technology": ["Smart Contracts", "Cryptography", "Distributed Ledgers", "Solidity", "Decentralization"],
        "Astrophysics": ["Cosmology", "Observational Astronomy", "General Relativity", "Data Analysis", "Instrumentation"],
        "Geology": ["Mineralogy", "Seismology", "Stratigraphy", "Field Mapping", "GIS"],
        "Environmental Science": ["Sustainability", "Pollution Control", "Climate Modeling", "Impact Assessment", "Policy"],
        "Biotechnology": ["Bioprocess Engineering", "Tissue Culture", "Bio-safety", "Fermentation", "R&D"],
        "Pharmacology": ["Drug Design", "Toxicology", "Clinical Trials", "Pharmacokinetics", "Pharmacy Law"],
        "Nursing Science": ["Patient Care", "Clinical Skills", "Emergency Medicine", "Pharmacology", "Ethics"],
        "Forensic Science": ["Crime Scene Investigation", "DNA Analysis", "Toxicology", "Ballistics", "Legal Evidence"],
        "Horticulture": ["Plant Breeding", "Greenhouse Management", "Soil Science", "Pest Control", "Landscape Design"],
        "Agronomy": ["Crop Management", "Irrigation", "Agri-Business", "Sustainable Farming", "Soil Fertility"],
        "Civil Engineering": ["Structural Analysis", "Surveying", "AutoCAD", "Construction Management", "Geotechnics"],
        "Mechanical Engineering": ["Thermodynamics", "Fluid Dynamics", "Solid Mechanics", "CAD/CAM", "Manufacturing"],
        "Electrical Engineering": ["Power Systems", "Control Systems", "Electronics", "Circuit Design", "Signal Processing"],
        "Chemical Engineering": ["Process Control", "Mass Transfer", "Reaction Engineering", "Plant Design", "Safety"],
        "Aerospace Engineering": ["Aerodynamics", "Propulsion", "Avionics", "Structural Mechanics", "Flight Simulation"],
        "Robotics": ["Mechatronics", "Control Algorithms", "Computer Vision", "Sensors", "AI Integration"],
        "Marine Biology": ["Oceanography", "Marine Ecology", "Conservation", "Diving/Fieldwork", "Ichthyology"],
        "Neuroscience": ["Neuroanatomy", "Cognitive Psychology", "Electrophysiology", "Research Methods", "Data Analysis"],
        "Biomedical Science": ["Pathology", "Medical Imaging", "Immunology", "Clinical Biochemistry", "Lab Management"],
        "Teaching (Science)": ["Pedagogy", "Subject Mastery", "Classroom Management", "Lesson Planning", "Assessment"],
        "Food Science": ["Nutrition", "Food Safety", "Processing", "Quality Control", "Packaging"],
        "Textile Science": ["Fiber Science", "Dyeing", "Garment Construction", "Quality Assurance", "Sustainability"],
        "Dairy Technology": ["Milk Processing", "Quality Control", "Dairy Chemistry", "Microbiology", "Plant Management"],
        "Optometry": ["Vision Science", "Eye Examination", "Contact Lens Fitting", "Ocular Anatomy", "Clinical Practice"],
        "Physiotherapy": ["Exercise Therapy", "Anatomy", "Manual Therapy", "Rehabilitation", "Patient Assessment"],
        "Radiology": ["Imaging Techniques", "Radiation Safety", "Anatomy", "Diagnosis", "Equipment Operation"],
        "Virology": ["Virus Structure", "Vaccine Development", "Epidemiology", "Lab Safety", "Genetics"],
        "Entomology": ["Insect Biology", "Pest Management", "Ecology", "Taxonomy", "Field Sampling"],
        "Meteorology": ["Weather Forecasting", "Atmospheric Physics", "Climate Analysis", "Satellite Imaging", "Data Modeling"],
        "Oceanography": ["Marine Geology", "Physical Oceanography", "Chemical Oceanography", "Hydrography", "Remote Sensing"],
        "Seismology": ["Earthquake Analysis", "Geophysics", "Signal Processing", "Structural Engineering", "Risk Mapping"],
        "Paleontology": ["Fossil Analysis", "Evolutionary History", "Stratigraphy", "Fieldwork", "Museum Curation"],
        "Immunology": ["Antibody Research", "Cellular Immunity", "Vaccinology", "Diagnostic Tests", "Pathology"],
        "Pathology": ["Tissue Analysis", "Histology", "Cytology", "Diagnosis", "Lab Techniques"],
        "Epidemiology": ["Public Health", "Statistical Analysis", "Disease Control", "Research Methods", "Ethics"],
        "Bioinformatics": ["Genomics", "Sequence Analysis", "Database Management", "Algorithms", "Programming"],
        "Nanotechnology": ["Material Synthesis", "Microscopy", "Quantum Effects", "Drug Delivery", "Fabrication"],
        "Toxicology": ["Chemical Safety", "Forensic Analysis", "Risk Assessment", "Biochemistry", "Regulations"],
        "Ecology": ["Biodiversity", "Ecosystem Modeling", "Conservation", "Field Methods", "GIS"],
        "Forestry": ["Silviculture", "Wildlife Management", "Forest Policy", "Surveying", "Sustainability"],
        "Fisheries Science": ["Aquaculture", "Fish Biology", "Marine Resource Management", "Water Quality", "Processing"],
        "Soil Science": ["Pedology", "Soil Chemistry", "Fertility Management", "Conservation", "Microbiology"]
    },
    "Commerce": {
        "Financial Accounting": ["Bookkeeping", "Tally", "GST Compliance", "Financial Statements", "Auditing"],
        "Corporate Law": ["Company Act", "Legal Drafting", "Compliance", "Contract Law", "Governance"],
        "Macroeconomics": ["Monetary Policy", "Fiscal Policy", "Economic Modeling", "International Trade", "Statistics"],
        "Microeconomics": ["Consumer Behavior", "Market Structures", "Price Theory", "Optimization", "Decision Analysis"],
        "Business Management": ["Leadership", "Strategy", "Operations", "Team Management", "Negotiation"],
        "Marketing": ["Brand Management", "Consumer Research", "Digital Marketing", "Sales Strategy", "Advertising"],
        "Human Resources": ["Recruitment", "Payroll", "Labor Laws", "Training", "Employee Relations"],
        "Banking": ["Retail Banking", "Credit Analysis", "Investment Banking", "Compliance", "Customer Relations"],
        "Insurance": ["Risk Assessment", "Underwriting", "Claims Management", "Actuarial Basics", "Policy Analysis"],
        "Stock Market": ["Technical Analysis", "Fundamental Analysis", "Portfolio Management", "Trading", "Regulations"],
        "Auditing": ["Internal Audit", "Statutory Audit", "Tax Audit", "Risk Management", "Ethics"],
        "Direct Taxation": ["Income Tax", "Tax Planning", "Compliance", "Legal Research", "Filing"],
        "Indirect Taxation": ["GST", "Customs Duty", "Taxation Policy", "Compliance", "Advisory"],
        "Cost Accountancy": ["Budgeting", "Variance Analysis", "Process Costing", "Management Accounting", "Optimization"],
        "Business Analytics": ["Excel", "SQL", "Tableau", "Data Visualization", "Problem Solving"],
        "E-commerce": ["Online Sales", "Inventory Management", "Platform Management", "Digital Payments", "Logistics"],
        "Supply Chain Management": ["Logistics", "Procurement", "Warehousing", "Vendor Management", "Optimization"],
        "International Business": ["Export/Import", "Global Marketing", "Forex", "Cultural Intelligence", "Trade Laws"],
        "Entrepreneurship": ["Business Planning", "Fundraising", "Networking", "Risk Management", "Innovation"],
        "Public Relations": ["Communication", "Media Relations", "Crisis Management", "Event Planning", "Copywriting"],
        "Digital Marketing": ["SEO", "SEM", "Content Strategy", "Social Media", "Analytics"],
        "Financial Modeling": ["Excel", "Valuation", "Equity Research", "Forecasting", "Investment Analysis"],
        "Investment Banking": ["M&A", "Capital Markets", "Due Diligence", "Pitching", "Valuation"],
        "Wealth Management": ["Portfolio Advisory", "Tax Efficiency", "Estate Planning", "Relationship Management", "Retirement Planning"],
        "Actuarial Science": ["Probability", "Financial Math", "Risk Modeling", "Insurance", "Statistics"],
        "Company Secretaryship": ["Secretarial Audit", "Corporate Governance", "Board Procedures", "Legal Compliance", "Drafting"],
        "Hospital Management": ["Healthcare Admin", "Patient Flow", "Compliance", "Finance", "HR"],
        "Retail Management": ["Store Operations", "Merchandising", "Customer Service", "Sales Analysis", "Staffing"],
        "Real Estate Management": ["Property Valuation", "Sales", "Legal Docs", "Market Trends", "Facility Management"],
        "Hotel Management": ["Front Office", "Housekeeping", "F&B Service", "Management", "Etiquette"],
        "Event Management": ["Planning", "Budgeting", "Coordination", "Marketing", "Vendor Relations"],
        "Teaching (Commerce)": ["Pedagogy", "Subject Mastery", "Communication", "Assessment", "Curriculum Design"],
        "Chartered Accountancy": ["Advanced Accounting", "Auditing", "Corporate Law", "Strategic Management", "Taxation"],
        "Business Ethics": ["Corporate Responsibility", "Governance", "Moral Reasoning", "Compliance", "Sustainability"],
        "Office Management": ["Administration", "Record Keeping", "Communication", "Software Skills", "Organization"],
        "Logistics": ["Transportation", "Distribution", "Inventory Control", "Freight Forwarding", "Operations"],
        "Foreign Trade": ["Export Documentation", "Customs", "Global Trade Policy", "Forex Management", "International Marketing"],
        "Public Finance": ["Tax Policy", "Government Budgeting", "Fiscal Federalism", "Debt Management", "Public Policy"],
        "Industrial Economics": ["Market Structure", "Game Theory", "Antitrust Policy", "Pricing Strategy", "Productivity Analysis"],
        "Labor Economics": ["Wage Theory", "Employment Trends", "Trade Unions", "Labor Laws", "Human Capital"],
        "Financial Markets": ["Derivatives", "Commodities", "Fixed Income", "Market Microstructure", "Regulation"],
        "Portfolio Management": ["Asset Allocation", "Risk Adjusted Returns", "Security Analysis", "Performance Evaluation", "Excel"],
        "Private Equity": ["LBO Modeling", "Growth Capital", "Operational Improvement", "Deal Structuring", "Investment Thesis"],
        "Strategic Management": ["Competitive Advantage", "SWOT Analysis", "Change Management", "Corporate Strategy", "Leadership"],
        "Operations Management": ["Process Optimization", "Quality Control", "Six Sigma", "Project Management", "ERP"],
        "Consumer Behavior": ["Market Psychology", "Buying Motives", "Perception Analysis", "Brand Loyalty", "Research"],
        "Advertising": ["Media Planning", "Copywriting", "Campaign Management", "Brand Positioning", "Creativity"],
        "Sales Management": ["Lead Generation", "Negotiation", "CRM", "Sales Forecasting", "Closing Skills"],
        "Project Management": ["Agile/Scrum", "Budgeting", "Risk Management", "Stakeholder Coordination", "Scheduling"],
        "Information Systems": ["Database Management", "IT Strategy", "ERP Systems", "Cybersecurity Management", "Data Privacy"],
        "E-Business": ["Online Strategy", "Digital Payments", "Customer Experience", "SEO/SEM", "Inventory Control"],
        "Business Communication": ["Professional Writing", "Public Speaking", "Interpersonal Skills", "Corporate Etiquette", "Presentation"],
        "Commercial Law": ["Contract Law", "IPR", "Banking Laws", "Arbitration", "Legal Drafting"],
        "Tally & ERP": ["Inventory Accounting", "Voucher Entry", "GST Reports", "Payroll Management", "ERP Implementation"],
        "Banking Laws": ["RBI Regulations", "Negotiable Instruments", "Insolvency", "Compliance", "Anti-Money Laundering"],
        "Cost Management": ["Process Costing", "Standard Costing", "Activity Based Costing", "Waste Reduction", "Profitability Analysis"],
        "Inventory Management": ["EOQ Model", "Stock Control", "Warehouse Layout", "Vendor Coordination", "Just-In-Time"],
        "Risk Management": ["Credit Risk", "Market Risk", "Operational Risk", "Hedging", "Compliance"],
        "Internal Audit": ["Process Review", "Compliance Check", "Internal Controls", "Fraud Detection", "Reporting"],
        "Forensic Accounting": ["Fraud Investigation", "Litigation Support", "Asset Tracing", "Audit Evidence", "Ethics"],
        "Tax Planning": ["Deductions", "Tax Savings", "Legal Compliance", "Investment Advice", "Filing"],
        "Management Consulting": ["Problem Solving", "Framework Analysis", "Client Presentation", "Strategic Advice", "Industry Research"],
        "Global Supply Chain": ["International Logistics", "Trade Compliance", "Global Sourcing", "Risk Mitigation", "Optimization"],
        "Logistics Analytics": ["Route Optimization", "Inventory Forecasting", "Data Visualization", "SQL", "Cost Modeling"],
        "Procurement": ["Strategic Sourcing", "Vendor Negotiation", "Contract Management", "Sustainability", "Cost Analysis"]
    },
    "Arts": {
        "English Literature": ["Critical Analysis", "Creative Writing", "Literary Theory", "Research", "Editing"],
        "History": ["Historical Research", "Archival Analysis", "Writing", "Paleography", "Contextualization"],
        "Political Science": ["Political Theory", "Comparative Politics", "Policy Analysis", "Governance", "Research"],
        "Sociology": ["Social Research", "Cultural Analysis", "Demography", "Theory", "Observation"],
        "Psychology": ["Behavioral Analysis", "Counseling", "Research Methods", "Assessment", "Ethics"],
        "Philosophy": ["Critical Thinking", "Logic", "Ethics", "Epistemology", "Writing"],
        "Geography": ["Cartography", "GIS", "Environmental Studies", "Human Geography", "Fieldwork"],
        "Archaeology": ["Excavation", "Artifact Analysis", "Historical Research", "GIS", "Conservation"],
        "Anthropology": ["Cultural Research", "Linguistics", "Physical Anthropology", "Ethnography", "Fieldwork"],
        "Economics (Arts)": ["Development Economics", "Public Policy", "Econometrics", "Research", "Statistics"],
        "Journalism": ["Reporting", "Interviewing", "Ethics", "News Writing", "Media Literacy"],
        "Mass Communication": ["Public Relations", "Advertising", "Media Production", "Communication Theory", "Digital Media"],
        "Fine Arts": ["Painting", "Sculpting", "Art History", "Aesthetics", "Creative Expression"],
        "Graphic Design": ["Layout", "Typography", "Adobe Suite", "Visual Communication", "Branding"],
        "Interior Design": ["Space Planning", "Color Theory", "AutoCAD", "Material Selection", "Lighting"],
        "Fashion Design": ["Illustration", "Pattern Making", "Textiles", "Garment Construction", "Trend Analysis"],
        "Animation": ["Character Design", "3D Modeling", "Rigging", "Storyboarding", "Rendering"],
        "Film Making": ["Direction", "Cinematography", "Screenwriting", "Editing", "Production"],
        "Photography": ["Composition", "Lighting", "Post-Processing", "Equipment Knowledge", "Visual Storytelling"],
        "Music": ["Instrumental/Vocal Skill", "Music Theory", "Composition", "Performance", "Recording"],
        "Dance": ["Choreography", "Performance", "Physical Fitness", "Music Theory", "Cultural History"],
        "Performing Arts": ["Acting", "Voice Modulation", "Stage Presence", "Improvisation", "Character Study"],
        "Law": ["Legal Reasoning", "Drafting", "Litigation", "Research", "Public Speaking"],
        "Public Policy": ["Policy Evaluation", "Economics", "Governance", "Strategic Planning", "Statistics"],
        "Social Work": ["Community Outreach", "Advocacy", "Case Management", "Empathy", "Social Justice"],
        "Linguistics": ["Phonetics", "Syntax", "Sociolinguistics", "Translation", "Fieldwork"],
        "Foreign Languages": ["Translation", "Interpretation", "Cultural Fluency", "Teaching", "Writing"],
        "Library Science": ["Information Management", "Cataloging", "Archiving", "Database Management", "Customer Service"],
        "Culinary Arts": ["Cooking Techniques", "Food Safety", "Menu Planning", "Kitchen Management", "Pastry Skills"],
        "Tourism Management": ["Travel Planning", "Itinerary Design", "Customer Service", "Geography", "Cultural Heritage"],
        "UI/UX Design": ["User Research", "Wireframing", "Prototyping", "Visual Design", "Usability Testing"],
        "Visual Arts": ["Drawing", "Digital Illustration", "Art Criticism", "Exhibition Planning", "Concept Art"],
        "Teaching (Arts)": ["Pedagogy", "Subject Mastery", "Communication", "Patience", "Creativity"],
        "Diplomacy": ["Negotiation", "International Relations", "Public Speaking", "Protocol", "Foreign Languages"],
        "Ancient History": ["Epigraphy", "Numismatics", "Classical Languages", "Archaeology", "Research"],
        "Creative Writing": ["Storytelling", "Editing", "Poetry", "Screenwriting", "Publishing"],
        "Gender Studies": ["Social Theory", "Advocacy", "Research", "Cultural Analysis", "Policy"],
        "Criminology": ["Criminal Behavior", "Forensics", "Legal Knowledge", "Research", "Sociology"],
        "Theology": ["Religious Studies", "Ethics", "Philosophy", "History", "Counseling"],
        "Humanities": ["Interdisciplinary Research", "Critical Thinking", "Writing", "Cultural Awareness", "Ethics"],
        "Museology": ["Museum Curation", "Archiving", "Exhibit Design", "Historical Research", "Public Engagement"],
        "Public Administration": ["Policy Implementation", "Governance", "Public Finance", "Ethics", "Leadership"],
        "Rural Development": ["Community Outreach", "Sustainable Agriculture", "Policy Planning", "Fieldwork", "Empowerment"],
        "International Relations": ["Global Politics", "Diplomacy", "Conflict Resolution", "Research", "Foreign Policy"],
        "Human Rights": ["Advocacy", "International Law", "Research", "Social Justice", "Ethics"],
        "Development Studies": ["Economic Growth", "Social Change", "Sustainability", "Policy Analysis", "Research"],
        "Art History": ["Visual Analysis", "Historical Context", "Aesthetics", "Curation", "Research"],
        "Drama": ["Script Analysis", "Performance", "Stage Management", "Directing", "Improvisation"],
        "Sculpture": ["Material Manipulation", "Spatial Design", "Creative Expression", "Anatomy", "Tools"],
        "Textile Design": ["Weaving", "Printing", "Fabric Analysis", "Color Theory", "Trend Forecasting"],
        "Calligraphy": ["Penmanship", "Visual Design", "Historical Scripts", "Patience", "Aesthetics"],
        "Pottery & Ceramics": ["Wheel Throwing", "Glazing", "Kiln Operation", "Sculpting", "Design"],
        "Jewelry Design": ["Gemology", "Metalworking", "CAD Design", "Trend Analysis", "Craftsmanship"],
        "Printmaking": ["Etching", "Lithography", "Screen Printing", "Design", "Technical Skill"],
        "Art Therapy": ["Psychology", "Creative Expression", "Patient Counseling", "Ethics", "Assessment"],
        "Clinical Psychology": ["Diagnosis", "Therapy", "Research", "Ethics", "Patient Care"],
        "Educational Psychology": ["Learning Theory", "Assessment", "Child Development", "Counseling", "Research"],
        "Forensic Psychology": ["Criminal Profiling", "Legal Testimony", "Behavioral Analysis", "Research", "Ethics"],
        "Industrial Psychology": ["Organizational Behavior", "HR Management", "Employee Motivation", "Training", "Research"],
        "Sports Psychology": ["Performance Enhancement", "Motivation", "Counseling", "Mental Toughness", "Research"],
        "Comparative Literature": ["Cross-Cultural Analysis", "Translation", "Literary Theory", "Multilingualism", "Research"],
        "Linguistics (Applied)": ["Language Teaching", "Speech Therapy", "Computational Linguistics", "Translation", "Research"],
        "Archival Science": ["Record Keeping", "Historical Preservation", "Database Management", "Information Retrieval", "Research"],
        "Epigraphy": ["Ancient Scripts", "Historical Analysis", "Archaeology", "Fieldwork", "Research"],
        "Numismatics": ["Coin Analysis", "Historical Research", "Economic History", "Curation", "Research"],
        "Paleography": ["Manuscript Analysis", "Historical Context", "Transcription", "Research", "Archiving"]
    }
}

# App Configuration
st.set_page_config(page_title="Career Recommender System", layout="wide")
st.title("Career Recommender System")
st.markdown("### Discover Your Ideal Career Path (Select up to 5 Interests)")

# Sidebar
st.sidebar.header("User Profile")
selected_stream = st.sidebar.selectbox("Select your Stream", list(taxonomy.keys()))

# Filter interests based on stream
available_interests = sorted(list(taxonomy[selected_stream].keys()))
selected_interests = st.sidebar.multiselect(
    "Select your Interests (Max 5)", 
    available_interests, 
    max_selections=5
)

# Skill Evaluation Section
user_skills = {}
if selected_interests:
    st.sidebar.subheader("Rate your Skills (0-5)")
    for interest in selected_interests:
        st.sidebar.markdown(f"**{interest}**")
        skills_to_rate = taxonomy[selected_stream][interest]
        for skill in skills_to_rate:
            key = f"{interest}_{skill}"
            user_skills[key] = st.sidebar.slider(f"{skill}", 0, 5, 2, key=key)

# Calculation Logic
if st.sidebar.button("Recommend Careers"):
    if not selected_interests:
        st.error("Please select at least one interest domain.")
    else:
        # Filter dataset for all selected interests
        filtered_df = df[(df["Stream Eligibility"] == selected_stream) & (df["Interest Domain"].isin(selected_interests))].copy()
        
        if filtered_df.empty:
            st.error("No careers found for these specific interests. Try adjusting filters.")
        else:
            # Compatibility Calculation
            # Calculate average score for each selected interest
            interest_averages = {}
            for interest in selected_interests:
                relevant_skills = [user_skills[f"{interest}_{s}"] for s in taxonomy[selected_stream][interest]]
                interest_averages[interest] = sum(relevant_skills) / len(relevant_skills)
            
            # Apply average to each row based on its domain
            filtered_df["User Avg Skill"] = filtered_df["Interest Domain"].map(interest_averages)
            filtered_df["Compatibility %"] = filtered_df.apply(
                lambda row: max(0, 100 - abs(row["Skill Level Required"] - row["User Avg Skill"]) * 15), axis=1
            )
            
            # Sort results by compatibility
            results = filtered_df.sort_values(by="Compatibility %", ascending=False).head(15)
            
            st.subheader(f"Recommendations for your Interests")
            
            for _, row in results.iterrows():
                with st.expander(f"{row['Career Name']} ({row['Interest Domain']}) - {row['Compatibility %']:.1f}% Match"):
                    c1, c2 = st.columns(2)
                    with c1:
                        st.write(f"**Sector:** {row['Sector / Industry']}")
                        st.write(f"**Education:** {row['Required Education']}")
                    with c2:
                        st.write(f"**Work Type:** {row['Work Type']}")
                        st.write(f"**Required Skill Level:** {row['Skill Level Required']} / 5")
                        st.write(f"**Your Skill Level:** {interest_averages[row['Interest Domain']]:.1f} / 5")
                    
                    # Gap Analysis
                    gap = row['Skill Level Required'] - interest_averages[row['Interest Domain']]
                    if gap > 0:
                        st.warning(f"⚠️ Skill Gap: Improve by {gap:.1f} points to meet industry standards.")
                    else:
                        st.success("✅ You meet or exceed the required skill level!")

else:
    st.info("👈 Select your profile and rate your skills in the sidebar to view career recommendations.")
