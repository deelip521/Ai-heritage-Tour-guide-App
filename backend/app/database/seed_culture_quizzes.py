"""Verified Cultural Discovery articles and Heritage Quizzes seed dataset."""

CULTURAL_ARTICLES_SEED = [
    {
        "slug": "indian-temple-architectural-traditions",
        "title": "Nagara, Dravida & Vesara: Three Pillars of Indian Temple Architecture",
        "category": "Traditional Architecture",
        "region": "Pan-Indian",
        "summary": "How regional geometry, stone craft, and cosmology shaped North, South, and Deccan stone temples across a millennium.",
        "content": (
            "Indian stone temple architecture evolved into three celebrated regional idioms. The northern Nagara style—seen at Khajuraho and Konark—features curvilinear shikharas rising like mountain peaks over square sanctums.\n\n"
            "In South India, the Dravida tradition pioneered by the Pallavas at Mahabalipuram and perfected by the Cholas at Thanjavur and the Vijayanagara builders at Hampi emphasizes stepped pyramidal vimanas and towering gateway gopurams.\n\n"
            "Across Karnataka's Deccan heartland, Chalukya artisans at Aihole and Pattadakal and Hoysala master carvers at Belur and Halebidu fused northern and southern motifs into the hybrid Vesara tradition, introducing star-shaped stellate platforms and lathe-turned soapstone columns."
        ),
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Virupaksha_temple_at_Pattadakal.jpg?width=1200",
        "related_destination_slugs": ["pattadakal", "belur-chennakeshava-temple", "khajuraho-temples", "brihadeeswarar-temple"],
        "sources": [
            {"title": "Encyclopaedia of Indian Temple Architecture", "publisher": "American Institute of Indian Studies", "url": "https://asi.nic.in/"},
        ],
    },
    {
        "slug": "mysuru-dasara-royal-cultural-pageant",
        "title": "Mysuru Dasara: Four Centuries of Nada Habba Tradition",
        "category": "Festivals",
        "region": "Karnataka",
        "summary": "Explore the royal Wadiyar heritage, illuminated palace courtyards, and classical arts of Karnataka's state festival.",
        "content": (
            "Celebrated for over 400 years—tracing back to the Vijayanagara Mahanavami traditions continued by Raja Wadiyar I in 1610 CE—Mysuru Dasara honours the triumph of Goddess Chamundeshwari over Mahishasura.\n\n"
            "During the ten-day festival, Amba Vilas (Mysore Palace) glows with nearly 100,000 lamps, classical Carnatic concerts fill the palace durbar courtyard, and the final Vijayadashami Jumboo Savari procession showcases folk troupes, doll displays (Bombe Habba), and cultural tableaux."
        ),
        "image_url": "/images/mysore-palace.jpg",
        "related_destination_slugs": ["mysore-palace", "hampi"],
        "sources": [
            {"title": "Mysuru Dasara Heritage", "publisher": "Department of Tourism, Govt. of Karnataka", "url": "https://karnatakatourism.org/"},
        ],
    },
    {
        "slug": "ajanta-frescoes-mineral-pigments",
        "title": "Mineral Pigments & Torchlight: The Mural Art of Ajanta",
        "category": "Historical Art",
        "region": "Maharashtra",
        "summary": "How 5th-century Vakataka painters used crushed lapis lazuli, clay plaster, and subtle shading inside dark basalt caves.",
        "content": (
            "Working in pitch-dark rock-cut halls illuminated by metal mirrors reflecting sunlight and smokeless oil lamps, Ajanta's master painters developed a sophisticated tempera technique.\n\n"
            "Walls were prepared with mud mixed with rice husk and vegetable fibres, coated with smooth lime plaster, and painted with earth ochres, terre verte, lampblack, and imported blue lapis lazuli. Gentle tonal shading gave figures like Bodhisattva Padmapani remarkable three-dimensional warmth."
        ),
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Ajanta_Caves_Panoramic_View.jpg?width=1200",
        "related_destination_slugs": ["ajanta-caves", "ellora-caves"],
        "sources": [
            {"title": "Ajanta Murals Conservation", "publisher": "UNESCO / ASI", "url": "https://whc.unesco.org/en/list/242/"},
        ],
    },
    {
        "slug": "stepwells-ancient-water-traditions",
        "title": "Sacred Geometry of Water: India's Stepwells & Temple Tanks",
        "category": "Indian Traditions",
        "region": "Gujarat & Karnataka",
        "summary": "From Gujarat's Rani ki Vav to Hampi's Pushkaranis, discover how heritage communities engineered water conservation as sacred art.",
        "content": (
            "Across semi-arid western and southern India, water architecture served simultaneously as civic engineering, climate shelter, and spiritual sanctuary.\n\n"
            "Subterranean stepwells (vavs or baoris) such as Rani ki Vav in Patan stored monsoon groundwater beneath cool pillared pavilions, while Vijayanagara Pushkaranis at Hampi channelled Tungabhadra river aqueducts into geometrically stepped chlorite basins."
        ),
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Rani_ki_vav_02.jpg?width=1200",
        "related_destination_slugs": ["rani-ki-vav", "hampi", "amer-fort"],
        "sources": [
            {"title": "Rani-ki-Vav Water Architecture", "publisher": "UNESCO World Heritage Centre", "url": "https://whc.unesco.org/en/list/922/"},
        ],
    },
    {
        "slug": "krishnadevaraya-vijayanagara-renaissance",
        "title": "Emperor Krishnadevaraya & the Vijayanagara Cultural Renaissance",
        "category": "Historical Personalities",
        "region": "Karnataka & Andhra",
        "summary": "Poet-emperor, strategist, and patron of Hampi's grandest mandapas, multilingual literature, and hydraulic works.",
        "content": (
            "Ruling from 1509 to 1529 CE, Krishnadevaraya of the Tuluva dynasty ushered in the golden age of the Vijayanagara Empire. Himself an accomplished Telugu poet (author of Amuktamalyada) and Sanskrit scholar, he patronized Kannada, Telugu, Tamil, and Sanskrit poets—including Tenali Ramakrishna.\n\n"
            "Under his reign, monumental rayagopurams, the Hazara Rama reliefs, and expansions at Hampi's Vittala and Virupaksha temples transformed the imperial capital into a flourishing cosmopolitan hub."
        ),
        "image_url": "/images/hampi.jpg",
        "related_destination_slugs": ["hampi"],
        "sources": [
            {"title": "Vijayanagara History & Epigraphy", "publisher": "Archaeological Survey of India", "url": "https://asi.nic.in/"},
        ],
    },
    {
        "slug": "deccani-bazaars-bidriware-hyderabad",
        "title": "Deccani Heritage: From Qutb Shahi Arches to Bidriware Craft",
        "category": "Regional Culture",
        "region": "Telangana & Deccan",
        "summary": "Discover the living craft streets around Charminar, pearl markets, and silver-inlaid Bidri metalcraft of the Deccan.",
        "content": (
            "Around the four arches of Charminar, Old Hyderabad preserves centuries-old guild neighbourhoods: Laad Bazaar's hand-painted lac bangles, historic Attar perfumeries, and Irani cafés.\n\n"
            "Nearby in the Salar Jung Museum and Bidar-Deccan workshops thrives Bidriware—a 14th-century Bahmani/Deccani craft where pure silver wire is inlaid into darkened zinc-copper alloy treated with mineral soil from Bidar Fort."
        ),
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Charminar_Hyderabad_1.jpg?width=1200",
        "related_destination_slugs": ["charminar", "salar-jung-museum"],
        "sources": [
            {"title": "Deccan Craft Traditions", "publisher": "Salar Jung Museum / Crafts Council", "url": "https://salarjungmuseum.in/"},
        ],
    },
    {
        "slug": "banaras-ghats-living-story",
        "title": "Dawn on the Ganga: Living Stories of Varanasi's 84 Ghats",
        "category": "Local Heritage Stories",
        "region": "Uttar Pradesh",
        "summary": "Where stone riverfront steps host morning raga practice, handloom silk looms, and evening oil-lamp prayers.",
        "content": (
            "Before sunrise along Varanasi's crescent riverfront, classical shehnai and tabla students practice beside weathered Chunar sandstone steps while wooden boats glide past centuries-old palaces.\n\n"
            "In nearby lanes, weavers craft intricate Banarasi brocade silks using techniques documented for centuries, proving that heritage in India is often not frozen in stone—it breathes in daily music, craft, and memory."
        ),
        "image_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Varanasi_ghats.jpg?width=1200",
        "related_destination_slugs": ["varanasi-ghats", "taj-mahal"],
        "sources": [
            {"title": "Varanasi Living Riverfront", "publisher": "UNESCO Tentative List", "url": "https://whc.unesco.org/en/tentativelists/6526/"},
        ],
    },
]

