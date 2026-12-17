from models import Player


def get_teams():
    return {
        "MI": [
            Player("R Sharma", 8.4, 0.8, "bat", "spin"),
            Player("R Rickelton", 8.6, 0.5, "bat", "spin"), # overseas
            Player("S Yadav", 8.5, 1.2, "bat", "spin"),
            Player("T Varma", 8.4, 1.0, "bat", "spin"),
            Player("N Dhir", 7.6, 1.5, "bat", "spin"),
            Player("W Jacks", 7.6, 5.5, "ar", "spin"), # overseas
            Player("M Santner", 5.5, 8.0, "ar", "spin"), # overseas
            Player("S Thakur", 3.5, 7.2, "bowl", "pace"),
            Player("A Singh", 1.0, 8.8, "bowl", "pace"),
            Player("J Bumrah", 1.0, 9.3, "bowl", "pace"),
            Player("M Pathirana", 1.0, 8.4, "bowl", "pace"), # overseas
            # Player("Q de Kock", 7.8, 0.5, "bat", "spin"), # overseas
            # Player("S Rutherford", 7.6, 2.5, "bat", "pace"), # overseas
            # Player("C Bosch", 5.8, 7.4, "ar", "pace"), # overseas
            # Player("A Kumar", 1.0, 7.0, "bowl", "pace"),
        ],
        "CSK": [
            Player("S Samson", 8.8, 1.0, "bat", "spin"),
            Player("R Gaikwad", 8.0, 0.9, "bat", "spin"),
            Player("A Mhatre", 7.9, 0.7, "bat", "spin"),
            Player("K Sharma", 7.4, 0.8, "bat", "spin"),
            Player("S Dube", 8.1, 5.0, "ar", "pace"),
            Player("D Brevis", 7.9, 2.0, "bat", "spin"), # overseas
            Player("J Overton", 6.8, 7.6, "ar", "pace"), # overseas
            Player("A Hosein", 3.5, 8.0, "bowl", "spin"), # overseas
            Player("A Kamboj", 4.0, 7.6, "bowl", "pace"),
            Player("N Ahmad", 1.4, 8.7, "bowl", "spin"), # overseas
            Player("A Khan", 1.5, 7.3, "bowl", "pace"),
            # Player("S Khan", 7.3, 0.5, "bat", "spin"),
            # Player("R Nitish", 7.3, 3.0, "bat", "spin"),
            # Player("R Chahar", 1.5, 7.3, "bowl", "spin"),
            # Player("M Choudhary", 1.0, 7.1, "bowl", "pace"),
        ],
        "SRH": [
            Player("S Abhishek", 9.4, 3.0, "bat", "spin"),
            Player("S Hope", 8.4, 0.5, "bat", "spin"), # overseas
            Player("I Kishan", 8.9, 0.5, "bat", "spin"),
            Player("H Klaasen", 9.0, 0.5, "bat", "spin"), # overseas
            Player("N Reddy", 7.7, 5.6, "ar", "pace"),
            Player("A Verma", 7.1, 0.8, "bat", "spin"),
            Player("H Dubey", 4.5, 6.6, "ar", "spin"),
            Player("P Cummins", 3.3, 8.3, "bowl", "pace"), # overseas
            Player("N Ellis", 2.2, 7.7, "bowl", "pace"), # overseas
            Player("K Ahmed", 1.0, 7.5, "bowl", "pace"),
            Player("B Yeswanth", 1.0, 7.1, "bowl", "spin"),
            # Player("R Ravindra", 7.6, 4.5, "ar", "spin"), # overseas
            # Player("E Malinga", 1.0, 7.5, "bowl", "pace"), # overseas
            # Player("A Porel", 7.3, 0.5, "bat", "spin"),
            # Player("T Natarajan", 1.0, 7.3, "bowl", "pace"),
        ],
        "RCB": [
            Player("V Kohli", 9.4, 2.0, "bat", "pace"),
            Player("P Salt", 8.8, 0.9, "bat", "spin"), # overseas
            Player("D Padikkal", 7.9, 0.8, "bat", "spin"),
            Player("R Patidar", 8.7, 1.0, "bat", "spin"),
            Player("V Iyer", 7.8, 1.5, "bat", "pace"),
            Player("T David", 8.1, 1.0, "bat", "spin"), # overseas
            Player("K Pandya", 5.8, 8.1, "ar", "spin"),
            Player("R Shepherd", 6.6, 6.6, "ar", "pace"), # overseas
            Player("B Kumar", 3.0, 9.2, "bowl", "pace"),
            Player("R Dar", 1.5, 7.6, "bowl", "pace"),
            Player("J Hazlewood", 1.5, 8.9, "bowl", "pace"), # overseas
            # Player("J Duffy", 1.5, 7.6, "bowl", "pace"), # overseas
            # Player("S Suyash", 1.0, 7.3, "bowl", "spin"),
            # Player("J Sharma", 7.2, 0.5, "bat", "spin"),
            # Player("N Thushara", 1.0, 7.5, "bowl", "pace"), # overseas
        ],
        "RR": [
            Player("Y Jaiswal", 8.8, 1.0, "bat", "spin"),
            Player("V Sooryavanshi", 9.4, 1.0, "bat", "spin"),
            Player("D Jurel", 8.0, 0.5, "bat", "spin"),
            Player("R Parag", 7.8, 4.0, "bat", "spin"),
            Player("D Ferreira", 7.6, 3.0, "bat", "spin"), # overseas
            Player("R Jadeja", 7.2, 7.8, "ar", "spin"),
            Player("J Coles", 6.8, 6.5, "ar", "spin"), # overseas
            Player("J Archer", 2.2, 9.0, "bowl", "pace"), # overseas
            Player("R Bishnoi", 1.0, 7.7, "bowl", "spin"),
            Player("M Shami", 1.5, 7.8, "bowl", "pace"),
            Player("R Nahid", 1.0, 7.9, "bowl", "pace"), # overseas
            # Player("N Burger", 1.5, 7.5, "bowl", "pace"), # overseas
            # Player("S Sandeep", 1.0, 7.4, "bowl", "pace"),
            # Player("S Dubey", 7.0, 0.5, "bat", "spin"),
            # Player("Y Punja", 1.0, 7.0, "bowl", "spin"),
        ],
        "PBKS": [
            Player("P Arya", 8.2, 0.9, "bat", "spin"),
            Player("P Singh", 8.3, 1.0, "bat", "spin"),
            Player("C Connolly", 8.0, 4.0, "bat", "spin"), # overseas
            Player("S Iyer", 9.3, 1.0, "bat", "spin"),
            Player("H Pandya", 8.0, 7.2, "ar", "pace"),
            Player("M Stoinis", 7.3, 5.3, "ar", "pace"), # overseas
            Player("S Singh", 7.7, 3.5, "bat", "spin"),
            Player("A Omarzai", 6.5, 7.3, "ar", "pace"), # overseas
            Player("H Brar", 3.0, 7.4, "bowl", "spin"),
            Player("T Boult", 2.0, 8.2, "bowl", "pace"), # overseas
            Player("Y Chahal", 1.0, 8.5, "bowl", "spin"),
            # Player("B Dwarshuis", 3.5, 7.3, "bowl", "pace"), # overseas
            # Player("X Bartlett", 2.5, 7.2, "bowl", "pace"), # overseas
            # Player("V Vyshak", 1.0, 7.1, "bowl", "pace"),
            # Player("A Deep", 1.5, 7.0, "bowl", "pace"),
        ],
        "LSG": [
            Player("S Joon", 7.4, 0.5, "bat", "spin"),
            Player("A Markram", 8.0, 3.5, "bat", "spin"), # overseas
            Player("N Pooran", 8.4, 0.5, "bat", "spin"), # overseas
            Player("J Inglis", 8.3, 0.5, "bat", "spin"), # overseas
            Player("A Badoni", 7.4, 2.0, "bat", "spin"),
            Player("U Saharan", 7.1, 1.0, "bat", "spin"),
            Player("S Curran", 6.3, 7.3, "ar", "pace"), # overseas
            Player("D Chahar", 2.8, 7.5, "bowl", "pace"),
            Player("K Yadav", 2.5, 8.6, "bowl", "spin"),
            Player("P Yadav", 1.0, 7.6, "bowl", "pace"),
            Player("M Khan", 1.5, 7.7, "bowl", "pace"),
            # Player("D Rathi", 2.0, 7.4, "bowl", "spin"),
            # Player("S Johnson", 1.5, 7.3, "bowl", "pace"), # overseas
            # Player("M Yadav", 1.0, 7.2, "bowl", "pace"),
            # Player("D Chameera", 2.0, 7.2, "bowl", "pace"), # overseas
        ],
        "KKR": [
            Player("F Allen", 8.5, 0.5, "bat", "spin"), # overseas
            Player("B Stokes", 7.2, 6.5, "ar", "pace"), # overseas
            Player("A Raghuvanshi", 8.2, 0.5, "bat", "spin"),
            Player("C Green", 7.9, 5.8, "ar", "pace"), # overseas
            Player("N Wadhera", 7.4, 1.5, "bat", "spin"),
            Player("S Rinku", 8.2, 0.5, "bat", "spin"),
            Player("S Ramandeep", 7.0, 3.5, "bat", "pace"),
            Player("S Narine", 6.5, 9.3, "bowl", "spin"), # overseas
            Player("H Rana", 4.0, 7.8, "bowl", "pace"),
            Player("K Tyagi", 1.0, 7.5, "bowl", "pace"),
            Player("V Chakravarthy", 1.0, 9.0, "bowl", "spin"),
            # Player("V Arora", 1.0, 7.5, "bowl", "pace"),
            # Player("S Joseph", 2.0, 7.4, "bowl", "pace"), # overseas
            # Player("R Powell", 7.3, 2.0, "bat", "pace"), # overseas
            # Player("D Lawrence", 7.1, 3.5, "bat", "spin"), # overseas
        ],
        "GT": [
            Player("S Gill", 9.3, 0.5, "bat", "spin"),
            Player("S Sudharsan", 9.3, 0.5, "bat", "spin"),
            Player("J Buttler", 8.9, 0.5, "bat", "spin"), # overseas
            Player("W Sundar", 7.3, 6.8, "ar", "spin"),
            Player("S Shedge", 7.1, 2.5, "bat", "pace"),
            Player("R Tewatia", 6.8, 3.5, "bat", "spin"),
            Player("J Holder", 5.0, 8.0, "ar", "pace"), # overseas
            Player("R Khan", 4.8, 9.0, "bowl", "spin"), # overseas
            Player("K Rabada", 2.2, 8.8, "bowl", "pace"), # overseas
            Player("M Siraj", 1.0, 8.3, "bowl", "pace"),
            Player("P Krishna", 1.0, 8.0, "bowl", "pace"),
            # Player("A Nortje", 1.2, 7.8, "bowl", "pace"), # overseas
            # Player("S Kishore", 1.5, 7.5, "bowl", "spin"),
            # Player("H Patel", 2.5, 7.4, "bowl", "pace"),
            # Player("G Phillips", 7.2, 5.0, "ar", "spin"), # overseas
        ],
        "DC": [
            Player("K Rahul", 9.3, 0.5, "bat", "spin"),
            Player("R Pant", 7.8, 0.5, "bat", "spin"),
            Player("T Stubbs", 8.2, 3.0, "bat", "spin"), # overseas
            Player("S Rizvi", 7.4, 0.8, "bat", "spin"),
            Player("D Miller", 8.0, 0.5, "bat", "spin"), # overseas
            Player("S Ashutosh", 7.7, 0.5, "bat", "spin"),
            Player("A Patel", 6.2, 8.0, "ar", "spin"),
            Player("V Nigam", 4.5, 7.0, "ar", "spin"),
            Player("J Unadkat", 2.0, 7.3, "bowl", "pace"),
            Player("L Ngidi", 1.0, 7.9, "bowl", "pace"), # overseas
            Player("S Baker", 1.5, 7.9, "bowl", "pace"), # overseas
            # Player("K Jamieson", 3.0, 7.4, "bowl", "pace"), # overseas
            # Player("A Nabi", 3.5, 7.2, "bowl", "pace"),
            # Player("M Kumar", 1.0, 7.1, "bowl", "pace"),
            # Player("P Shaw", 7.1, 0.5, "bat", "spin"),
        ],
        # IPL 2016 Teams
        "MI16": [
            Player("PZ Parthiv", 7.2, 0.5, "bat", "spin"),
            Player("LZ Simmons", 7.9, 0.6, "bat", "spin"),
            Player("RZ Sharma", 8.7, 2.4, "bat", "spin"),
            Player("AZ Rayudu", 7.7, 1.8, "bat", "spin"),
            Player("KZ Pollard", 8.2, 5.2, "ar", "pace"),
            Player("HZ Pandya", 7.8, 6.9, "ar", "pace"),
            Player("KZ Pandya", 6.4, 7.1, "ar", "spin"),
            Player("SZ Harbhajan", 4.2, 8.1, "bowl", "spin"),
            Player("MZ McClenaghan", 2.1, 8.2, "bowl", "pace"),
            Player("JJ Bumrah", 1.8, 8.9, "bowl", "pace"),
            Player("LZ Malinga", 1.2, 8.9, "bowl", "pace"),
        ],

        "RCB16": [
            Player("VZ Kohli", 9.4, 1.2, "bat", "pace"),
            Player("CZ Gayle", 8.9, 0.8, "bat", "spin"),
            Player("AB de Villiers", 9.3, 1.4, "bat", "pace"),
            Player("SZ Watson", 7.8, 6.8, "ar", "pace"),
            Player("SZ Mandeep", 7.1, 0.9, "bat", "pace"),
            Player("SZ Khan", 6.9, 1.4, "bat", "spin"),
            Player("SZ Binny", 6.0, 6.2, "ar", "pace"),
            Player("IZ Abdulla", 4.8, 6.4, "bowl", "spin"),
            Player("SZ Aravind", 1.8, 7.6, "bowl", "pace"),
            Player("YZ Chahal", 1.4, 8.6, "bowl", "spin"),
            Player("CZ Jordan", 1.0, 7.2, "bowl", "pace"),
        ],

        "SRH16": [
            Player("DZ Warner", 9.3, 1.6, "bat", "spin"),
            Player("SZ Dhawan", 8.5, 0.8, "bat", "spin"),
            Player("KS Williamson", 8.7, 1.2, "bat", "spin"),
            Player("SZ Yuvraj", 7.9, 5.6, "ar", "spin"),
            Player("NZ Ojha", 7.0, 0.8, "bat", "spin"),
            Player("DZ Hooda", 6.8, 5.2, "ar", "spin"),
            Player("BZ Cutting", 6.1, 6.8, "ar", "pace"),
            Player("RZ Ashish", 5.3, 6.2, "ar", "pace"),
            Player("BZ Kumar", 2.4, 8.9, "bowl", "pace"),
            Player("MZ Rahman", 1.2, 8.4, "bowl", "pace"),
            Player("AZ Nehra", 1.6, 8.1, "bowl", "pace"),
        ],

        "KKR16": [
            Player("GZ Gambhir", 8.2, 1.4, "bat", "spin"),
            Player("RZ Uthappa", 7.8, 0.9, "bat", "pace"),
            Player("MZ Pandey", 7.5, 1.1, "bat", "spin"),
            Player("YK Pathan", 7.6, 5.4, "ar", "spin"),
            Player("SK Yadav", 7.4, 1.8, "bat", "spin"),
            Player("AZ Russell", 7.9, 7.0, "ar", "pace"),
            Player("SZ Narine", 6.5, 8.7, "bowl", "spin"),
            Player("CZ Woakes", 3.4, 7.2, "bowl", "pace"),
            Player("PZ Chawla", 2.8, 8.1, "bowl", "spin"),
            Player("UZ Yadav", 1.2, 7.9, "bowl", "pace"),
            Player("MZ Morkel", 1.8, 8.5, "bowl", "pace"),
        ],

        "DD16": [
            Player("QZ de Kock", 8.1, 0.7, "bat", "spin"),
            Player("KZ Nair", 7.0, 1.2, "bat", "spin"),
            Player("SZ Iyer", 8.1, 2.2, "bat", "spin"),
            Player("JP Duminy", 7.5, 5.8, "ar", "spin"),
            Player("RZ Pant", 7.8, 0.6, "bat", "spin"),
            Player("AZ Mayank", 6.9, 0.8, "bat", "spin"),
            Player("CZ Brathwaite", 7.1, 7.1, "ar", "pace"),
            Player("CM Morris", 5.9, 7.2, "ar", "pace"),
            Player("AZ Mishra", 2.2, 8.5, "bowl", "spin"),
            Player("MZ Shami", 1.8, 7.8, "bowl", "pace"),
            Player("ZZ Khan", 1.4, 8.4, "bowl", "pace"),
        ],

        "KXIP16": [
            Player("MZ Vijay", 7.5, 0.9, "bat", "spin"),
            Player("MZ Vohra", 7.3, 0.7, "bat", "spin"),
            Player("SZ Gurkareet", 7.0, 0.5, "bat", "spin"),
            Player("MZ Marsh", 7.2, 7.1, "ar", "pace"),
            Player("GJ Maxwell", 8.1, 6.2, "ar", "spin"),
            Player("DA Miller", 8.4, 1.4, "bat", "spin"),
            Player("AZ Patel", 4.8, 7.6, "ar", "spin"),
            Player("MG Johnson", 3.7, 7.9, "bowl", "pace"),
            Player("KZ Abbott", 1.8, 7.4, "bowl", "pace"),
            Player("SZ Sharma", 1.6, 8.0, "bowl", "pace"),
            Player("SZ Mohit", 1.2, 7.6, "bowl", "pace"),
        ],

        "GL16": [
            Player("BB McCullum", 8.3, 0.8, "bat", "spin"),
            Player("DR Smith", 8.0, 1.2, "bat", "pace"),
            Player("SZ Raina", 8.4, 5.6, "ar", "spin"),
            Player("AJ Finch", 7.1, 0.9, "bat", "spin"),
            Player("DM Bravo", 6.8, 1.3, "bat", "spin"),
            Player("DJ Bravo", 6.9, 8.4, "ar", "pace"),
            Player("RA Jadeja", 6.8, 7.8, "ar", "spin"),
            Player("JZ Faulkner", 6.2, 7.4, "ar", "pace"),
            Player("SZ Tye", 1.8, 8.2, "bowl", "pace"),
            Player("PJ Sangwan", 1.4, 7.2, "bowl", "pace"),
            Player("DS Kulkarni", 1.2, 8.0, "bowl", "pace"),
        ],

        "RPS16": [
            Player("GZ Bailey", 7.1, 0.8, "bat", "spin"),
            Player("FZ du Plessis", 8.0, 1.1, "bat", "spin"),
            Player("AM Rahane", 8.1, 1.2, "bat", "spin"),
            Player("SZ Smith", 8.2, 2.4, "bat", "spin"),
            Player("MS Dhoni", 8.2, 0.9, "bat", "pace"),
            Player("AL Menaria", 6.5, 5.2, "ar", "spin"),
            Player("RZ Bhatia", 5.8, 6.8, "ar", "pace"),
            Player("RZ Ashwin", 3.6, 8.3, "bowl", "spin"),
            Player("AZ Zampa", 1.2, 8.2, "bowl", "spin"),
            Player("AB Dinda", 1.4, 7.4, "bowl", "pace"),
            Player("IZ Sharma", 1.2, 7.8, "bowl", "pace"),
        ],

        # T20 World Cup 2024 Teams
        "AFG": [
            Player("R. Gurbaz", 8.2, 2.0, "bat", "spin"),
            Player("H. Zazai", 7.5, 2.0, "bat", "spin"),
            Player("I. Zadran", 7.8, 2.0, "bat", "spin"),
            Player("N. Zadran", 7.2, 2.0, "bat", "spin"),
            Player("K. Janat", 6.8, 6.5, "ar", "pace"),
            Player("A. Omarzai", 7.4, 7.5, "ar", "pace"),
            Player("M. Nabi", 7.0, 7.9, "ar", "spin"),
            Player("R. Khan", 5.3, 9.0, "bowl", "spin"),
            Player("F. Farooqi", 2.0, 8.0, "bowl", "pace"),
            Player("N. Haq", 1.5, 7.8, "bowl", "pace"),
            Player("N. Ahmad", 1.3, 8.4, "bowl", "spin"),
            # Player("F. Ahmad", 5.5, 7.5),
            # Player("N. Kharote", 5.0, 5.5),
            # Player("M. Ishaq", 6.5, 2.0),
            # Player("G. Naib", 6.5, 6.0),
        ],

        "AUS": [
            Player("T. Head", 9.0, 2.0, "bat", "spin"),
            Player("D. Warner", 8.8, 2.5, "bat", "spin"),
            Player("M. Marsh", 7.9, 5.0, "ar", "pace"),
            Player("M. Wade", 7.7, 2.0, "bat", "spin"),
            Player("G. Maxwell", 8.2, 5.8, "ar", "spin"),
            Player("T. David", 8.3, 2.0, "bat", "spin"),
            Player("M. Stoinis", 6.1, 5.9, "ar", "pace"),
            Player("P. Cummins", 3.9, 8.3, "bowl", "pace"),
            Player("M. Starc", 2.6, 8.8, "bowl", "pace"),
            Player("J. Hazlewood", 1.5, 8.7, "bowl", "pace"),
            Player("A. Zampa", 1.0, 8.5, "bowl", "spin"),
            # Player("N. Ellis", 4.0, 8.0),
            # Player("C. Green", 7.2, 4.5),
            # Player("A. Agar", 6.5, 7.5),
            # Player("J. Inglis", 7.5, 2.0),
        ],

        "BAN": [
            Player("N. Shanto", 7.6, 2.0, "bat", "spin"),
            Player("L. Das", 7.6, 2.0, "bat", "spin"),
            Player("T. Hridoy", 7.3, 2.0, "bat", "spin"),
            Player("S. Hasan", 7.2, 8.2, "ar", "spin"),
            Player("S. Sarkar", 7.1, 2.5, "bat", "pace"),
            Player("J. Ali", 6.9, 2.0, "bat", "spin"),
            Player("M. Hasan", 6.5, 7.1, "ar", "spin"),
            Player("T. Ahmed", 1.5, 7.8, "bowl", "pace"),
            Player("S. Islam", 1.5, 7.2, "bowl", "pace"),
            Player("T. Sakib", 1.4, 7.3, "bowl", "pace"),
            Player("M. Rahman", 1.0, 8.3, "bowl", "pace"),
            # Player("R. Hossain", 2.5, 7.8),
            # Player("T. Islam", 5.0, 7.5),
            # Player("M. Mahmudullah", 6.8, 3.0),
            # Player("T. Hasan", 6.5, 2.0),
        ],

        "CAN": [
            Player("A. Johnson", 6.0, 2.0, "bat", "spin"),
            Player("N. Dhaliwal", 6.5, 2.0, "bat", "spin"),
            Player("P. Singh", 5.5, 5.0, "ar", "spin"),
            Player("D. Bajwa", 6.0, 3.0, "bat", "spin"),
            Player("N. Kirton", 6.5, 2.0, "bat", "spin"),
            Player("S. Movva", 6.5, 2.0, "bat", "spin"),
            Player("J. Siddiqui", 5.5, 6.4, "ar", "spin"),
            Player("D. Heyliger", 1.5, 5.6, "bowl", "pace"),
            Player("S. Zafar", 1.7, 6.3, "bowl", "spin"),
            Player("K. Sana", 1.5, 6.2, "bowl", "pace"),
            Player("J. Gordon", 1.3, 6.5, "bowl", "pace"),
            # Player("R. Singh", 6.0, 2.0),
            # Player("R. Pathan", 6.0, 5.0),
            # Player("N. Dutta", 1.1, 6.1),
            # Player("R. Joshi", 1.0, 6.0),
        ],

        "ENG": [
            Player("P. Salt", 8.7, 2.0, "bat", "spin"),
            Player("J. Bairstow", 8.3, 2.0, "bat", "spin"),
            Player("J. Buttler", 9.2, 2.0, "bat", "spin"),
            Player("H. Brook", 8.3, 2.0, "bat", "spin"),
            Player("W. Jacks", 8.0, 6.0, "ar", "spin"),
            Player("L. Livingstone", 7.7, 6.8, "ar", "spin"),
            Player("M. Ali", 6.5, 7.8, "ar", "spin"),
            Player("S. Curran", 6.4, 7.7, "ar", "pace"),
            Player("J. Archer", 2.3, 8.8, "bowl", "pace"),
            Player("M. Wood", 1.5, 8.2, "bowl", "pace"),
            Player("A. Rashid", 1.5, 8.0, "bowl", "spin"),
            # Player("C. Jordan", 1.5, 8.1),
            # Player("R. Topley", 1.0, 8.0),
            # Player("T. Hartley", 1.0, 7.7),
            # Player("B. Duckett", 7.9, 2.0),
        ],

        "IND": [
            Player("R. Sharma", 8.3, 2.0, "bat", "spin"),
            Player("Y. Jaiswal", 8.4, 2.0, "bat", "spin"),
            Player("V. Kohli", 8.9, 2.0, "bat", "pace"),
            Player("S. Yadav", 8.7, 2.0, "bat", "spin"),
            Player("R. Pant", 8.0, 2.0, "bat", "spin"),
            Player("H. Pandya", 8.2, 7.8, "ar", "pace"),
            Player("S. Dube", 7.9, 6.0, "ar", "pace"),
            Player("A. Patel", 6.8, 8.0, "ar", "spin"),
            Player("K. Yadav", 2.5, 9.0, "bowl", "spin"),
            Player("J. Bumrah", 1.0, 9.4, "bowl", "pace"),
            Player("A. Singh", 1.0, 8.6, "bowl", "pace"),
            # Player("S. Samson", 8.4, 2.0),
            # Player("M. Siraj", 1.0, 8.2),
            # Player("Y. Chahal", 1.0, 8.2),
            # Player("R. Jadeja", 7.1, 7.9), # F
        ],

        "IRE": [
            Player("A. Balbirnie", 7.1, 2.0, "bat", "spin"),
            Player("P. Stirling", 7.2, 5.2, "ar", "spin"),
            Player("L. Tucker", 7.1, 2.0, "bat", "spin"),
            Player("H. Tector", 6.9, 5.6, "ar", "spin"),
            Player("C. Campher", 6.4, 5.9, "ar", "pace"),
            Player("G. Dockrell", 6.3, 7.0, "ar", "spin"),
            Player("G. Delany", 6.4, 6.3, "ar", "spin"),
            Player("R. Adair", 6.0, 2.0, "bat", "spin"),
            Player("M. Adair", 4.4, 7.6, "bowl", "pace"),
            Player("J. Little", 1.0, 7.3, "bowl", "pace"),
            Player("C. Young", 1.5, 6.8, "bowl", "pace"),
            # Player("B. McCarthy", 2.6, 6.0),
            # Player("B. White", 1.0, 6.4),
            # Player("G. Hume", 4.5, 5.5),
            # Player("N. Rock", 5.1, 2.0),
        ],

        "NAM": [
            Player("M. van Lingen", 6.5, 3.0, "bat", "pace"),
            Player("N. Davin", 6.1, 2.0, "bat", "spin"),
            Player("G. Erasmus", 7.8, 4.0, "ar", "spin"), # G (wait, need to check)
            Player("J. Smit", 7.1, 7.8, "ar", "pace"),
            Player("D. Wiese", 7.2, 6.6, "ar", "pace"),
            Player("J. Frylinck", 6.4, 7.0, "ar", "pace"),
            Player("Z. Green", 6.5, 2.0, "bat", "spin"),
            Player("M. Kruger", 6.0, 2.0, "bat", "spin"),
            Player("D. Leicher", 5.8, 5.0, "ar", "spin"),
            Player("R. Trumpelmann", 1.0, 6.9, "bowl", "pace"),
            Player("T. Lungameni", 1.0, 6.2, "bowl", "pace"),
            # Player("B. Scholtz", 1.0, 6.1),
            # Player("J. Kotze", 6.5, 1.0),
            # Player("P. Blignaut", 5.1, 1.0),
            # Player("B. Shikongo", 1.5, 7.0),
        ],

        "NEP": [
            Player("K. Bhurtel", 6.6, 2.0, "bat", "spin"),
            Player("A. Sheikh", 6.2, 2.0, "bat", "spin"),
            Player("R. Paudel", 6.5, 5.0, "ar", "spin"),
            Player("DS. Airee", 7.9, 7.7, "ar", "spin"),
            Player("K. Malla", 6.3, 4.0, "ar", "spin"),
            Player("G. Jha", 6.1, 6.5, "ar", "pace"),
            Player("K. KC", 5.5, 6.5, "ar", "pace"),
            Player("S. Kami", 5.0, 6.5, "ar", "pace"),
            Player("L. Rajbanshi", 1.5, 6.2, "bowl", "spin"),
            Player("A. Bohara", 1.0, 7.0, "bowl", "pace"),
            Player("S. Lamichhane", 1.0, 8.0, "bowl", "spin"),
            # Player("KS. Airee", 5.2, 5.7),
            # Player("S. Jora", 5.6, 2.0),
            # Player("S. Dhakal", 1.5, 5.2),
            # Player("A. Sah", 5.5, 2.0),
        ],

        "NED": [
            Player("M. Levitt", 6.8, 2.0, "bat", "spin"),
            Player("M. O'Dowd", 7.0, 2.0, "bat", "spin"),
            Player("V. Singh", 6.2, 2.0, "bat", "spin"),
            Player("S. Engelbrecht", 5.7, 4.0, "bat", "spin"),
            Player("B. de Leede", 6.9, 6.3, "ar", "pace"),
            Player("S. Edwards", 6.5, 2.0, "bat", "spin"),
            Player("T. Nidamanuru", 5.2, 2.0, "bat", "spin"),
            Player("L. van Beek", 2.6, 6.8, "bowl", "pace"),
            Player("T. Pringle", 3.0, 6.3, "bowl", "spin"),
            Player("P. van Meekeren", 2.1, 7.5, "bowl", "pace"),
            Player("V. Kingma", 1.0, 6.7, "bowl", "pace"),
            # Player("W. Barresi", 6.7, 2.0),
            # Player("S. Zulfiqar", 4.2, 5.5),
            # Player("A. Dutt", 1.4, 6.0),
            # Player("K. Klein", 1.0, 7.8),
        ],

        "NZL": [
            Player("F. Allen", 8.6, 2.0, "bat", "spin"),
            Player("D. Conway", 8.4, 2.0, "bat", "spin"),
            Player("R. Ravindra", 8.2, 5.5, "ar", "spin"),
            Player("K. Williamson", 8.4, 2.0, "bat", "spin"),
            Player("D. Mitchell", 8.2, 2.0, "bat", "pace"),
            Player("G. Phillips", 8.3, 6.3, "ar", "spin"),
            Player("M. Santner", 6.1, 7.8, "ar", "spin"),
            Player("L. Ferguson", 3.5, 8.1, "bowl", "pace"),
            Player("T. Boult", 2.0, 8.9, "bowl", "pace"),
            Player("I. Sodhi", 1.0, 8.0, "bowl", "spin"),
            Player("T. Southee", 1.0, 8.5, "bowl", "pace"),
            # Player("J. Neesham", 7.2, 6.8),
            # Player("M. Chapman", 7.8, 2.0),
            # Player("M. Bracewell", 7.7, 6.1),
            # Player("M. Henry", 1.0, 7.9),
        ],

        "OMN": [
            Player("N. Khushi", 5.8, 1.0, "bat", "spin"),
            Player("P. Athavale", 6.1, 1.0, "bat", "spin"),
            Player("A. Ilyas", 6.6, 6.9, "ar", "spin"),
            Player("Z. Maqsood", 6.7, 6.4, "ar", "spin"),
            Player("M. Nadeem", 6.0, 5.8, "ar", "pace"),
            Player("K. Kail", 5.8, 2.0, "bat", "spin"),
            Player("K. Prajapati", 5.7, 2.5, "bat", "spin"),
            Player("A. Khan", 5.6, 4.2, "ar", "spin"),
            Player("M. Khan", 5.2, 6.1, "ar", "spin"),
            Player("K. Kaleemullah", 4.0, 6.0, "bowl", "pace"),
            Player("B. Khan", 1.5, 7.8, "bowl", "pace"),
            # Player("S. Ahmed", 3.0, 6.0),
            # Player("S. Khan", 5.6, 3.0),
            # Player("R. Rafiullah", 5.1, 5.2),
            # Player("F. Butt", 2.2, 6.2),
        ],

        "PAK": [
            Player("B. Azam", 8.3, 2.0, "bat", "spin"),
            Player("I. Ahmed", 7.4, 2.0, "bat", "spin"),
            Player("F. Zaman", 8.3, 2.0, "bat", "spin"),
            Player("M. Rizwan", 8.4, 2.0, "bat", "spin"),
            Player("S. Ayub", 7.5, 2.0, "bat", "spin"),
            Player("I. Wasim", 6.3, 7.2, "ar", "spin"),
            Player("A. Ahmed", 4.0, 7.6, "bowl", "spin"),
            Player("H. Rauf", 1.0, 8.2, "bowl", "pace"),
            Player("M. Amir", 1.0, 8.5, "bowl", "pace"),
            Player("N. Shah", 1.0, 8.3, "bowl", "pace"),
            Player("S. Afridi", 1.2, 8.8, "bowl", "pace"),
            # Player("S. Khan", 6.5, 7.0),
            # Player("U. Khan", 7.0, 2.0),
            # Player("A. Afridi", 3.6, 6.5),
            # Player("A. Khan", 6.9, 2.0),
        ],

        "PNG": [
            Player("T. Ura", 7.4, 1.0, "bat", "spin"),
            Player("S. Bau", 6.5, 1.0, "bat", "spin"),
            Player("A. Vala", 7.2, 6.1, "ar", "spin"),
            Player("L. Siaka", 6.3, 2.0, "bat", "spin"),
            Player("H. Hiri", 5.5, 2.0, "bat", "pace"),
            Player("C. Amini", 6.8, 6.3, "ar", "spin"),
            Player("K. Doriga", 5.4, 2.0, "bat", "spin"),
            Player("A. Nao", 1.5, 6.6, "bowl", "pace"),
            Player("C. Soper", 1.0, 7.1, "bowl", "pace"),
            Player("K. Morea", 1.0, 6.5, "bowl", "pace"),
            Player("J. Kariko", 1.0, 6.5, "bowl", "pace"),
            # Player("H. Vare", 5.5, 6.0),
            # Player("J. Gardner", 5.0, 6.5),
            # Player("S. Kamea", 4.5, 6.0),
            # Player("N. Vanua", 5.5, 5.5),
        ],

        "SCO": [
            Player("G. Munsey", 7.6, 2.0, "bat", "spin"),
            Player("M. Jones", 6.6, 2.0, "bat", "spin"),
            Player("B. McMullen", 7.2, 5.1, "ar", "pace"),
            Player("R. Berrington", 7.3, 2.0, "bat", "pace"),
            Player("M. Leask", 6.6, 6.5, "ar", "spin"),
            Player("M. Cross", 6.6, 2.0, "bat", "spin"),
            Player("C. Greaves", 5.4, 6.4, "ar", "spin"),
            Player("M. Watt", 4.0, 7.5, "bowl", "spin"),
            Player("S. Sharif", 3.8, 6.9, "bowl", "pace"),
            Player("B. Wheal", 1.8, 6.2, "bowl", "pace"),
            Player("B. Currie", 1.0, 7.7, "bowl", "pace"),
            # Player("O. Hairs", 6.0, 1.0),
            # Player("C. Tear", 5.0, 1.0),
            # Player("J. Jarvis", 4.8, 5.7),
            # Player("C. Sole", 1.0, 6.1),
        ],

        "RSA": [
            Player("Q. de Kock", 8.4, 2.0, "bat", "spin"),
            Player("A. Markram", 8.7, 2.0, "bat", "spin"),
            Player("R. Rickelton", 8.1, 2.0, "bat", "spin"),
            Player("H. Klaasen", 9.0, 2.0, "bat", "spin"),
            Player("T. Stubbs", 8.6, 3.8, "bat", "spin"),
            Player("D. Miller", 8.5, 2.0, "bat", "spin"),
            Player("M. Jansen", 5.3, 8.2, "ar", "pace"),
            Player("A. Nortje", 1.2, 8.6, "bowl", "pace"),
            Player("K. Rabada", 1.2, 8.9, "bowl", "pace"),
            Player("K. Maharaj", 1.0, 8.3, "bowl", "spin"),
            Player("T. Shamsi", 1.0, 8.2, "bowl", "spin"),
            # Player("G. Coetzee", 1.0, 8.3),
            # Player("O. Baartman", 3.5, 7.5),
            # Player("B. Fortuin", 3.0, 7.6),
            # Player("R. Hendricks", 7.6, 2.0),
        ],

        "SRL": [
            Player("P. Nissanka", 8.4, 2.0, "bat", "spin"),
            Player("K. Mendis", 8.2, 2.0, "bat", "spin"),
            Player("KA. Mendis", 7.2, 5.0, "ar", "spin"),
            Player("C. Asalanka", 7.6, 4.8, "bat", "spin"),
            Player("A. Mathews", 7.7, 7.0, "ar", "pace"),
            Player("D. Shanaka", 7.6, 6.5, "ar", "pace"),
            Player("D. de Silva", 7.4, 5.4, "ar", "spin"),
            Player("W. Hasaranga", 6.0, 8.5, "ar", "spin"),
            Player("M. Theekshana", 1.0, 8.2, "bowl", "spin"),
            Player("N. Thushara", 1.0, 7.9, "bowl", "pace"),
            Player("M. Pathirana", 1.0, 8.1, "bowl", "pace"),
            # Player("D. Chameera", 1.5, 7.8),
            # Player("D. Madushanka", 1.5, 7.5),
            # Player("D. Wellalage", 1.5, 7.8),
            # Player("S. Samarawickrama", 7.0, 2.0),
        ],

        "UGA": [
            Player("S. Ssesazi", 6.4, 2.0, "bat", "spin"),
            Player("R. Mukasa", 6.3, 2.0, "bat", "spin"),
            Player("R. Obuya", 6.0, 3.5, "bat", "spin"),
            Player("D. Nakrani", 6.1, 4.5, "ar", "pace"),
            Player("R. Shah", 6.7, 2.0, "bat", "spin"),
            Player("A. Ramjani", 6.2, 7.4, "ar", "spin"),
            Player("K. Waiswa", 5.3, 6.2, "ar", "pace"),
            Player("B. Masaba", 1.0, 6.5, "bowl", "spin"),
            Player("F. Nsubuga", 1.0, 7.2, "bowl", "spin"),
            Player("J. Miyagi", 1.0, 6.4, "bowl", "pace"),
            Player("C. Kyewuta", 1.0, 6.3, "bowl", "pace"),
            # Player("F. Achelam", 6.0, 2.0),
            # Player("B. Hassan", 1.5, 7.0),
            # Player("R. Patel", 6.5, 2.0),
            # Player("H. Ssenyondo", 1.5, 5.0),
        ],

        "USA": [
            Player("S. Taylor", 6.4, 5.0, "ar", "spin"),
            Player("M. Patel", 6.8, 2.0, "bat", "spin"),
            Player("A. Gous", 7.3, 2.0, "bat", "spin"),
            Player("A. Jones", 7.0, 2.0, "bat", "spin"),
            Player("N. Kumar", 6.7, 2.0, "bat", "spin"),
            Player("C. Anderson", 7.8, 7.0, "ar", "pace"),
            Player("H. Singh", 5.5, 7.4, "ar", "spin"),
            Player("J. Singh", 4.5, 6.9, "bowl", "pace"),
            Player("N. Kenjige", 4.0, 7.2, "bowl", "spin"),
            Player("S. Netravalkar", 4.5, 7.5, "bowl", "pace"),
            Player("S. van Schalkwyk", 5.0, 6.9, "ar", "pace"),
            # Player("A. Khan", 4.5, 6.3),
            # Player("S. Jahangir", 6.8, 2.0),
            # Player("M. Kumar", 5.0, 5.5),
            # Player("N. Patel", 5.5, 5.0),
        ],

        "WI": [
            Player("B. King", 7.9, 2.5, "bat", "spin"),
            Player("S. Hope", 7.9, 2.0, "bat", "spin"),
            Player("S. Hetmyer", 8.0, 2.0, "bat", "spin"),
            Player("N. Pooran", 8.6, 2.0, "bat", "spin"),
            Player("R. Powell", 7.6, 3.0, "bat", "pace"),
            Player("A. Russell", 7.9, 6.5, "ar", "pace"),
            Player("S. Rutherford", 7.7, 4.8, "bat", "pace"),
            Player("R. Shepherd", 7.4, 6.9, "ar", "pace"),
            Player("A. Hosein", 3.1, 8.0, "bowl", "spin"),
            Player("G. Motie", 2.3, 7.8, "bowl", "spin"),
            Player("A. Joseph", 1.5, 7.7, "bowl", "pace"),
            # Player("O. McCoy", 1.0, 7.5),
            # Player("J. Charles", 7.3, 2.0),
            # Player("R. Chase", 6.5, 7.0),
            # Player("S. Joseph", 1.0, 7.1),
        ],
    }


