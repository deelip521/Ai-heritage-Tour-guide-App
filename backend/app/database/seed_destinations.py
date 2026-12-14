"""Verified heritage destinations seed dataset (24 Indian heritage sites across all 8 categories)."""

DESTINATIONS_SEED = [
    {
        "slug": "hampi",
        "name": "Hampi (Group of Monuments)",
        "country": "India",
        "state": "Karnataka",
        "city": "Hampi",
        "latitude": 15.3350,
        "longitude": 76.4600,
        "category": "UNESCO World Heritage Sites",
        "historical_period": "14th–16th Century CE (Vijayanagara Empire)",
        "unesco_status": "UNESCO World Heritage Site (Inscribed 1986)",
        "short_description": "The monumental capital of the Vijayanagara Empire set amid surreal granite boulders along the Tungabhadra River.",
        "detailed_history": (
            "Hampi served as Vijayanagara ('City of Victory'), the prosperous capital of the Vijayanagara Empire founded in 1336 CE by Harihara I and Bukka Raya I. "
            "At its zenith under Krishnadevaraya (r. 1509–1529 CE), foreign travellers such as Domingo Paes and Fernão Nunes described it as one of the largest and wealthiest cities in the world. "
            "Following the Battle of Talikota in 1565 CE, the city was defeated by a coalition of Deccan Sultanates and gradually abandoned, leaving behind over 1,600 surviving monuments across a dramatic boulder-strewn landscape."
        ),
        "architecture": (
            "Hampi blends Dravidian temple architecture with Indo-Islamic courtly forms. Iconic landmarks include the Vittala Temple complex with its monolithic Stone Chariot and 56 musical granite pillars, "
            "the active Virupaksha Temple with its soaring 50-metre nine-tiered gopuram, the Lotus Mahal with foliated arches, and the stepped Pushkarani water tanks engineered with stone aqueducts."
        ),
        "cultural_significance": (
            "Hampi remains a living sacred centre around the Virupaksha Temple, dedicated to Lord Shiva (Pampapati), and stands as a benchmark of urban hydraulic engineering, Vijayanagara art, and classical South Indian patronage."
        ),
        "interesting_facts": [
            "The Stone Chariot in front of the Vittala Temple is dedicated to Garuda and is featured on India's ₹50 currency note.",
            "The Vittala Temple's Ranga Mandapa houses colonnades of slender granite pillars that emit distinct musical notes when tapped gently.",
            "Hampi's ancient bazaar streets stretched over 700 metres and were documented by Portuguese visitors as bustling hubs for spices, gems, and Arabian horses.",
        ],
        "historical_timeline": [
            {"year": "1336 CE", "event": "Foundation of the Vijayanagara Empire by Harihara I and Bukka Raya I."},
            {"year": "1509–1529 CE", "event": "Golden age under Emperor Krishnadevaraya; construction of major mandapas and Krishna Temple."},
            {"year": "1565 CE", "event": "Battle of Talikota leads to the fall and abandonment of the imperial capital."},
            {"year": "1986 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Coronation and cultural patronage of Krishnadevaraya (1509 CE)",
            "Battle of Talikota (1565 CE)",
            "Archaeological conservation initiated under the Archaeological Survey of India",
        ],
        "visitor_info": {
            "timings": "06:00 AM – 06:00 PM (Vittala Temple 08:30 AM – 05:30 PM)",
            "entry_fee": "₹40 (Indian Citizens), ₹600 (Foreign Tourists) for ticketed monuments",
            "best_season": "October to February",
            "nearest_station": "Hosapete Junction (13 km)",
            "accessibility": "Battery-operated buggies available near Vittala Temple approach",
        },
        "suggested_duration_hours": 6.0,
        "nearby_attractions": [
            {"name": "Anjanadri Hill", "distance_km": 6.0, "description": "Hilltop shrine overlooking the Tungabhadra river valley and boulder formations."},
            {"name": "Anegundi Heritage Village", "distance_km": 5.5, "description": "Historic settlement across the river older than Vijayanagara itself."},
            {"name": "ASI Archaeological Museum, Kamalapura", "distance_km": 3.5, "description": "Houses Vijayanagara sculptures, coins, and a detailed scale model of Hampi."},
        ],
        "image_url": "/images/hampi.jpg",
        "sources": [
            {"title": "Group of Monuments at Hampi", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/241/"},
            {"title": "Hampi Heritage Circle", "publisher": "Archaeological Survey of India", "url": "https://asi.nic.in/"},
        ],
        "is_featured": True,
        "popularity_score": 99,
    },
    {
        "slug": "pattadakal",
        "name": "Pattadakal",
        "country": "India",
        "state": "Karnataka",
        "city": "Pattadakal",
        "latitude": 15.9483,
        "longitude": 75.8167,
        "category": "Ancient Temples",
        "historical_period": "7th–8th Century CE (Early Western Chalukyas)",
        "unesco_status": "UNESCO World Heritage Site (Inscribed 1987)",
        "short_description": "Royal coronation site of the Chalukya dynasty showcasing a rare synthesis of North and South Indian temple styles.",
        "detailed_history": (
            "Known in ancient inscriptions as Kisuvolal ('Valley of Red Soil'), Pattadakal served as the ceremonial coronation capital of the Badami Chalukya kings between the 7th and 8th centuries CE. "
            "Queen Lokamahadevi commissioned the grand Virupaksha Temple around 740 CE to commemorate her husband Vikramaditya II's victory over the Pallavas of Kanchipuram."
        ),
        "architecture": (
            "Pattadakal is celebrated for combining Rekha-Nagara (North Indian curvilinear shikhara) and Dravida (South Indian stepped vimana) temple architectures side by side. "
            "Built primarily of warm red sandstone, the complex includes nine Hindu temples and a Jain sanctuary (Jain Narayana Temple), richly sculpted with episodes from the Ramayana, Mahabharata, and Panchatantra."
        ),
        "cultural_significance": (
            "As a cradle of Indian temple architecture, Pattadakal marks the transition from rock-cut experimentation at Badami and Aihole to mature structural sandstone temples."
        ),
        "interesting_facts": [
            "Virupaksha Temple's Kannada inscriptions name the master architect Gunda Anivaritacharya.",
            "The Papanatha Temple shows both Dravidian and Nagara architectural motifs within a single monument.",
            "Annual Pattadakal Dance Festival celebrates classical Indian dance against the illuminated sandstone temples.",
        ],
        "historical_timeline": [
            {"year": "c. 680 CE", "event": "Construction of early Sangameshwara and Galaganatha shrines."},
            {"year": "c. 740 CE", "event": "Queen Lokamahadevi commissions the Virupaksha Temple following victory over Kanchipuram."},
            {"year": "1987 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Royal Chalukya coronations along the Malaprabha River",
            "Commissioning of Virupaksha and Mallikarjuna temples (8th century CE)",
        ],
        "visitor_info": {
            "timings": "06:00 AM – 06:00 PM",
            "entry_fee": "₹40 (Indian Citizens), ₹600 (Foreign Tourists)",
            "best_season": "October to March",
            "nearest_station": "Badami Railway Station (22 km)",
            "accessibility": "Flat paved garden pathways across the main complex",
        },
        "suggested_duration_hours": 2.5,
        "nearby_attractions": [
            {"name": "Badami Cave Temples", "distance_km": 22.0, "description": "6th-century rock-cut sandstone caves overlooking Agastya Lake."},
            {"name": "Aihole Temple Complex", "distance_km": 14.0, "description": "Over 120 Chalukyan shrines showcasing early temple design."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Virupaksha_temple_at_Pattadakal.jpg?width=1200",
        "sources": [
            {"title": "Group of Monuments at Pattadakal", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/239/"},
        ],
        "is_featured": True,
        "popularity_score": 90,
    },
    {
        "slug": "badami-cave-temples",
        "name": "Badami Cave Temples",
        "country": "India",
        "state": "Karnataka",
        "city": "Badami",
        "latitude": 15.9149,
        "longitude": 75.6768,
        "category": "Archaeological Sites",
        "historical_period": "6th Century CE (Badami Chalukya Dynasty)",
        "unesco_status": None,
        "short_description": "Four monumental rock-cut sandstone cave sanctuaries carved into crimson cliffs overlooking Agastya Lake.",
        "detailed_history": (
            "Badami (ancient Vatapi) was the capital of the Early Chalukyas from 540 to 757 CE. Under Pulakeshin I and his sons Kirtivarman I and Mangalesha, artisans excavated four major caves into the steep red sandstone escarpment. "
            "A dated 578 CE inscription in Cave 3 by Mangalesha provides a key chronological anchor for Indian rock-cut art."
        ),
        "architecture": (
            "Each cave features a columned verandah (mukha-mandapa), a pillared hall (maha-mandapa), and a small inner sanctum cut directly into living rock. "
            "Caves 1–3 are dedicated to Hindu traditions (Shiva as eighteen-armed Nataraja in Cave 1, Trivikrama/Vishnu in Caves 2 and 3), while Cave 4 is a Jain sanctuary featuring Tirthankaras Parshvanatha and Mahavira."
        ),
        "cultural_significance": (
            "Badami represents one of the earliest surviving expressions of Chalukyan sculptural mastery, celebrating religious pluralism across Shaiva, Vaishnava, and Jain traditions."
        ),
        "interesting_facts": [
            "Cave 1 displays an 18-armed sculpture of Nataraja depicting 81 classical dance postures.",
            "Cave 3 carries a Kannada/Sanskrit inscription dated precisely to Saka 500 (578 CE).",
            "Agastya Lake below the caves is bordered by the 7th-century Bhuthanatha sandstone temples.",
        ],
        "historical_timeline": [
            {"year": "540 CE", "event": "Pulakeshin I establishes Vatapi (Badami) as the Chalukya capital."},
            {"year": "578 CE", "event": "Mangalesha completes Cave 3 (Vaishnava cave) per pillar inscription."},
            {"year": "642 CE", "event": "Pallava king Narasimhavarman I briefly occupies Vatapi."},
        ],
        "important_events": [
            "Excavation of Caves 1–4 in the 6th century CE",
            "Construction of Bhuthanatha group of temples",
        ],
        "visitor_info": {
            "timings": "06:00 AM – 06:00 PM",
            "entry_fee": "₹25 (Indian Citizens), ₹300 (Foreign Tourists)",
            "best_season": "October to March",
            "nearest_station": "Badami Railway Station (5 km)",
            "accessibility": "Steep rock-cut steps connect Caves 1 through 4",
        },
        "suggested_duration_hours": 3.0,
        "nearby_attractions": [
            {"name": "Bhuthanatha Group of Temples", "distance_km": 0.6, "description": "Sandstone shrines mirrored in Agastya Lake."},
            {"name": "Banashankari Amma Temple", "distance_km": 5.5, "description": "Historic temple complex with an ancient stepped tank."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Badami_Cave_Temples_from_Agastya_lake.jpg?width=1200",
        "sources": [
            {"title": "Badami Cave Temples", "publisher": "Archaeological Survey of India", "url": "https://asi.nic.in/"},
        ],
        "is_featured": False,
        "popularity_score": 88,
    },
    {
        "slug": "aihole",
        "name": "Aihole (Durga Temple & Complex)",
        "country": "India",
        "state": "Karnataka",
        "city": "Aihole",
        "latitude": 16.0191,
        "longitude": 75.8825,
        "category": "Archaeological Sites",
        "historical_period": "5th–8th Century CE (Chalukya Dynasty)",
        "unesco_status": None,
        "short_description": "Renowned as the 'Cradle of Indian Temple Architecture', home to over 120 experimental stone temples.",
        "detailed_history": (
            "Aihole (ancient Ayyavole or Aryapura) was an influential mercantile and artistic centre of the Early Chalukyas. "
            "Unlike any single uniform monument, Aihole functioned as an architectural laboratory where guild artisans tested apsidal plans, stepped shikharas, and pillared porches before perfecting them at Pattadakal."
        ),
        "architecture": (
            "The iconic 7th–8th century Durga Temple (named after 'durg' meaning fort/enclosure, not Goddess Durga) features a rare apsidal plan inspired by Buddhist chaitya halls, encircled by a colonnaded ambulatory walkway. "
            "Other landmarks include the Lad Khan Temple (modeled on wooden assembly halls) and the Meguti Jain Temple containing Ravikirti's famous 634 CE inscription."
        ),
        "cultural_significance": (
            "Meguti Temple's 634 CE Sanskrit inscription by poet Ravikirti praises Pulakeshin II's victory over Harshavardhana and mentions poets Kalidasa and Bharavi, making it an invaluable epigraphic record."
        ),
        "interesting_facts": [
            "Over 120 temples survive in and around the small village of Aihole.",
            "The Meguti Hill inscription of 634 CE is one of the most cited historical records of classical India.",
            "The Durga Temple's horseshoe-shaped apsidal plan is exceedingly rare in Hindu temple architecture.",
        ],
        "historical_timeline": [
            {"year": "c. 5th–6th Century CE", "event": "Construction of early Lad Khan and Kontigudi shrines."},
            {"year": "634 CE", "event": "Poet Ravikirti engraves the Aihole Prashasti at Meguti Jain Temple."},
            {"year": "c. 7th–8th Century CE", "event": "Completion of the apsidal Durga Temple."},
        ],
        "important_events": [
            "Aihole Prashasti inscription under Pulakeshin II (634 CE)",
            "Development of the Ayyavole 500 merchant guild network",
        ],
        "visitor_info": {
            "timings": "06:00 AM – 06:00 PM",
            "entry_fee": "₹25 (Indian Citizens), ₹300 (Foreign Tourists)",
            "best_season": "October to March",
            "nearest_station": "Badami Railway Station (35 km)",
            "accessibility": "Level lawns at the Durga Temple complex",
        },
        "suggested_duration_hours": 2.5,
        "nearby_attractions": [
            {"name": "Pattadakal", "distance_km": 14.0, "description": "UNESCO World Heritage Chalukya temple complex."},
            {"name": "Huchappayya Matha Temple", "distance_km": 0.8, "description": "Carved sandstone shrine in Aihole village."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Durga_Temple,_Aihole.jpg?width=1200",
        "sources": [
            {"title": "Aihole Monuments", "publisher": "Archaeological Survey of India", "url": "https://asi.nic.in/"},
        ],
        "is_featured": False,
        "popularity_score": 84,
    },
    {
        "slug": "mysore-palace",
        "name": "Mysore Palace (Amba Vilas Palace)",
        "country": "India",
        "state": "Karnataka",
        "city": "Mysuru",
        "latitude": 12.3052,
        "longitude": 76.6552,
        "category": "Forts and Palaces",
        "historical_period": "1897–1912 CE (Wadiyar Dynasty)",
        "unesco_status": None,
        "short_description": "Opulent Indo-Saracenic royal residence of the Wadiyar dynasty, illuminated by nearly 100,000 lights.",
        "detailed_history": (
            "The present Amba Vilas Palace stands on the site of earlier wooden royal residences of the Wadiyar rulers of Mysuru. "
            "After an accidental fire destroyed the older wooden palace in 1897 during a royal wedding, Maharani Regent Kempananjammanni Vani Vilasa Sannidhana and Maharaja Krishnaraja Wadiyar IV commissioned British architect Henry Irwin to design a fire-resistant grand palace, completed in 1912."
        ),
        "architecture": (
            "A masterwork of Indo-Saracenic architecture, the three-storey grey granite structure crowned with deep pink marble domes blends Hindu, Mughal, Rajput, and Gothic elements. "
            "Inside, the Kalyana Mantapa (marriage pavilion) features octagonal stained-glass ceilings, cast-iron pillars from Glasgow, Belgian chandeliers, and murals depicting the Mysuru Dasara procession."
        ),
        "cultural_significance": (
            "Mysore Palace is the ceremonial heart of Nada Habba (Mysuru Dasara), a 400-year-old royal and civic festival celebrated across Karnataka."
        ),
        "interesting_facts": [
            "On Sundays and public holidays, the palace facade is illuminated by roughly 97,000 incandescent bulbs.",
            "The palace complex encloses twelve historic temples spanning the 14th to 20th centuries.",
            "During Dasara, the golden throne (Ratna Simhasana) is assembled for public viewing.",
        ],
        "historical_timeline": [
            {"year": "1897 CE", "event": "Old wooden palace damaged by fire; reconstruction commissioned."},
            {"year": "1912 CE", "event": "Present Indo-Saracenic palace completed under Maharaja Krishnaraja Wadiyar IV."},
            {"year": "1974 CE", "event": "Palace opened to the public under Karnataka state administration."},
        ],
        "important_events": [
            "Completion of Amba Vilas Palace (1912 CE)",
            "Annual Mysuru Dasara Royal Durbar & Jumboo Savari",
        ],
        "visitor_info": {
            "timings": "10:00 AM – 05:30 PM (Illumination: Sun & holidays 07:00 PM – 07:45 PM)",
            "entry_fee": "₹100 (Adults), ₹50 (Children)",
            "best_season": "October to February (especially Dasara season)",
            "nearest_station": "Mysuru Junction (2.5 km)",
            "accessibility": "Wheelchair ramps and lifts available on ground level",
        },
        "suggested_duration_hours": 2.5,
        "nearby_attractions": [
            {"name": "Chamundi Hill & Temple", "distance_km": 12.0, "description": "Hilltop temple offering panoramic views of Mysuru city."},
            {"name": "Jaganmohan Palace Art Gallery", "distance_km": 0.9, "description": "Historic royal palace housing Raja Ravi Varma paintings."},
        ],
        "image_url": "/images/mysore-palace.jpg",
        "sources": [
            {"title": "Mysore Palace Official Portal", "publisher": "Mysore Palace Board, Govt. of Karnataka", "url": "https://mysorepalace.karnataka.gov.in/"},
        ],
        "is_featured": True,
        "popularity_score": 96,
    },
    {
        "slug": "belur-chennakeshava-temple",
        "name": "Belur Chennakeshava Temple",
        "country": "India",
        "state": "Karnataka",
        "city": "Belur",
        "latitude": 13.1623,
        "longitude": 75.8606,
        "category": "Ancient Temples",
        "historical_period": "1117 CE (Hoysala Empire)",
        "unesco_status": "UNESCO World Heritage Site (Sacred Ensembles of the Hoysalas, 2023)",
        "short_description": "Exquisite 12th-century Hoysala soapstone temple famed for its celestial dancer brackets (Madanikas) and star-shaped platform.",
        "detailed_history": (
            "Commissioned by Hoysala King Vishnuvardhana in 1117 CE to celebrate his military victory over the Cholas at Talakadu, the Chennakeshava Temple at Belur (ancient Velapura) took three generations—over 103 years—to complete. "
            "Dedicated to Chennakeshava ('Handsome Vishnu'), it remains an active centre of worship."
        ),
        "architecture": (
            "Crafted from fine-grained chloritic schist (soapstone) that hardens on exposure to air, the temple sits on a raised star-shaped (stellate) jagati platform. "
            "Master sculptors such as Dasoja and Chavana carved 42 exquisite bracket figures (Shilabalikas/Madanikas), lathe-turned pillars including the Narasimha Pillar, and intricately detailed friezes."
        ),
        "cultural_significance": (
            "Together with Halebidu and Somanathapura, Belur was inscribed on the UNESCO World Heritage List in 2023 as part of the 'Sacred Ensembles of the Hoysalas'."
        ),
        "interesting_facts": [
            "Unlike many ruined monuments, daily rituals have continued here since the 12th century.",
            "The Gravity Pillar (Kappe Chennigaraya courtyard) stands 42 feet tall balanced solely by its own weight without foundation mortar.",
            "Sculptors signed their names beneath many Madanika bracket statues.",
        ],
        "historical_timeline": [
            {"year": "1117 CE", "event": "Consecration initiated by King Vishnuvardhana."},
            {"year": "1220 CE", "event": "Completion of outer mandapa additions under Veera Ballala II."},
            {"year": "2023 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Hoysala victory at Talakadu commemorated (1117 CE)",
            "UNESCO World Heritage inscription (2023)",
        ],
        "visitor_info": {
            "timings": "07:30 AM – 08:00 PM",
            "entry_fee": "Free entry (Modest attire required)",
            "best_season": "September to March",
            "nearest_station": "Hassan Junction (38 km)",
            "accessibility": "Steps at eastern entrance; smooth stone courtyard",
        },
        "suggested_duration_hours": 2.0,
        "nearby_attractions": [
            {"name": "Halebidu Hoysaleswara Temple", "distance_km": 16.5, "description": "Twin-shrined Hoysala masterpiece filled with continuous narrative friezes."},
            {"name": "Shravanabelagola", "distance_km": 82.0, "description": "Ancient Jain pilgrimage site with the monolithic Gommateshwara statue."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Chennakeshava_Temple,_Belur,_Karnataka.jpg?width=1200",
        "sources": [
            {"title": "Sacred Ensembles of the Hoysalas", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/1670/"},
        ],
        "is_featured": False,
        "popularity_score": 91,
    },
    {
        "slug": "halebidu-hoysaleswara-temple",
        "name": "Halebidu Hoysaleswara Temple",
        "country": "India",
        "state": "Karnataka",
        "city": "Halebidu",
        "latitude": 13.2130,
        "longitude": 75.9942,
        "category": "Ancient Temples",
        "historical_period": "12th Century CE (Hoysala Empire)",
        "unesco_status": "UNESCO World Heritage Site (Sacred Ensembles of the Hoysalas, 2023)",
        "short_description": "Twin-shrined Hoysala soapstone monument celebrated for uninterrupted horizontal friezes of elephants, epics, and deities.",
        "detailed_history": (
            "Built around 1121–1160 CE during the reign of Hoysala King Vishnuvardhana at Dorasamudra (modern Halebidu, 'Old Capital'), the Hoysaleswara Temple was sponsored by wealthy citizens and royal officials led by Ketamalla. "
            "Though the capital was sacked in the early 14th century, the intricate twin-temple platform survived."
        ),
        "architecture": (
            "Dedicated to Shiva in twin sanctums (Hoysaleswara and Shantaleswara), the exterior walls contain over 240 richly carved divine images above horizontal registers of elephants, lions, scroll motifs, horses, and epic scenes from the Ramayana and Mahabharata. "
            "Two monumental Nandi pavilions face the eastern entrances."
        ),
        "cultural_significance": (
            "Halebidu represents the pinnacle of Hoysala sculptural density—no two elephant reliefs along its kilometres of friezes are carved identically."
        ),
        "interesting_facts": [
            "Over 1,200 unique elephant carvings form the lowest continuous frieze around the temple base.",
            "The polished dark soapstone pillars inside reflect natural light like mirrors.",
            "Included in UNESCO's 2023 'Sacred Ensembles of the Hoysalas' inscription.",
        ],
        "historical_timeline": [
            {"year": "c. 1121 CE", "event": "Construction begins in the Hoysala capital Dorasamudra."},
            {"year": "c. 1160 CE", "event": "Main twin shrines and Nandi mandapas completed."},
            {"year": "2023 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Rise of Dorasamudra as Hoysala imperial capital",
            "UNESCO recognition in 2023",
        ],
        "visitor_info": {
            "timings": "06:30 AM – 06:30 PM",
            "entry_fee": "Free (Museum adjacent ₹5)",
            "best_season": "September to March",
            "nearest_station": "Hassan Junction (31 km)",
            "accessibility": "Ground-level garden paths around the temple platform",
        },
        "suggested_duration_hours": 2.0,
        "nearby_attractions": [
            {"name": "Belur Chennakeshava Temple", "distance_km": 16.5, "description": "Sister Hoysala monument dedicated to Vishnu."},
            {"name": "Kedareshwara Temple, Halebidu", "distance_km": 0.6, "description": "Smaller star-shaped Hoysala Shiva temple nearby."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Hoysaleswara_temple_at_Halebidu.jpg?width=1200",
        "sources": [
            {"title": "Sacred Ensembles of the Hoysalas", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/1670/"},
        ],
        "is_featured": False,
        "popularity_score": 89,
    },
    {
        "slug": "taj-mahal",
        "name": "Taj Mahal",
        "country": "India",
        "state": "Uttar Pradesh",
        "city": "Agra",
        "latitude": 27.1751,
        "longitude": 78.0421,
        "category": "UNESCO World Heritage Sites",
        "historical_period": "1632–1653 CE (Mughal Empire)",
        "unesco_status": "UNESCO World Heritage Site (Inscribed 1983)",
        "short_description": "Iconic ivory-white Makrana marble mausoleum built by Emperor Shah Jahan on the banks of the Yamuna River.",
        "detailed_history": (
            "Commissioned in 1632 CE by Mughal Emperor Shah Jahan in memory of his beloved wife Mumtaz Mahal, who died in 1631 CE, the Taj Mahal complex took roughly 22 years to complete under the chief architectural supervision of Ustad Ahmad Lahori. "
            "Over 20,000 artisans, calligraphers, and stonecutters from across India, Persia, and Central Asia contributed to the mausoleum, mosque, jawab, and charbagh gardens."
        ),
        "architecture": (
            "Built of translucent white Makrana marble from Rajasthan over a red sandstone plinth, the mausoleum exemplifies bilateral Mughal symmetry. "
            "Its double-layered onion dome rises 73 metres, flanked by four subtly outward-tilted minarets (engineered to protect the tomb in an earthquake) and adorned with pietra dura (parchin kari) semi-precious stone inlays and Thuluth calligraphy."
        ),
        "cultural_significance": (
            "Widely celebrated as the jewel of Indo-Islamic architecture, the Taj Mahal symbolizes eternal devotion and harmonious geometric proportion."
        ),
        "interesting_facts": [
            "The four minarets lean slightly outward so they would fall away from the central tomb during an earthquake.",
            "Calligraphy along the pishtaq arch increases in size upward so it reads uniformly from ground level.",
            "The marble shifts hues from soft rose at dawn to luminous white at noon and warm gold at sunset.",
        ],
        "historical_timeline": [
            {"year": "1632 CE", "event": "Construction of the mausoleum begins under Shah Jahan."},
            {"year": "1648 CE", "event": "Main marble mausoleum completed."},
            {"year": "1653 CE", "event": "Entire Charbagh complex, mosque, and gateways finished."},
            {"year": "1983 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Commissioning by Shah Jahan (1632 CE)",
            "Inscribed as UNESCO World Heritage Site (1983)",
        ],
        "visitor_info": {
            "timings": "Sunrise to Sunset (Closed on Fridays)",
            "entry_fee": "₹50 + ₹200 mausoleum (Indian), ₹1,100 + ₹200 (Foreign)",
            "best_season": "October to March",
            "nearest_station": "Agra Cantt (6 km)",
            "accessibility": "Battery carts from parking to gate; ramps available",
        },
        "suggested_duration_hours": 3.0,
        "nearby_attractions": [
            {"name": "Agra Fort", "distance_km": 2.5, "description": "Massive red sandstone Mughal citadel along the Yamuna."},
            {"name": "Mehtab Bagh", "distance_km": 1.8, "description": "Moonlight garden across the Yamuna offering sunset views of the Taj."},
        ],
        "image_url": "/images/taj-mahal.jpg",
        "sources": [
            {"title": "Taj Mahal", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/252/"},
        ],
        "is_featured": True,
        "popularity_score": 100,
    },
    {
        "slug": "red-fort",
        "name": "Red Fort (Lal Qila)",
        "country": "India",
        "state": "Delhi",
        "city": "New Delhi",
        "latitude": 28.6562,
        "longitude": 77.2410,
        "category": "Forts and Palaces",
        "historical_period": "1638–1648 CE (Mughal Empire)",
        "unesco_status": "UNESCO World Heritage Site (Inscribed 2007)",
        "short_description": "Massive red sandstone imperial citadel of Shahjahanabad and the symbolic site of India's Independence Day address.",
        "detailed_history": (
            "Constructed between 1638 and 1648 CE when Emperor Shah Jahan shifted the Mughal capital from Agra to Shahjahanabad (Old Delhi), the Red Fort served as the seat of Mughal power for nearly two centuries. "
            "Following the Revolt of 1857, it was occupied by the British administration until India's independence on 15 August 1947, when Prime Minister Jawaharlal Nehru raised the national flag at Lahori Gate."
        ),
        "architecture": (
            "Designed by Ustad Ahmad Lahori, its octagonal 2.4-kilometre red sandstone ramparts enclose marble pavilions linked by the Nahr-i-Bihisht ('Stream of Paradise') water channel: Diwan-i-Am (Hall of Public Audience), Diwan-i-Khas (Hall of Private Audience), Rang Mahal, and the pearl-white Moti Masjid added by Aurangzeb."
        ),
        "cultural_significance": (
            "Every August 15, the Prime Minister of India hoists the tricolour from the Red Fort ramparts, making it a living emblem of modern Indian sovereignty."
        ),
        "interesting_facts": [
            "The fort was originally known as Qila-i-Mubarak ('Blessed Fort').",
            "The famous Persian couplet inscribed in Diwan-i-Khas translates to: 'If there be a paradise on earth, it is this, it is this, it is this.'",
            "Its covered Chhatta Chowk arcade is one of the earliest surviving covered bazaars in India.",
        ],
        "historical_timeline": [
            {"year": "1639 CE", "event": "Foundation laid for Shahjahanabad's imperial palace-fortress."},
            {"year": "1648 CE", "event": "Shah Jahan formally inaugurates the completed fort."},
            {"year": "1947 CE", "event": "First Indian Independence Day flag hoisted at Lahori Gate."},
            {"year": "2007 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Completion of Shahjahanabad capital (1648 CE)",
            "Independence Day flag hoisting (15 August 1947)",
        ],
        "visitor_info": {
            "timings": "09:30 AM – 04:30 PM (Closed Mondays)",
            "entry_fee": "₹35 (Indian), ₹550 (Foreign)",
            "best_season": "October to March",
            "nearest_station": "Lal Quila Metro Station (0.4 km)",
            "accessibility": "Wide pathways across gardens and pavilions",
        },
        "suggested_duration_hours": 3.0,
        "nearby_attractions": [
            {"name": "Jama Masjid", "distance_km": 0.9, "description": "17th-century grand Mughal mosque commissioned by Shah Jahan."},
            {"name": "Chandni Chowk", "distance_km": 0.5, "description": "Historic 17th-century market boulevard."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Red_Fort_in_Delhi_03-2016_img3.jpg?width=1200",
        "sources": [
            {"title": "Red Fort Complex", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/231/"},
        ],
        "is_featured": True,
        "popularity_score": 95,
    },
    {
        "slug": "qutub-minar",
        "name": "Qutub Minar & Complex",
        "country": "India",
        "state": "Delhi",
        "city": "New Delhi",
        "latitude": 28.5245,
        "longitude": 77.1855,
        "category": "Historical Monuments",
        "historical_period": "1199–1369 CE (Delhi Sultanate)",
        "unesco_status": "UNESCO World Heritage Site (Inscribed 1993)",
        "short_description": "72.5-metre fluted red sandstone and marble victory tower standing beside the ancient rust-resistant Iron Pillar.",
        "detailed_history": (
            "Begun in 1199 CE by Qutb-ud-din Aibak and completed up to four storeys by his successor Shams-ud-din Iltutmish, the Qutub Minar was later repaired and raised to five storeys by Firoz Shah Tughlaq after lightning damage in 1369 CE. "
            "The surrounding complex houses the Quwwat-ul-Islam Mosque, Alai Darwaza, and the 4th-century CE Iron Pillar."
        ),
        "architecture": (
            "Rising 72.5 metres with a base diameter of 14.3 metres tapering to 2.7 metres, the tower displays alternating angular and rounded flutes encircled by projecting balconies with muqarnas stalactite corbels and bands of Kufic and Naskh inscriptions. "
            "The nearby Alai Darwaza (1311 CE) introduces the true horseshoe arch and geometric sandstone-marble inlay."
        ),
        "cultural_significance": (
            "Standing in the courtyard is the 7.2-metre Gupta-era Iron Pillar of Chandragupta II (c. 4th–5th century CE), celebrated worldwide for its remarkable metallurgical corrosion resistance."
        ),
        "interesting_facts": [
            "The Qutub Minar remains the tallest brick/stone minaret tower of its kind in the world.",
            "The 1,600-year-old Gupta Iron Pillar has resisted significant rusting thanks to high phosphorus content forming a protective passive film.",
            "Alai Minar nearby is an unfinished 24-metre rubble core commissioned by Alauddin Khalji.",
        ],
        "historical_timeline": [
            {"year": "c. 400 CE", "event": "Gupta-era Iron Pillar cast with Sanskrit Brahmi inscription."},
            {"year": "1199 CE", "event": "Foundation of Qutub Minar laid by Qutb-ud-din Aibak."},
            {"year": "1311 CE", "event": "Alai Darwaza built by Alauddin Khalji."},
            {"year": "1993 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Construction by Aibak, Iltutmish, and Firoz Shah Tughlaq",
            "UNESCO inscription (1993)",
        ],
        "visitor_info": {
            "timings": "07:00 AM – 05:00 PM",
            "entry_fee": "₹35 (Indian), ₹550 (Foreign)",
            "best_season": "October to March",
            "nearest_station": "Qutab Minar Metro Station (1.8 km)",
            "accessibility": "Paved sandstone pathways throughout the archaeological park",
        },
        "suggested_duration_hours": 2.0,
        "nearby_attractions": [
            {"name": "Mehrauli Archaeological Park", "distance_km": 0.4, "description": "Sprawling park containing over 100 monuments spanning a millennium."},
            {"name": "Lotus Temple", "distance_km": 9.5, "description": "Modern expressionist Bahá'í House of Worship."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Qutub_Minar_Tower.jpg?width=1200",
        "sources": [
            {"title": "Qutb Minar and its Monuments, Delhi", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/233/"},
        ],
        "is_featured": False,
        "popularity_score": 93,
    },
    {
        "slug": "ajanta-caves",
        "name": "Ajanta Caves",
        "country": "India",
        "state": "Maharashtra",
        "city": "Chhatrapati Sambhajinagar",
        "latitude": 20.5519,
        "longitude": 75.7033,
        "category": "Archaeological Sites",
        "historical_period": "2nd Century BCE – 6th Century CE (Satavahana & Vakataka)",
        "unesco_status": "UNESCO World Heritage Site (Inscribed 1983)",
        "short_description": "30 rock-cut Buddhist cave sanctuaries carved into a horseshoe basalt gorge, famed for luminous ancient murals.",
        "detailed_history": (
            "Excavated in two main phases—an early Hinayana phase (2nd–1st century BCE) under Satavahana patronage and a grand Mahayana flowering (5th–6th century CE) under the Vakataka Emperor Harishena—Ajanta served as a secluded monastic retreat (viharas) and prayer halls (chaityagrihas). "
            "After centuries hidden by forest, British officer John Smith accidentally rediscovered Cave 10 in 1819 during a hunting expedition."
        ),
        "architecture": (
            "Carved entirely from top to bottom out of volcanic Deccan basalt cliffs curving above the Waghora River, Ajanta features ribbed barrel-vaulted chaitya halls with monumental stupas and pillared monastic viharas. "
            "Its tempera mural paintings—notably Padmapani and Vajrapani Bodhisattvas in Cave 1 and Jataka tales in Cave 17—are regarded as masterpieces of classical Indian art."
        ),
        "cultural_significance": (
            "Ajanta's murals influenced Buddhist artistic traditions across Central Asia, Dunhuang, Sri Lanka, and Southeast Asia."
        ),
        "interesting_facts": [
            "The paintings were executed using natural mineral pigments such as lapis lazuli, ochre, and lampblack over clay-lime plaster.",
            "Cave 26 contains a 7-metre sculpture of the Reclining Buddha (Parinirvana).",
            "The caves were carved completely without scaffolding from the ceiling downward.",
        ],
        "historical_timeline": [
            {"year": "c. 2nd Century BCE", "event": "First phase of rock-cut Buddhist caves excavated."},
            {"year": "c. 460–480 CE", "event": "Vakataka Emperor Harishena patronizes Caves 1, 2, 16, and 17."},
            {"year": "1819 CE", "event": "Rediscovered by Captain John Smith."},
            {"year": "1983 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Vakataka mural renaissance (5th century CE)",
            "Rediscovery in 1819 CE",
        ],
        "visitor_info": {
            "timings": "09:00 AM – 05:00 PM (Closed Mondays)",
            "entry_fee": "₹40 (Indian), ₹600 (Foreign)",
            "best_season": "October to March",
            "nearest_station": "Jalgaon Junction (58 km) / Chhatrapati Sambhajinagar (100 km)",
            "accessibility": "Eco-friendly shuttle buses to foothills; stepped climb to cave terrace",
        },
        "suggested_duration_hours": 4.0,
        "nearby_attractions": [
            {"name": "Ellora Caves", "distance_km": 100.0, "description": "Monumental rock-cut complex spanning Buddhist, Hindu, and Jain caves."},
            {"name": "Ajanta Viewpoint", "distance_km": 3.5, "description": "Panoramic cliff overlook of the entire horseshoe gorge."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Ajanta_Caves_Panoramic_View.jpg?width=1200",
        "sources": [
            {"title": "Ajanta Caves", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/242/"},
        ],
        "is_featured": True,
        "popularity_score": 94,
    },
    {
        "slug": "ellora-caves",
        "name": "Ellora Caves",
        "country": "India",
        "state": "Maharashtra",
        "city": "Chhatrapati Sambhajinagar",
        "latitude": 20.0268,
        "longitude": 75.1771,
        "category": "UNESCO World Heritage Sites",
        "historical_period": "6th–10th Century CE (Kalachuri, Chalukya & Rashtrakuta)",
        "unesco_status": "UNESCO World Heritage Site (Inscribed 1983)",
        "short_description": "34 rock-cut Buddhist, Hindu, and Jain caves crowned by the monolithic Kailasa Temple carved from a single mountain.",
        "detailed_history": (
            "Carved along the Charanandri basalt hills between the 6th and 10th centuries CE, Ellora comprises 12 Buddhist caves (south), 17 Hindu caves (centre), and 5 Jain caves (north) excavated along an ancient Deccan trade route. "
            "Cave 16—the colossal Kailasa Temple—was commissioned by Rashtrakuta King Krishna I (r. 756–773 CE)."
        ),
        "architecture": (
            "The Kailasa Temple (Cave 16) is the largest monolithic rock-cut structure in the world: workers quarried an estimated 200,000+ tonnes of basalt top-down to expose a multi-storey Dravidian temple, courtyard, life-size stone elephants, and 15-metre victory pillars from one continuous cliff face. "
            "Jain Cave 32 (Indra Sabha) and Buddhist Cave 10 (Vishvakarma carpenter's cave) reveal remarkable acoustic and sculptural precision."
        ),
        "cultural_significance": (
            "Ellora stands as an enduring testament to ancient Indian religious coexistence, uniting Buddhist, Hindu, and Jain sanctuaries within a single 2-kilometre escarpment."
        ),
        "interesting_facts": [
            "Unlike built temples, Kailasa Temple could not be corrected if a chisel slipped—every pillar and bridge was planned before excavation began.",
            "Cave 10 (Vishvakarma) has a massive curved ceiling carved to imitate wooden ribs.",
            "Caves 1–34 span nearly 400 years of continuous rock-cut craftsmanship.",
        ],
        "historical_timeline": [
            {"year": "c. 600–730 CE", "event": "Buddhist and early Hindu caves excavated."},
            {"year": "c. 757–783 CE", "event": "Rashtrakuta King Krishna I commissions Cave 16 (Kailasa Temple)."},
            {"year": "c. 9th–10th Century CE", "event": "Digambara Jain caves (30–34) completed."},
            {"year": "1983 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Monolithic excavation of Kailasa Temple under Krishna I",
            "UNESCO inscription (1983)",
        ],
        "visitor_info": {
            "timings": "06:00 AM – 06:00 PM (Closed Tuesdays)",
            "entry_fee": "₹40 (Indian), ₹600 (Foreign)",
            "best_season": "October to March",
            "nearest_station": "Chhatrapati Sambhajinagar (Aurangabad, 30 km)",
            "accessibility": "Ground-level entry directly into Cave 16 courtyard",
        },
        "suggested_duration_hours": 4.0,
        "nearby_attractions": [
            {"name": "Grishneshwar Jyotirlinga Temple", "distance_km": 1.0, "description": "Historic 18th-century red sandstone temple adjacent to Ellora."},
            {"name": "Daulatabad Fort", "distance_km": 14.0, "description": "Formidable 12th-century hill fortress of Devagiri."},
        ],
        "image_url": "/images/ellora-caves.jpg",
        "sources": [
            {"title": "Ellora Caves", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/243/"},
        ],
        "is_featured": True,
        "popularity_score": 96,
    },
    {
        "slug": "konark-sun-temple",
        "name": "Konark Sun Temple",
        "country": "India",
        "state": "Odisha",
        "city": "Konark",
        "latitude": 19.8876,
        "longitude": 86.0945,
        "category": "Ancient Temples",
        "historical_period": "c. 1250 CE (Eastern Ganga Dynasty)",
        "unesco_status": "UNESCO World Heritage Site (Inscribed 1984)",
        "short_description": "13th-century Kalinga temple sculpted as a colossal stone chariot of Sun God Surya with 24 carved wheels.",
        "detailed_history": (
            "Built around 1250 CE by King Narasimhadeva I of the Eastern Ganga dynasty near the Bay of Bengal coast, Konark ('Kona' corner + 'Arka' sun) was conceived as a monumental royal dedication to Surya. "
            "Its towering main sanctum (rekha deul) collapsed over the centuries, leaving the grand pyramidal Jagamohana (audience hall) and Natamandira (dance hall) standing."
        ),
        "architecture": (
            "Constructed from khondalite, laterite, and chlorite stone, the temple depicts Surya's chariot drawn by seven spirited horses and carried on 12 pairs (24) of intricately carved stone wheels nearly 3 metres in diameter. "
            "The wheel spokes double as accurate sundials capable of measuring time down to minutes."
        ),
        "cultural_significance": (
            "Konark marks the culmination of Kalinga temple architecture and inspires Odisha's Odissi classical dance festival held beside the monument each December."
        ),
        "interesting_facts": [
            "The 24 chariot wheels function as precision sundials whose shadows indicate the time of day.",
            "European sailors once called it the 'Black Pagoda' due to its dark weathered stone silhouette from the sea.",
            "Its wheels are depicted on India's ₹10 currency note.",
        ],
        "historical_timeline": [
            {"year": "c. 1250 CE", "event": "King Narasimhadeva I builds the Sun Temple at Konark."},
            {"year": "1903 CE", "event": "British conservation engineers fill the Jagamohana interior with sand to stabilize the structure."},
            {"year": "1984 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Consecration under Eastern Ganga ruler Narasimhadeva I",
            "Annual Konark Dance Festival",
        ],
        "visitor_info": {
            "timings": "06:00 AM – 08:00 PM",
            "entry_fee": "₹40 (Indian), ₹600 (Foreign)",
            "best_season": "October to February",
            "nearest_station": "Puri Railway Station (35 km)",
            "accessibility": "Wheelchair-accessible paved paths across the lawn",
        },
        "suggested_duration_hours": 2.5,
        "nearby_attractions": [
            {"name": "Chandrabhaga Beach", "distance_km": 3.0, "description": "Scenic coastline famed for sunrise views."},
            {"name": "ASI Sun Temple Museum", "distance_km": 0.4, "description": "Preserves fallen sculptures and structural fragments from Konark."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Konark_Sun_Temple_Front_View.jpg?width=1200",
        "sources": [
            {"title": "Sun Temple, Konârak", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/246/"},
        ],
        "is_featured": False,
        "popularity_score": 92,
    },
    {
        "slug": "khajuraho-temples",
        "name": "Khajuraho Group of Monuments",
        "country": "India",
        "state": "Madhya Pradesh",
        "city": "Khajuraho",
        "latitude": 24.8318,
        "longitude": 79.9199,
        "category": "Ancient Temples",
        "historical_period": "950–1050 CE (Chandela Dynasty)",
        "unesco_status": "UNESCO World Heritage Site (Inscribed 1986)",
        "short_description": "Graceful Nagara-style sandstone temples renowned for soaring mountain-like spires and expressive sculptures.",
        "detailed_history": (
            "Built between 950 and 1050 CE under the Chandela rulers of Bundelkhand, Khajuraho originally boasted around 85 Hindu and Jain temples, of which approximately 25 survive across Western, Eastern, and Southern groups. "
            "King Vidyadhara commissioned the grand Kandariya Mahadeva Temple in the early 11th century."
        ),
        "architecture": (
            "Exemplifying the Nagara architectural tradition, temples sit on elevated jagati terraces without enclosing walls and rise through cascading shikharas (urushringas) imitating Mount Kailash. "
            "Sculptures celebrate every facet of medieval life—musicians, dancers, deities, daily rituals, and philosophical symbolism."
        ),
        "cultural_significance": (
            "Khajuraho mirrors the syncretic patronage of Hindu (Shaiva, Vaishnava) and Jain faiths side by side and hosts the acclaimed Khajuraho Dance Festival."
        ),
        "interesting_facts": [
            "Only about 10% of Khajuraho's sculptures depict mithuna (erotic) motifs; the vast majority portray gods, royal scenes, musicians, and celestial apsaras.",
            "The Kandariya Mahadeva Temple features 84 subsidiary spires rising around the main shikhara.",
            "Temples are built of finely fitted buff, pink, and pale yellow sandstone held together without mortar.",
        ],
        "historical_timeline": [
            {"year": "c. 954 CE", "event": "Lakshmana Temple dedicated under Chandela ruler Yashovarman."},
            {"year": "c. 1025–1050 CE", "event": "Kandariya Mahadeva Temple completed under Vidyadhara."},
            {"year": "1986 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Chandela architectural zenith (10th–11th century CE)",
            "UNESCO World Heritage inscription (1986)",
        ],
        "visitor_info": {
            "timings": "Sunrise to Sunset",
            "entry_fee": "₹40 (Indian), ₹600 (Foreign) for Western Group",
            "best_season": "October to March",
            "nearest_station": "Khajuraho Railway Station (7 km)",
            "accessibility": "Manicured garden paths in the Western Group",
        },
        "suggested_duration_hours": 3.5,
        "nearby_attractions": [
            {"name": "Raneh Falls Canyon", "distance_km": 20.0, "description": "Crystalline granite gorge along the Ken River."},
            {"name": "Panna National Park", "distance_km": 28.0, "description": "Biodiverse tiger reserve and natural sanctuary."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Kandariya_Mahadeva_Temple,_Khajuraho.jpg?width=1200",
        "sources": [
            {"title": "Khajuraho Group of Monuments", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/240/"},
        ],
        "is_featured": False,
        "popularity_score": 90,
    },
    {
        "slug": "sanchi-stupa",
        "name": "Great Stupa at Sanchi",
        "country": "India",
        "state": "Madhya Pradesh",
        "city": "Sanchi",
        "latitude": 23.4793,
        "longitude": 77.7398,
        "category": "Archaeological Sites",
        "historical_period": "3rd Century BCE – 12th Century CE (Mauryan to Gupta)",
        "unesco_status": "UNESCO World Heritage Site (Inscribed 1989)",
        "short_description": "Oldest surviving stone Buddhist sanctuary in India, commissioned by Emperor Ashoka with richly carved torana gateways.",
        "detailed_history": (
            "The Great Stupa (Stupa No. 1) was originally commissioned in brick in the 3rd century BCE by Mauryan Emperor Ashoka, whose wife Devi hailed from nearby Vidisha. "
            "Later enlarged with stone under the Shunga dynasty and adorned with four intricately carved torana gateways in the 1st century BCE under the Satavahanas, Sanchi remained an active Buddhist centre until the 12th century CE."
        ),
        "architecture": (
            "The hemispherical dome (anda) is topped by a square railing (harmika) and triple umbrella (chattra), surrounded by a stone circumambulatory balustrade (vedika). "
            "The four gateways narrate the Buddha's life and Jataka tales using aniconic symbols—the Bodhi tree, empty throne, footprints, and wheel of law."
        ),
        "cultural_significance": (
            "Sanchi preserves one of the earliest surviving Ashokan pillar edicts and charts 1,400 years of Indian Buddhist artistic evolution."
        ),
        "interesting_facts": [
            "The Ashoka Pillar capital of four back-to-back lions found at Sanchi closely parallels India's national emblem from Sarnath.",
            "In the early reliefs on the toranas, the Buddha is never depicted in human form—only symbolically.",
            "Ivory carvers from nearby Vidisha helped sculpt the delicate stone reliefs on the Southern Gateway.",
        ],
        "historical_timeline": [
            {"year": "c. 3rd Century BCE", "event": "Emperor Ashoka erects the original brick stupa and polished sandstone pillar."},
            {"year": "c. 1st Century BCE", "event": "Four carved stone torana gateways added under Satavahana patronage."},
            {"year": "1912–1919 CE", "event": "Sir John Marshall directs landmark restoration of Sanchi."},
            {"year": "1989 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Mauryan foundation by Emperor Ashoka",
            "Conservation by Sir John Marshall and Begum Sultan Jahan of Bhopal",
        ],
        "visitor_info": {
            "timings": "06:30 AM – 06:30 PM",
            "entry_fee": "₹40 (Indian), ₹600 (Foreign)",
            "best_season": "October to March",
            "nearest_station": "Sanchi Railway Station (1.5 km) / Bhopal (46 km)",
            "accessibility": "Smooth uphill road and stone walkways around the hilltop complex",
        },
        "suggested_duration_hours": 2.5,
        "nearby_attractions": [
            {"name": "Udayagiri Caves", "distance_km": 9.0, "description": "5th-century Gupta rock-cut caves featuring the colossal Varaha relief."},
            {"name": "Sanchi Archaeological Museum", "distance_km": 0.4, "description": "Displays the polished Mauryan lion capital and ancient relics."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Sanchi_Stupa_from_eastern_side,_Madhya_Pradesh.jpg?width=1200",
        "sources": [
            {"title": "Buddhist Monuments at Sanchi", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/524/"},
        ],
        "is_featured": False,
        "popularity_score": 87,
    },
    {
        "slug": "fatehpur-sikri",
        "name": "Fatehpur Sikri",
        "country": "India",
        "state": "Uttar Pradesh",
        "city": "Fatehpur Sikri",
        "latitude": 27.0945,
        "longitude": 77.6679,
        "category": "Forts and Palaces",
        "historical_period": "1571–1585 CE (Mughal Empire)",
        "unesco_status": "UNESCO World Heritage Site (Inscribed 1986)",
        "short_description": "Emperor Akbar's short-lived red sandstone capital city, crowned by the towering Buland Darwaza.",
        "detailed_history": (
            "Founded in 1571 CE by Mughal Emperor Akbar in honour of Sufi saint Sheikh Salim Chishti, who had foretold the birth of Akbar's heir Prince Salim (Jahangir), Fatehpur Sikri served as the Mughal imperial capital until 1585 CE. "
            "Water scarcity and shifting strategic priorities toward Lahore led Akbar to relocate the court after just 14 years, leaving the sandstone city remarkably intact."
        ),
        "architecture": (
            "Built of local red Sikri sandstone, the complex fuses Timurid-Persian spatial design with Gujarati and Rajput craftsmanship. "
            "Highlights include the 54-metre-high Buland Darwaza ('Gate of Magnificence'), the white marble Tomb of Salim Chishti, the five-storeyed Panch Mahal wind pavilion, and the Diwan-i-Khas with its iconic lotus-carved central pillar."
        ),
        "cultural_significance": (
            "Fatehpur Sikri hosted Akbar's Ibadat Khana interfaith dialogues, where scholars of Hinduism, Islam, Jainism, Christianity, and Zoroastrianism debated philosophy and governance."
        ),
        "interesting_facts": [
            "Buland Darwaza is one of the tallest ceremonial gateways in the world at 54 metres.",
            "The Tomb of Salim Chishti features delicate single-piece marble lattice (jali) screens.",
            "The Pachisi Courtyard in front of Diwan-i-Khas resembles a giant stone board game.",
        ],
        "historical_timeline": [
            {"year": "1571 CE", "event": "Akbar begins building the planned capital city of Fatehpur Sikri."},
            {"year": "1575 CE", "event": "Ibadat Khana established for interfaith philosophical dialogues."},
            {"year": "1585 CE", "event": "Akbar moves the imperial court northwest; city preserved."},
            {"year": "1986 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Akbar's Ibadat Khana debates",
            "Erection of Buland Darwaza commemorating Gujarat conquest",
        ],
        "visitor_info": {
            "timings": "06:00 AM – 06:00 PM",
            "entry_fee": "₹50 (Indian), ₹610 (Foreign)",
            "best_season": "October to March",
            "nearest_station": "Agra Cantt (38 km)",
            "accessibility": "Shuttle buses from Gulistan parking to the palace gates",
        },
        "suggested_duration_hours": 3.0,
        "nearby_attractions": [
            {"name": "Keoladeo National Park, Bharatpur", "distance_km": 23.0, "description": "UNESCO-listed wetland bird sanctuary."},
            {"name": "Taj Mahal, Agra", "distance_km": 38.0, "description": "Iconic Mughal marble mausoleum."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Buland_Darwaza,_Fatehpur_Sikri.jpg?width=1200",
        "sources": [
            {"title": "Fatehpur Sikri", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/255/"},
        ],
        "is_featured": False,
        "popularity_score": 89,
    },
    {
        "slug": "amer-fort",
        "name": "Amer Fort (Amber Palace)",
        "country": "India",
        "state": "Rajasthan",
        "city": "Jaipur",
        "latitude": 26.9855,
        "longitude": 75.8513,
        "category": "Forts and Palaces",
        "historical_period": "1592–1727 CE (Kachwaha Rajputs)",
        "unesco_status": "UNESCO World Heritage Site (Hill Forts of Rajasthan, 2013)",
        "short_description": "Hilltop sandstone and marble Rajput citadel overlooking Maota Lake, famous for the glittering Sheesh Mahal.",
        "detailed_history": (
            "Originally built over an older 11th-century Meena stronghold, the grand Amer Palace was largely constructed from 1592 CE onward by Raja Man Singh I and expanded by Mirza Raja Jai Singh I and Sawai Jai Singh II before Jaipur became the new capital in 1727 CE."
        ),
        "architecture": (
            "Amer Fort combines Rajput military fortification with refined Mughal-influenced palace chambers across four terraced courtyards (Jaleb Chowk, Diwan-i-Am, Sheesh Mahal/Sukh Niwas, and Zenana). "
            "The Sheesh Mahal ('Palace of Mirrors') uses thousands of tiny convex Belgian mirrors inlaid in stucco so a single candle illuminates the entire ceiling."
        ),
        "cultural_significance": (
            "Part of the 'Hill Forts of Rajasthan' UNESCO serial property, Amer Fort showcases Rajput water harvesting, passive cooling architecture (Sukh Niwas), and royal courtly art."
        ),
        "interesting_facts": [
            "Sukh Niwas cooled summer air naturally by passing breezes over a cascading marble water channel.",
            "The Ganesh Pol gateway features vibrant frescoes painted using natural vegetable dyes.",
            "A subterranean tunnel connects Amer Fort to Jaigarh Fort high above the ridge.",
        ],
        "historical_timeline": [
            {"year": "1592 CE", "event": "Raja Man Singh I begins constructing the main palace complex."},
            {"year": "17th Century CE", "event": "Mirza Raja Jai Singh I builds the Sheesh Mahal and Ganesh Pol."},
            {"year": "2013 CE", "event": "Inscribed as part of Hill Forts of Rajasthan UNESCO site."},
        ],
        "important_events": [
            "Kachwaha capital era prior to Jaipur's founding in 1727 CE",
            "UNESCO inscription in 2013",
        ],
        "visitor_info": {
            "timings": "08:00 AM – 05:30 PM (Sound & Light Show in evening)",
            "entry_fee": "₹100 (Indian), ₹550 (Foreign)",
            "best_season": "October to March",
            "nearest_station": "Jaipur Junction (13 km)",
            "accessibility": "Steep ramp ascent; jeeps available from parking courtyard",
        },
        "suggested_duration_hours": 3.0,
        "nearby_attractions": [
            {"name": "Jaigarh Fort", "distance_km": 3.5, "description": "Hilltop fortress housing the historic Jaivana cannon."},
            {"name": "Panna Meena ka Kund", "distance_km": 0.9, "description": "16th-century symmetrical geometric stepwell."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Amber_Fort_Jaipur_India.jpg?width=1200",
        "sources": [
            {"title": "Hill Forts of Rajasthan", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/247/"},
        ],
        "is_featured": True,
        "popularity_score": 94,
    },
    {
        "slug": "charminar",
        "name": "Charminar",
        "country": "India",
        "state": "Telangana",
        "city": "Hyderabad",
        "latitude": 17.3616,
        "longitude": 78.4747,
        "category": "Historical Monuments",
        "historical_period": "1591 CE (Qutb Shahi Dynasty)",
        "unesco_status": None,
        "short_description": "Iconic four-minaret triumphal monument at the heart of Hyderabad's historic Laad Bazaar quarter.",
        "detailed_history": (
            "Built in 1591 CE by Muhammad Quli Qutb Shah, the fifth ruler of the Qutb Shahi dynasty, Charminar ('Four Minarets') marked the founding of the new city of Hyderabad after shifting from the crowded Golconda Fort—traditionally commemorated as a thanksgiving for the end of a devastating plague."
        ),
        "architecture": (
            "Constructed from granite, limestone, mortar, and pulverized marble, the square Indo-Islamic monument rises 48.7 metres at each corner minaret, crowned with bulbous domes and lotus-petal bases. "
            "Four grand pointed arches face the cardinal directions, while the upper storey houses an open-air mosque—considered Hyderabad's oldest."
        ),
        "cultural_significance": (
            "Charminar anchors Old Hyderabad's living heritage of pearl trading, lac bangles (Laad Bazaar), Irani chai cafés, and Deccani cultural traditions."
        ),
        "interesting_facts": [
            "Each of the four minarets contains a 149-step spiral staircase leading to viewing galleries.",
            "The monument was designed as the central intersection of four royal thoroughfares.",
            "A small cat-shaped arch motif inside one of the upper arches has intrigued visitors for centuries.",
        ],
        "historical_timeline": [
            {"year": "1591 CE", "event": "Muhammad Quli Qutb Shah constructs Charminar at the founding of Hyderabad."},
            {"year": "1889 CE", "event": "Four clocks added to the four cardinal facades under Asaf Jahi rule."},
        ],
        "important_events": [
            "Founding of Hyderabad city (1591 CE)",
            "Conservation of lime-stucco ornamentation by ASI",
        ],
        "visitor_info": {
            "timings": "09:30 AM – 05:30 PM",
            "entry_fee": "₹25 (Indian), ₹300 (Foreign)",
            "best_season": "October to February",
            "nearest_station": "Hyderabad Deccan / Nampally (4 km)",
            "accessibility": "Ground plaza is pedestrianized; upper gallery requires narrow stairs",
        },
        "suggested_duration_hours": 1.5,
        "nearby_attractions": [
            {"name": "Chowmahalla Palace", "distance_km": 0.6, "description": "Restored seat of the Asaf Jahi Nizams of Hyderabad."},
            {"name": "Golconda Fort", "distance_km": 10.5, "description": "Acoustic hill citadel of the Qutb Shahi dynasty."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Charminar_Hyderabad_1.jpg?width=1200",
        "sources": [
            {"title": "Charminar Heritage Monument", "publisher": "Archaeological Survey of India", "url": "https://asi.nic.in/"},
        ],
        "is_featured": False,
        "popularity_score": 89,
    },
    {
        "slug": "mahabalipuram",
        "name": "Group of Monuments at Mahabalipuram",
        "country": "India",
        "state": "Tamil Nadu",
        "city": "Mamallapuram",
        "latitude": 12.6165,
        "longitude": 80.1927,
        "category": "UNESCO World Heritage Sites",
        "historical_period": "7th–8th Century CE (Pallava Dynasty)",
        "unesco_status": "UNESCO World Heritage Site (Inscribed 1984)",
        "short_description": "Coastal Pallava port monuments featuring the Shore Temple, Pancha Rathas monoliths, and Descent of the Ganges bas-relief.",
        "detailed_history": (
            "Under Pallava kings Mahendravarman I, Narasimhavarman I ('Mamalla', the Great Wrestler), and Narasimhavarman II (Rajasimha), the thriving seaport of Mamallapuram became a workshop of South Indian stone carving between the 7th and 8th centuries CE."
        ),
        "architecture": (
            "The site demonstrates four distinct phases of Pallava stone architecture: rock-cut cave mandapas, monolithic chariots (Pancha Rathas), open-air bas-relief panels (the 27-metre Descent of the Ganges / Arjuna's Penance), and structural granite temples (the twin-spired Shore Temple facing the Bay of Bengal)."
        ),
        "cultural_significance": (
            "Mahabalipuram laid the structural blueprint for Dravidian temple architecture across South India and fostered maritime cultural links with Southeast Asia."
        ),
        "interesting_facts": [
            "Krishna's Butter Ball is a 250-tonne granite boulder perched mysteriously on a smooth slope.",
            "The five Pancha Rathas are carved out of a single sloping granite outcrop.",
            "The Shore Temple survived the 2004 Indian Ocean tsunami largely intact.",
        ],
        "historical_timeline": [
            {"year": "c. 630–668 CE", "event": "Narasimhavarman I patronizes rock-cut rathas and open-air reliefs."},
            {"year": "c. 700–728 CE", "event": "Rajasimha builds the structural Shore Temple."},
            {"year": "1984 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Pallava maritime trade and artistic patronage",
            "Annual Mamallapuram Indian Dance Festival",
        ],
        "visitor_info": {
            "timings": "06:00 AM – 06:00 PM",
            "entry_fee": "₹40 (Indian), ₹600 (Foreign)",
            "best_season": "November to February",
            "nearest_station": "Chengalpattu Junction (29 km)",
            "accessibility": "Accessible flat gardens at Shore Temple and Pancha Rathas",
        },
        "suggested_duration_hours": 3.5,
        "nearby_attractions": [
            {"name": "Shore Temple", "distance_km": 0.2, "description": "Iconic 8th-century granite temple on the Bay of Bengal coast."},
            {"name": "Dakshinachitra Heritage Museum", "distance_km": 24.0, "description": "Living museum of South Indian architecture and crafts."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Shore_Temple,_Mahabalipuram.jpg?width=1200",
        "sources": [
            {"title": "Group of Monuments at Mahabalipuram", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/249/"},
        ],
        "is_featured": False,
        "popularity_score": 91,
    },
    {
        "slug": "gateway-of-india",
        "name": "Gateway of India",
        "country": "India",
        "state": "Maharashtra",
        "city": "Mumbai",
        "latitude": 18.9220,
        "longitude": 72.8347,
        "category": "Historical Monuments",
        "historical_period": "1911–1924 CE (Early 20th Century)",
        "unesco_status": None,
        "short_description": "26-metre basalt Indo-Saracenic ceremonial arch overlooking Mumbai Harbour at Apollo Bunder.",
        "detailed_history": (
            "Conceived to commemorate the 1911 landing of King-Emperor George V and Queen Mary at Apollo Bunder, the Gateway of India was designed by Scottish architect George Wittet. "
            "Its foundation stone was laid in 1913 and the arch was officially inaugurated in December 1924. Historically poignant, it also witnessed the departure of the last British troops (the First Battalion of the Somerset Light Infantry) on 28 February 1948."
        ),
        "architecture": (
            "Standing 26 metres tall in yellow Kharodi basalt and reinforced concrete, Wittet's design fuses Roman triumphal arch proportions with 16th-century Gujarati Indo-Islamic motifs, including overhanging stone jharokhas, pierced latticework, and four corner turrets."
        ),
        "cultural_significance": (
            "Today the Gateway of India serves as Mumbai's foremost civic landmark and the ferry embarkation point to the UNESCO-listed Elephanta Caves."
        ),
        "interesting_facts": [
            "On 28 February 1948, the last British military regiment marched through the Gateway to depart independent India.",
            "Its yellow basalt was quarried locally while perforated screens were inspired by Ahmedabad's Sidi Saiyyed Mosque.",
            "Ferries from its pier cross Mumbai Harbour to Elephanta Island in roughly one hour.",
        ],
        "historical_timeline": [
            {"year": "1911 CE", "event": "Arrival of King George V at Apollo Bunder inspires the monument."},
            {"year": "1924 CE", "event": "Gateway of India formally opened by Viceroy Lord Reading."},
            {"year": "1948 CE", "event": "Last British troops depart India through the Gateway arch."},
        ],
        "important_events": [
            "Inauguration in December 1924",
            "Departure of British forces (28 February 1948)",
        ],
        "visitor_info": {
            "timings": "Open 24 hours (Best at sunrise or dusk)",
            "entry_fee": "Free",
            "best_season": "November to February",
            "nearest_station": "Churchgate / Chhatrapati Shivaji Maharaj Terminus (2.5 km)",
            "accessibility": "Flat waterfront promenade at Apollo Bunder",
        },
        "suggested_duration_hours": 1.0,
        "nearby_attractions": [
            {"name": "Elephanta Caves", "distance_km": 11.0, "description": "UNESCO-listed 6th-century rock-cut Shiva temple island accessible by ferry."},
            {"name": "Chhatrapati Shivaji Maharaj Vastu Sangrahalaya", "distance_km": 0.6, "description": "Premier art, archaeology, and natural history museum."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Gateway_of_India_Mumbai.jpg?width=1200",
        "sources": [
            {"title": "Gateway of India Heritage Profile", "publisher": "Maharashtra Tourism / Mumbai Heritage", "url": "https://www.maharashtratourism.gov.in/"},
        ],
        "is_featured": False,
        "popularity_score": 90,
    },
    {
        "slug": "brihadeeswarar-temple",
        "name": "Brihadeeswarar Temple (Thanjavur)",
        "country": "India",
        "state": "Tamil Nadu",
        "city": "Thanjavur",
        "latitude": 10.7828,
        "longitude": 79.1318,
        "category": "Ancient Temples",
        "historical_period": "1010 CE (Chola Empire)",
        "unesco_status": "UNESCO World Heritage Site (Great Living Chola Temples, 1987)",
        "short_description": "Chola granite marvel built by Rajaraja I featuring a 66-metre vimana tower and monumental Nandi pavilion.",
        "detailed_history": (
            "Completed in 1010 CE by Chola Emperor Rajaraja I, the Rajarajeswaram (Brihadeeswarar Temple) celebrated the zenith of Chola imperial power across South India and the Indian Ocean. "
            "Extensive Tamil inscriptions along the temple plinth meticulously document land grants, bronze sculptures, musicians, and temple administration."
        ),
        "architecture": (
            "Built almost entirely of interlocking dressed granite blocks without mortar—remarkably in a delta region with no granite quarries nearby—the hollow pyramidal vimana rises 66 metres and is crowned by an octagonal cupola (shikhara) weighing roughly 80 tonnes."
        ),
        "cultural_significance": (
            "Alongside Gangaikonda Cholapuram and Darasuram, Thanjavur forms the 'Great Living Chola Temples' UNESCO site and preserves rare Chola frescoes and Bharatanatyam karana reliefs."
        ),
        "interesting_facts": [
            "Over 130,000 tonnes of granite were transported from quarries dozens of kilometres away.",
            "81 of the 108 Bharatanatyam karanas (dance postures) are carved along the upper circumambulatory gallery.",
            "The monolithic Nandi statue in the courtyard is among the largest in India.",
        ],
        "historical_timeline": [
            {"year": "1003–1010 CE", "event": "Constructed and consecrated by Emperor Rajaraja Chola I."},
            {"year": "1987 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "Millennium celebration of Rajarajeswaram (2010 CE)",
            "UNESCO Great Living Chola Temples inscription",
        ],
        "visitor_info": {
            "timings": "06:00 AM – 12:30 PM, 04:00 PM – 08:30 PM",
            "entry_fee": "Free",
            "best_season": "November to February",
            "nearest_station": "Thanjavur Junction (2 km)",
            "accessibility": "Broad granite courtyard around the main shrine",
        },
        "suggested_duration_hours": 2.5,
        "nearby_attractions": [
            {"name": "Thanjavur Maratha Palace & Saraswathi Mahal Library", "distance_km": 1.6, "description": "Historic royal complex holding rare palm-leaf manuscripts."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Brihadeeswarar_Temple_Thanjavur.jpg?width=1200",
        "sources": [
            {"title": "Great Living Chola Temples", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/250/"},
        ],
        "is_featured": False,
        "popularity_score": 92,
    },
    {
        "slug": "rani-ki-vav",
        "name": "Rani ki Vav (The Queen's Stepwell)",
        "country": "India",
        "state": "Gujarat",
        "city": "Patan",
        "latitude": 23.8589,
        "longitude": 72.1014,
        "category": "Historical Monuments",
        "historical_period": "11th Century CE (Chaulukya / Solanki Dynasty)",
        "unesco_status": "UNESCO World Heritage Site (Inscribed 2014)",
        "short_description": "Seven-storey inverted subterranean stepwell temple sculpted with over 500 major sandstone deities.",
        "detailed_history": (
            "Commissioned in the 11th century CE by Queen Udayamati in memory of her husband King Bhima I of the Chaulukya (Solanki) dynasty, Rani ki Vav was designed both as a monumental water sanctuary and subterranean temple. "
            "Silted over by floods from the Saraswati River for centuries, it was carefully excavated by the Archaeological Survey of India in the mid-20th century."
        ),
        "architecture": (
            "Descending 27 metres through seven terraced levels of pillared pavilions (kutas), Rani ki Vav exemplifies Maru-Gurjara architecture. "
            "More than 500 principal sculptures and over a thousand minor figures depict Vishnu's Dashavatara forms, celestial apsaras, and water motifs."
        ),
        "cultural_significance": (
            "Rani ki Vav demonstrates India's ancient genius for sustainable groundwater conservation in semi-arid Gujarat and appears on India's ₹100 currency note."
        ),
        "interesting_facts": [
            "Because it remained buried in protective river silt for centuries, its sandstone carvings survived remarkably sharp.",
            "It is designed as an inverted temple honoring the sanctity of water.",
            "Featured on the reverse of India's ₹100 banknote.",
        ],
        "historical_timeline": [
            {"year": "c. 1063 CE", "event": "Commissioned by Queen Udayamati in Patan (Anahilavada)."},
            {"year": "1958–1980s", "event": "Excavated and restored by the Archaeological Survey of India."},
            {"year": "2014 CE", "event": "Inscribed as a UNESCO World Heritage Site."},
        ],
        "important_events": [
            "ASI multi-decade silt excavation",
            "UNESCO inscription (2014)",
        ],
        "visitor_info": {
            "timings": "08:00 AM – 06:00 PM",
            "entry_fee": "₹40 (Indian), ₹600 (Foreign)",
            "best_season": "October to March",
            "nearest_station": "Patan Railway Station (3 km)",
            "accessibility": "Stepped descent inside the well; viewing terrace accessible at top",
        },
        "suggested_duration_hours": 1.5,
        "nearby_attractions": [
            {"name": "Patan Patola Heritage Museum", "distance_km": 2.0, "description": "Dedicated to Gujarat's centuries-old double-ikat silk weaving tradition."},
            {"name": "Modhera Sun Temple", "distance_km": 36.0, "description": "11th-century Solanki sandstone temple with geometric stepped tank."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Rani_ki_vav_02.jpg?width=1200",
        "sources": [
            {"title": "Rani-ki-Vav (The Queen's Stepwell) at Patan, Gujarat", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/922/"},
        ],
        "is_featured": False,
        "popularity_score": 86,
    },
    {
        "slug": "national-museum-delhi",
        "name": "National Museum of India",
        "country": "India",
        "state": "Delhi",
        "city": "New Delhi",
        "latitude": 28.6119,
        "longitude": 77.2193,
        "category": "Museums",
        "historical_period": "Inaugurated 1949 CE (Collections spanning 5,000+ years)",
        "unesco_status": None,
        "short_description": "India's premier archaeological and cultural museum housing over 200,000 artefacts from the Indus Valley to modern eras.",
        "detailed_history": (
            "Originated from a landmark exhibition of Indian art held at Burlington House in London (1947–48) and inaugurated at Rashtrapati Bhavan on 15 August 1949, the National Museum moved to its purpose-built Janpath building in 1960. "
            "It safeguards masterpieces across prehistoric, Harappan, Mauryan, Gupta, Chola, Mughal, and Central Asian collections."
        ),
        "architecture": (
            "Designed in mid-century civic monumental style around a sunlit central rotunda courtyard, the three-storey museum houses thematic galleries arranged chronologically across millennia of South Asian history."
        ),
        "cultural_significance": (
            "Houses iconic artefacts including the Bronze Dancing Girl of Mohenjo-daro, Mauryan terracotta, Chola bronzes, Buddhist relics from Piprahwa, and Mughal miniature paintings."
        ),
        "interesting_facts": [
            "Displays the famous 2500 BCE bronze 'Dancing Girl' from the Indus Valley Civilization.",
            "Contains rare Aurel Stein Central Asian Silk Road collections.",
            "Features dedicated galleries on Indian manuscripts, coins, textiles, and musical instruments.",
        ],
        "historical_timeline": [
            {"year": "1949 CE", "event": "Inaugurated at Rashtrapati Bhavan by Governor-General C. Rajagopalachari."},
            {"year": "1960 CE", "event": "Current Janpath building opened to the public."},
        ],
        "important_events": [
            "Establishment following India's Independence",
            "Acquisition of Indus Valley and Silk Road collections",
        ],
        "visitor_info": {
            "timings": "10:00 AM – 06:00 PM (Closed Mondays)",
            "entry_fee": "₹20 (Indian), ₹650 (Foreign)",
            "best_season": "Year-round (indoor galleries)",
            "nearest_station": "Udyog Bhawan / Central Secretariat Metro (0.8 km)",
            "accessibility": "Elevators, ramps, and wheelchairs available",
        },
        "suggested_duration_hours": 3.0,
        "nearby_attractions": [
            {"name": "India Gate", "distance_km": 1.2, "description": "Iconic 1931 sandstone war memorial along Kartavya Path."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/National_Museum_New_Delhi.jpg?width=1200",
        "sources": [
            {"title": "National Museum, New Delhi", "publisher": "Ministry of Culture, Govt. of India", "url": "https://nationalmuseumindia.gov.in/"},
        ],
        "is_featured": False,
        "popularity_score": 83,
    },
    {
        "slug": "salar-jung-museum",
        "name": "Salar Jung Museum",
        "country": "India",
        "state": "Telangana",
        "city": "Hyderabad",
        "latitude": 17.3714,
        "longitude": 78.4804,
        "category": "Museums",
        "historical_period": "Established 1951 CE (Deccan & World Collections)",
        "unesco_status": None,
        "short_description": "One of India's largest single-family art collections housing rare Deccan manuscripts, jade daggers, and European marble.",
        "detailed_history": (
            "Declared an Institution of National Importance by Parliament, the Salar Jung Museum preserves the extraordinary private collection assembled largely by Nawab Mir Yousuf Ali Khan (Salar Jung III), Prime Minister to the Nizam of Hyderabad in the early 20th century. "
            "Opened to the public in 1951 at Diwan Deodi and moved to its Musi riverfront building in 1968, it houses over 43,000 art objects and 50,000 books."
        ),
        "architecture": (
            "Three sprawling semicircular buildings (Central, Eastern, and Western blocks) hold 39 thematic galleries spanning Indian textiles, Bidriware, Mughal jades, Far Eastern porcelain, and European sculptures."
        ),
        "cultural_significance": (
            "The museum's manuscript library preserves illuminated Quranic manuscripts, Deccani miniature paintings, and royal weapons including swords linked to Nur Jahan and Tipu Sultan."
        ),
        "interesting_facts": [
            "Home to Giovanni Maria Benzoni's celebrated 1876 marble sculpture 'The Veiled Rebecca'.",
            "Features a famous 19th-century British musical bracket clock whose mechanical toy soldier strikes every hour.",
            "Holds one of the finest collections of Bidri metalcraft in India.",
        ],
        "historical_timeline": [
            {"year": "1951 CE", "event": "Museum inaugurated by Prime Minister Jawaharlal Nehru."},
            {"year": "1968 CE", "event": "Shifted to present campus along the southern bank of the Musi River."},
        ],
        "important_events": [
            "Declared an Institution of National Importance (1961)",
        ],
        "visitor_info": {
            "timings": "10:00 AM – 05:00 PM (Closed Fridays)",
            "entry_fee": "₹20 (Indian), ₹500 (Foreign)",
            "best_season": "Year-round",
            "nearest_station": "MGBS Metro Station (1.2 km)",
            "accessibility": "Elevators and ramps connect gallery floors",
        },
        "suggested_duration_hours": 3.0,
        "nearby_attractions": [
            {"name": "Charminar", "distance_km": 1.6, "description": "Iconic 1591 Qutb Shahi monument in Old Hyderabad."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Salar_Jung_Museum,_Hyderabad,_India.jpg?width=1200",
        "sources": [
            {"title": "Salar Jung Museum Official Portal", "publisher": "Ministry of Culture, Govt. of India", "url": "https://salarjungmuseum.in/"},
        ],
        "is_featured": False,
        "popularity_score": 82,
    },
    {
        "slug": "varanasi-ghats",
        "name": "Historic Ghats of Varanasi",
        "country": "India",
        "state": "Uttar Pradesh",
        "city": "Varanasi",
        "latitude": 25.3069,
        "longitude": 83.0104,
        "category": "Cultural Heritage Locations",
        "historical_period": "Antiquity to 18th Century CE (Living Sacred Heritage)",
        "unesco_status": "UNESCO Tentative List (Iconic Riverfront of Historic City of Varanasi)",
        "short_description": "Crescent-shaped ribbon of 84 stone riverfront steps along the Ganga embodying millennia of living spiritual and musical traditions.",
        "detailed_history": (
            "Mentioned in ancient texts as Kashi, Varanasi is among the oldest continuously inhabited cities in the world. "
            "While its spiritual continuity dates back over three millennia, most of the monumental stone ghats—including Dashashwamedh, Manikarnika, Assi, and Scindia—were built or renovated in the 18th and 19th centuries by Maratha, Rajput, and regional rulers."
        ),
        "architecture": (
            "Stepped Chunar sandstone terraces rise dramatically into fortified riverside palaces, shikharas, and pavilions built to withstand seasonal monsoon floods along the westward-curving Ganga."
        ),
        "cultural_significance": (
            "Varanasi is a cradle of Hindustani classical music (Banaras Gharana), Banarasi silk brocade weaving, Sanskrit scholarship, and the evening Ganga Aarti ritual."
        ),
        "interesting_facts": [
            "Over 80 ghats stretch in an unbroken 6.5-kilometre crescent from Assi Ghat to Raj Ghat.",
            "Banarasi handloom brocade silk carries a protected Geographical Indication (GI) status.",
            "Nearby Sarnath is where the Buddha delivered his first sermon (Dharmachakrapravartana).",
        ],
        "historical_timeline": [
            {"year": "c. 1st Millennium BCE", "event": "Emergence of Kashi as a major urban, philosophical, and textile centre."},
            {"year": "18th Century CE", "event": "Stone reconstruction of major ghats under Maratha patrons like Ahilyabai Holkar."},
        ],
        "important_events": [
            "Dev Deepawali festival illuminating all ghats with earthen lamps",
            "Daily evening Ganga Aarti at Dashashwamedh Ghat",
        ],
        "visitor_info": {
            "timings": "Open 24 hours (Dawn boat rides 05:30 AM; Evening Aarti ~06:30 PM)",
            "entry_fee": "Free",
            "best_season": "October to March",
            "nearest_station": "Varanasi Junction (4.5 km)",
            "accessibility": "Stepped terrain along ghats; Assi Ghat has gentler ramp access",
        },
        "suggested_duration_hours": 4.0,
        "nearby_attractions": [
            {"name": "Sarnath Archaeological Site", "distance_km": 10.0, "description": "Site of the Buddha's first sermon and the Dhamek Stupa."},
            {"name": "Ramnagar Fort", "distance_km": 6.5, "description": "18th-century sandstone fort and museum on the eastern bank."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Varanasi_ghats.jpg?width=1200",
        "sources": [
            {"title": "Iconic Riverfront of the Historic City of Varanasi", "publisher": "UNESCO World Heritage Tentative List", "url": "https://whc.unesco.org/en/tentativelists/6526/"},
        ],
        "is_featured": False,
        "popularity_score": 93,
    },
    {
        "slug": "western-ghats-agumbe-jog",
        "name": "Western Ghats (Kudremukh–Jog Heritage Belt)",
        "country": "India",
        "state": "Karnataka",
        "city": "Shivamogga",
        "latitude": 14.2292,
        "longitude": 74.8124,
        "category": "Natural Heritage Locations",
        "historical_period": "Ancient Ecological & Malnad Cultural Heritage",
        "unesco_status": "UNESCO World Natural Heritage Site (Inscribed 2012)",
        "short_description": "Older than the Himalayas, this mist-draped biodiversity hotspot blends tropical rainforests, Jog Falls, and Keladi-era hill forts.",
        "detailed_history": (
            "Inscribed by UNESCO in 2012, the Western Ghats mountain chain is recognized as one of the world's eight 'hottest hotspots' of biological diversity. "
            "The Karnataka Malnad corridor around Shivamogga, Agumbe, and Jog Falls also preserves centuries of Keladi Nayaka stone forts, sacred groves (Devara Kadu), and traditional spice-garden agriculture."
        ),
        "architecture": (
            "Natural geological escarpments formed over 150 million years ago during the breakup of Gondwana, punctuated by dramatic waterfalls like Jog Falls (253 metres plunge along the Sharavathi River) and nearby laterite fortresses such as Kavaledurga."
        ),
        "cultural_significance": (
            "The Western Ghats sustain the monsoon hydrology of peninsular India and nurture indigenous ecological stewardship through sacred forest groves."
        ),
        "interesting_facts": [
            "Geologically, the Western Ghats predate the Himalayan mountain range by tens of millions of years.",
            "Over 325 globally threatened species of flora and fauna inhabit the Western Ghats ecosystem.",
            "Nearby Keladi and Ikkeri served as capitals of the 16th–18th century Keladi Nayaka kingdom.",
        ],
        "historical_timeline": [
            {"year": "16th–18th Century CE", "event": "Keladi Nayakas establish hill forts and temples across the Malnad Western Ghats."},
            {"year": "2012 CE", "event": "39 serial sites across the Western Ghats inscribed on the UNESCO World Heritage List."},
        ],
        "important_events": [
            "Monsoon conservation initiatives",
            "UNESCO Natural World Heritage inscription (2012)",
        ],
        "visitor_info": {
            "timings": "06:00 AM – 06:00 PM (Viewpoints)",
            "entry_fee": "₹20–₹50 nominal forest/viewpoint fee",
            "best_season": "July to January (Monsoon for waterfalls; Winter for trekking)",
            "nearest_station": "Talguppa Railway Station (16 km from Jog Falls)",
            "accessibility": "Paved viewpoints at Jog Falls; forest trails require sturdy footwear",
        },
        "suggested_duration_hours": 4.0,
        "nearby_attractions": [
            {"name": "Ikkeri Aghoreshwara Temple", "distance_km": 32.0, "description": "16th-century Keladi Nayaka stone temple blending Hoysala and Vijayanagara traits."},
            {"name": "Kavaledurga Fort", "distance_km": 68.0, "description": "Forested 16th-century hill fortress in the Malnad ghats."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Jog_Falls_Karnataka.jpg?width=1200",
        "sources": [
            {"title": "Western Ghats", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/1342/"},
        ],
        "is_featured": False,
        "popularity_score": 85,
    },
    {
        "slug": "kaziranga-national-park",
        "name": "Kaziranga National Park",
        "country": "India",
        "state": "Assam",
        "city": "Golaghat",
        "latitude": 26.5775,
        "longitude": 93.1711,
        "category": "Natural Heritage Locations",
        "historical_period": "Protected Reserve since 1905 CE",
        "unesco_status": "UNESCO World Natural Heritage Site (Inscribed 1985)",
        "short_description": "Floodplain grasslands along the Brahmaputra River harbouring the world's largest population of greater one-horned rhinoceroses.",
        "detailed_history": (
            "Initiated as a Proposed Reserve Forest in 1905 following conservation appeals by Mary Victoria Leiter Curzon and local Assamese leaders, Kaziranga became a National Park in 1974 and a UNESCO Natural World Heritage Site in 1985. "
            "Its floodplain ecosystem illustrates successful community-supported wildlife recovery."
        ),
        "architecture": (
            "Shaped by the dynamic annual flood pulse of the Brahmaputra River, Kaziranga combines tall elephant-grass savannas, alluvial wetlands (beels), and tropical semi-evergreen forests."
        ),
        "cultural_significance": (
            "A global benchmark for conservation of the greater one-horned rhinoceros (Rhinoceros unicornis), wild water buffalo, swamp deer, and Bengal tiger."
        ),
        "interesting_facts": [
            "Kaziranga hosts over two-thirds of the world's surviving greater one-horned rhinoceros population.",
            "Annual Brahmaputra floods naturally rejuvenate the floodplain soil while wildlife migrates to Karbi Anglong highlands.",
            "Declared a Tiger Reserve in 2006 with one of the highest tiger densities in India.",
        ],
        "historical_timeline": [
            {"year": "1905 CE", "event": "Proposed as a protected reserve forest."},
            {"year": "1974 CE", "event": "Officially notified as Kaziranga National Park."},
            {"year": "1985 CE", "event": "Inscribed as a UNESCO World Natural Heritage Site."},
        ],
        "important_events": [
            "Centenary of Kaziranga conservation (2005)",
        ],
        "visitor_info": {
            "timings": "November to April (Morning & Afternoon Safari Slots)",
            "entry_fee": "Permit & Jeep Safari charges vary by zone",
            "best_season": "November to April (Closed May–October during monsoons)",
            "nearest_station": "Furkating Junction (75 km) / Guwahati Airport (195 km)",
            "accessibility": "Guided jeep safaris along designated park tracks",
        },
        "suggested_duration_hours": 5.0,
        "nearby_attractions": [
            {"name": "Kaziranga National Orchid Park", "distance_km": 4.0, "description": "Showcases over 500 wild orchid species and Assam cultural arts."},
        ],
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Indian_Rhinoceros_at_Kaziranga_National_Park.jpg?width=1200",
        "sources": [
            {"title": "Kaziranga National Park", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/337/"},
        ],
        "is_featured": False,
        "popularity_score": 84,
    },
]