QUIZZES_SEED = [
    {
        "title": "Karnataka's Architectural Cradles",
        "description": "Test your knowledge of Chalukya, Hoysala, Vijayanagara, and Wadiyar landmarks across Karnataka.",
        "category": "Regional Heritage",
        "difficulty": "medium",
        "questions": [
            {
                "question_text": "Which 14th–16th century empire made Hampi its imperial capital?",
                "options": ["Chola Empire", "Vijayanagara Empire", "Mauryan Empire", "Maratha Confederacy"],
                "correct_option_index": 1,
                "explanation": "Hampi was Vijayanagara ('City of Victory'), founded in 1336 CE by Harihara I and Bukka Raya I.",
                "difficulty": "easy",
                "source_reference": "UNESCO World Heritage Centre — Group of Monuments at Hampi",
            },
            {
                "question_text": "Why is Aihole often called the 'Cradle of Indian Temple Architecture'?",
                "options": [
                    "It contains the world's tallest granite vimana",
                    "Early Chalukya guilds experimented there with over 120 stone temple plans",
                    "It was built entirely of Makrana white marble",
                    "It is India's largest Mughal garden city",
                ],
                "correct_option_index": 1,
                "explanation": "Aihole served as an architectural laboratory under the Early Chalukyas where apsidal, stepped, and pillared temple forms were tested.",
                "difficulty": "medium",
                "source_reference": "Archaeological Survey of India — Aihole Complex",
            },
            {
                "question_text": "Which material gives Belur and Halebidu temples their ultra-fine sculptural detail?",
                "options": ["Red Sikri sandstone", "Chloritic schist (soapstone)", "Volcanic basalt", "White Makrana marble"],
                "correct_option_index": 1,
                "explanation": "Hoysala sculptors used chloritic schist (soapstone), which is soft when freshly quarried and hardens upon exposure to air.",
                "difficulty": "medium",
                "source_reference": "UNESCO World Heritage Centre — Sacred Ensembles of the Hoysalas",
            },
            {
                "question_text": "In which Badami cave does the 578 CE inscription of Chalukya ruler Mangalesha appear?",
                "options": ["Cave 1", "Cave 2", "Cave 3", "Cave 4"],
                "correct_option_index": 2,
                "explanation": "Badami Cave 3 (dedicated to Vishnu) contains Mangalesha's Saka 500 (578 CE) inscription.",
                "difficulty": "hard",
                "source_reference": "Archaeological Survey of India — Badami Cave Temples",
            },
            {
                "question_text": "Who designed the present Indo-Saracenic Amba Vilas (Mysore Palace) completed in 1912?",
                "options": ["Ustad Ahmad Lahori", "George Wittet", "Henry Irwin", "Sir Edwin Lutyens"],
                "correct_option_index": 2,
                "explanation": "British architect Henry Irwin designed the 1912 Mysore Palace after the 1897 fire destroyed the older wooden structure.",
                "difficulty": "medium",
                "source_reference": "Mysore Palace Board, Govt. of Karnataka",
            },
        ],
    },
    {
        "title": "UNESCO Wonders & Ancient Rock-Cut Marvels",
        "description": "Explore India's UNESCO World Heritage monuments from Ajanta and Ellora to Konark, Sanchi, and Mahabalipuram.",
        "category": "UNESCO World Heritage",
        "difficulty": "easy",
        "questions": [
            {
                "question_text": "Which Ellora monument is the largest monolithic rock-cut structure in the world carved top-down from a single basalt cliff?",
                "options": ["Cave 10 Vishvakarma", "Cave 16 Kailasa Temple", "Cave 32 Indra Sabha", "Cave 1 Ajanta"],
                "correct_option_index": 1,
                "explanation": "The Kailasa Temple (Cave 16) at Ellora was excavated top-down under Rashtrakuta King Krishna I from a single mountain ridge.",
                "difficulty": "easy",
                "source_reference": "UNESCO World Heritage Centre — Ellora Caves",
            },
            {
                "question_text": "How many carved stone chariot wheels adorn the Konark Sun Temple?",
                "options": ["12 wheels", "16 wheels", "24 wheels", "36 wheels"],
                "correct_option_index": 2,
                "explanation": "Konark Sun Temple features 12 pairs (24 wheels) sculpted around its plinth, doubling as sundials.",
                "difficulty": "easy",
                "source_reference": "UNESCO World Heritage Centre — Sun Temple, Konârak",
            },
            {
                "question_text": "In the 1st-century BCE torana gateway reliefs at Sanchi Stupa, how is the Buddha represented?",
                "options": [
                    "As a standing marble statue",
                    "Through aniconic symbols like footprints, Bodhi tree, and empty throne",
                    "Painted in blue lapis lazuli murals",
                    "Seated inside a pyramidal gopuram",
                ],
                "correct_option_index": 1,
                "explanation": "Early Buddhist art at Sanchi portrayed the Buddha symbolically using the Bodhi tree, wheel of law, empty throne, and footprints.",
                "difficulty": "medium",
                "source_reference": "UNESCO World Heritage Centre — Buddhist Monuments at Sanchi",
            },
            {
                "question_text": "Which Pallava port town is famous for the Shore Temple and the monolithic Pancha Rathas?",
                "options": ["Thanjavur", "Mahabalipuram", "Kanchipuram", "Pattadakal"],
                "correct_option_index": 1,
                "explanation": "Mahabalipuram (Mamallapuram) showcases 7th–8th century Pallava monolithic rathas, cave shrines, and the coastal Shore Temple.",
                "difficulty": "easy",
                "source_reference": "UNESCO World Heritage Centre — Group of Monuments at Mahabalipuram",
            },
        ],
    },
    {
        "title": "Mughal, Sultanate & Civic Landmarks of India",
        "description": "Challenge yourself on architectural engineering from Qutub Minar and Fatehpur Sikri to the Taj Mahal and Gateway of India.",
        "category": "Historical Monuments",
        "difficulty": "hard",
        "questions": [
            {
                "question_text": "Why do the four outer minarets of the Taj Mahal lean slightly outward?",
                "options": [
                    "Due to riverfront soil erosion over centuries",
                    "To create an optical illusion of greater height",
                    "Engineered so they would fall away from the central tomb in an earthquake",
                    "To align precisely with the winter solstice",
                ],
                "correct_option_index": 2,
                "explanation": "Mughal engineers tilted the four minarets subtly outward so seismic collapse would spare the central marble mausoleum.",
                "difficulty": "medium",
                "source_reference": "UNESCO World Heritage Centre — Taj Mahal",
            },
            {
                "question_text": "Which 16th-century Mughal capital featured Akbar's Ibadat Khana and the 54-metre Buland Darwaza?",
                "options": ["Red Fort, Delhi", "Fatehpur Sikri", "Agra Fort", "Humayun's Tomb"],
                "correct_option_index": 1,
                "explanation": "Emperor Akbar built Fatehpur Sikri (1571–1585 CE), housing the Ibadat Khana interfaith hall and the towering Buland Darwaza.",
                "difficulty": "easy",
                "source_reference": "UNESCO World Heritage Centre — Fatehpur Sikri",
            },
            {
                "question_text": "What scientific property explains the rust resistance of the 4th-century Iron Pillar in the Qutub Minar complex?",
                "options": [
                    "It is coated in gold leaf",
                    "High phosphorus content and forged slag created a protective passive oxide film",
                    "It is actually made of dark basalt",
                    "It is kept indoors in an airtight chamber",
                ],
                "correct_option_index": 1,
                "explanation": "Metallurgical studies show high phosphorus content in the Gupta wrought iron catalyzed a protective crystalline iron hydrogen phosphate hydrate film.",
                "difficulty": "hard",
                "source_reference": "ASI / Metallurgical Heritage Research — Delhi Iron Pillar",
            },
            {
                "question_text": "Which Qutb Shahi ruler commissioned Charminar in 1591 CE at the founding of Hyderabad?",
                "options": [
                    "Ibrahim Quli Qutb Shah",
                    "Muhammad Quli Qutb Shah",
                    "Abul Hasan Tana Shah",
                    "Mir Osman Ali Khan",
                ],
                "correct_option_index": 1,
                "explanation": "Muhammad Quli Qutb Shah built Charminar in 1591 CE as the focal landmark of the newly founded city of Hyderabad.",
                "difficulty": "medium",
                "source_reference": "Archaeological Survey of India — Charminar",
            },
        ],
    },
]