# Custom bowling orders: for each team, the overs (1-20) each bowler bowls.
# Names must match the team's squad in get_teams(). Rules, checked by
# bowling_order_problems() (at app start and in the tests):
#   - every over from 1 to 20 is given to exactly one bowler
#   - nobody bowls more than 4 overs or two overs in a row
#   - players labelled "bat" do not bowl
# A team without an entry, or with an invalid one, uses the default pattern in
# match_simulator.generate_bowling_order (top five bowlers by rating).
BOWLING_ORDERS = {
    # IPL teams
    "MI": {
        "J Bumrah":    [2, 16, 18, 20],
        "A Singh":     [1, 3, 5, 17],
        "M Pathirana": [13, 15, 19],
        "M Santner":   [6, 8, 11, 14],
        "S Thakur":    [4, 9, 12],
        "W Jacks":     [7, 10],
    },
    "CSK": {
        "N Ahmad":   [7, 9, 12, 18],
        "A Hosein":  [4, 8, 11, 14],
        "A Kamboj":  [1, 3, 17, 20],
        "J Overton": [6, 13, 16, 19],
        "A Khan":    [2, 5],
        "S Dube":    [10, 15],
    },
    "SRH": {
        "P Cummins":  [2, 16, 18, 20],
        "N Ellis":    [4, 13, 17, 19],
        "K Ahmed":    [1, 3, 15],
        "B Yeswanth": [6, 8, 11, 14],
        "H Dubey":    [7, 9, 12],
        "N Reddy":    [5, 10],
    },
    "RCB": {
        "B Kumar":     [1, 3, 5, 20],
        "J Hazlewood": [2, 6, 16, 18],
        "K Pandya":    [7, 9, 11, 13],
        "R Dar":       [4, 10, 15, 19],
        "R Shepherd":  [8, 12, 14, 17],
    },
    "RR": {
        "J Archer":  [1, 3, 18, 20],
        "R Nahid":   [4, 6, 17],
        "M Shami":   [2, 5, 19],
        "R Jadeja":  [7, 9, 12, 15],
        "R Bishnoi": [8, 10, 13, 16],
        "J Coles":   [11, 14],
    },
    "PBKS": {
        "Y Chahal":  [7, 9, 12, 16],
        "T Boult":   [1, 3, 17, 19],
        "H Brar":    [6, 8, 11, 14],
        "A Omarzai": [2, 5],
        "H Pandya":  [4, 15, 18, 20],
        "M Stoinis": [10, 13],
    },
    "LSG": {
        "K Yadav":  [7, 9, 11, 14],
        "M Khan":   [2, 6, 16, 18],
        "P Yadav":  [8, 12, 15, 19],
        "D Chahar": [1, 3, 5, 20],
        "S Curran": [4, 10, 13, 17],
    },
    "KKR": {
        "S Narine":       [4, 8, 12, 20],
        "V Chakravarthy": [7, 9, 11, 17],
        "H Rana":         [1, 3, 15, 18],
        "K Tyagi":        [2, 6, 16, 19],
        "B Stokes":       [5, 13],
        "C Green":        [10, 14],
    },
    "GT": {
        "R Khan":    [7, 9, 12, 15],
        "K Rabada":  [2, 16, 18, 20],
        "M Siraj":   [1, 3, 5],
        "J Holder":  [4, 6, 13],
        "P Krishna": [8, 11, 17, 19],
        "W Sundar":  [10, 14],
    },
    "DC": {
        "A Patel":   [6, 8, 11, 13],
        "L Ngidi":   [2, 5, 17, 20],
        "S Baker":   [1, 3, 16, 19],
        "J Unadkat": [4, 10, 15, 18],
        "V Nigam":   [7, 9, 12, 14],
    },
    # T20 World Cup teams
    "AFG": {
        "R. Khan":    [6, 9, 12, 15],
        "N. Ahmad":   [7, 10, 13, 16],
        "F. Farooqi": [2, 4, 18, 20],
        "M. Nabi":    [1, 3, 5, 19],
        "N. Haq":     [8, 11, 14],
        "A. Omarzai": [17],
    },
    "AUS": {
        "M. Starc":     [2, 6, 17, 19],
        "J. Hazlewood": [1, 3, 5, 20],
        "A. Zampa":     [8, 10, 13, 15],
        "P. Cummins":   [4, 9, 14, 18],
        "M. Stoinis":   [7, 12],
        "G. Maxwell":   [11, 16],
    },
    "BAN": {
        "M. Rahman": [1, 3, 17, 19],
        "S. Hasan":  [7, 9, 13, 15],
        "T. Ahmed":  [2, 5, 11, 18],
        "T. Sakib":  [4, 12, 16, 20],
        "S. Islam":  [6, 14],
        "M. Hasan":  [8, 10],
    },
    "ENG": {
        "J. Archer": [2, 4, 17, 19],
        "M. Wood":   [1, 3, 5, 18],
        "A. Rashid": [7, 9, 12, 14],
        "M. Ali":    [8, 10, 13, 15],
        "S. Curran": [6, 11, 16, 20],
    },
    "IND": {
        "J. Bumrah": [2, 4, 17, 19],
        "K. Yadav":  [7, 9, 12, 14],
        "A. Singh":  [1, 5, 18, 20],
        "A. Patel":  [8, 10, 13, 15],
        "H. Pandya": [3, 6, 11, 16],
    },
    "NZL": {
        "T. Boult":    [1, 3, 17, 19],
        "T. Southee":  [2, 5, 18, 20],
        "L. Ferguson": [8, 10, 13, 15],
        "I. Sodhi":    [4, 6, 11, 16],
        "M. Santner":  [7, 9, 12, 14],
    },
    "PAK": {
        "S. Afridi": [3, 7, 18, 20],
        "M. Amir":   [1, 4, 17, 19],
        "N. Shah":   [2, 5, 11, 14],
        "H. Rauf":   [6, 12, 16],
        "A. Ahmed":  [8, 10, 13, 15],
        "I. Wasim":  [9],
    },
    "RSA": {
        "K. Rabada":  [2, 5, 18, 20],
        "A. Nortje":  [1, 3, 17, 19],
        "K. Maharaj": [7, 9, 12, 14],
        "M. Jansen":  [4, 6, 11, 16],
        "T. Shamsi":  [8, 10, 13, 15],
    },
    "SRL": {
        "W. Hasaranga":  [6, 8, 11, 13],
        "M. Theekshana": [7, 9, 12, 14],
        "M. Pathirana":  [1, 3, 18, 20],
        "N. Thushara":   [2, 4, 17, 19],
        "A. Mathews":    [5, 10, 16],
        "D. Shanaka":    [15],
    },
    "WI": {
        "A. Hosein":   [6, 9, 12, 15],
        "G. Motie":    [7, 10, 13, 16],
        "A. Joseph":   [1, 3, 18, 20],
        "R. Shepherd": [2, 4, 17, 19],
        "A. Russell":  [5, 8, 11, 14],
    },
}


def get_bowling_orders():
    """Return the custom bowling orders dictionary."""
    return BOWLING_ORDERS


def get_bowling_order(team_name):
    """The team's custom order ({name: [overs]}), or None if it has none."""
    return BOWLING_ORDERS.get(team_name)


def bowling_order_problems(team, order, total_overs=20):
    """List what is wrong with `order` ({name: [overs]}) for `team` (a list of Players).

    An empty list means the order is valid.
    """
    problems = []
    by_name = {p.name: p for p in team}
    owner = {}
    for name, overs in order.items():
        player = by_name.get(name)
        if player is None:
            problems.append(f"{name} is not in the squad")
        elif player.role == "bat":
            problems.append(f"{name} is labelled 'bat' but has overs")
        if len(overs) > 4:
            problems.append(f"{name} has {len(overs)} overs (max 4)")
        for over in overs:
            if not 1 <= over <= total_overs:
                problems.append(f"{name}: over {over} is outside 1-{total_overs}")
            elif over in owner:
                problems.append(f"over {over} is given to both {owner[over]} and {name}")
            else:
                owner[over] = name
        back_to_back = sorted(o for o in overs if o + 1 in overs)
        if back_to_back:
            problems.append(f"{name} bowls consecutive overs at {', '.join(f'{o}-{o + 1}' for o in back_to_back)}")
    missing = [o for o in range(1, total_overs + 1) if o not in owner]
    if missing:
        problems.append(f"no bowler for over(s) {missing}")
    return problems


def check_bowling_orders():
    """Return {team code: [problems]} for every invalid custom bowling order."""
    teams = get_teams()
    report = {}
    for code, order in BOWLING_ORDERS.items():
        if code not in teams:
            report[code] = ["no such team"]
            continue
        problems = bowling_order_problems(teams[code], order)
        if problems:
            report[code] = problems
    return report


def get_player(name):
    """Look up a Player by name across all squads (names are unique). None if unknown."""
    for squad in get_teams().values():
        for player in squad:
            if player.name == name:
                return player
    return None


def get_bowler_ranking(team):
    """
    Rank bowlers by bowling skill (DESC), then alphabetically by name for ties.
    Returns a dict mapping letter (A, B, C, ...) to Player object.
    A = best bowler, B = 2nd best, etc.
    """
    # Sort by bowling skill DESC, then by name ASC for ties
    sorted_bowlers = sorted(team, key=lambda p: (-p.bowling, p.name))
    ranking = {}
    for i, player in enumerate(sorted_bowlers):
        letter = chr(ord('A') + i)
        ranking[letter] = player
    return ranking


